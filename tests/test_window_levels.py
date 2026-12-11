"""Janela antes da forma (DEC-0146): todas as janelas primeiro; relaxar só com prova de que não cabe."""

import pytest
from conftest import bench_alternatives, frozen_plan

import pygridplan.generators.cpsat as g
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Site
from pygridplan.model.request import Request, RoomRequest, load_request
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.model.walls import window_sides
from pygridplan.validation.checks import check_ventilation
from test_request import BASIC_PROGRAM

CATALOG, DEFAULTS = load_catalog(), load_site_defaults()
THREE = load_request(BASIC_PROGRAM.parent / "three-bedroom.json")
ALL, RELAXED = (tuple((level, *shape) for shape in g.SHAPE_ATTEMPTS) for level in (True, False))


def _fake_phase(monkeypatch, answer):
    """Troca a resolução por answer(lados encostados, tentativa, nº da fase 1) -> planta ou situação."""
    tried = []

    def phase(request, catalog, defaults, seed, batches, forbidden, min_diff, topology, attempt, furnishing):
        sides = sorted(request.site.attached_sides)
        if topology is None:  # fase 1
            tried.append((sides, attempt))
        result = answer(sides, attempt, len(tried))
        return (None, result, []) if isinstance(result, str) else (result, "ok", [0])

    monkeypatch.setattr(g, "_phase", phase)
    return tried


def _solve(request=THREE):
    return g._solve(request, CATALOG, DEFAULTS, seed=0, batches=1, attempts=g._attempts(request, CATALOG),
                    furnishing=g.Furnishing())


def test_attempts_follow_the_window_rule():
    assert g._attempts(THREE, CATALOG) == ALL + RELAXED
    assert g._attempts(THREE.model_copy(update={"window_rule": "strict"}), CATALOG) == ALL
    assert g._attempts(THREE.model_copy(update={"window_rule": "relaxed"}), CATALOG) == RELAXED


def test_program_without_preferred_windows_has_one_level():
    rooms = (RoomRequest(id="s", type="sala"), RoomRequest(id="q", type="quarto"))
    request = Request(site=Site(width_mm=10000, depth_mm=25000), rooms=rooms)
    assert g._attempts(request, CATALOG) == RELAXED  # sem "preferred", os dois níveis seriam o mesmo modelo


def test_windows_are_relaxed_only_when_proven_impossible(monkeypatch):
    plan = frozen_plan("three-bedroom", 2)
    tried = _fake_phase(monkeypatch, lambda sides, attempt, n: "infeasible" if attempt[0] else plan)
    found = _solve()
    assert [a for _, a in tried] == [*ALL, RELAXED[0]]
    assert found.plan == plan and not found.unproven


def test_exhausted_window_search_is_not_a_proof(monkeypatch):
    plan = frozen_plan("three-bedroom", 2)
    tried = _fake_phase(monkeypatch, lambda sides, attempt, n: "timeout" if attempt[0] else plan)
    found = _solve()
    assert [a for _, a in tried] == [ALL[0], RELAXED[0]]
    assert found.plan == plan and found.unproven


def test_exhausted_relaxed_search_is_a_timeout(monkeypatch):
    _fake_phase(monkeypatch, lambda sides, attempt, n: "infeasible" if attempt[0] else "timeout")
    assert _solve().status == "timeout"


def test_relaxed_proof_settles_an_exhausted_window_search(monkeypatch):
    # o nível relaxado contém o outro: provado impossível sem exigir as janelas, com elas também é
    _fake_phase(monkeypatch, lambda sides, attempt, n: "timeout" if attempt[0] else "infeasible")
    assert _solve().status == "infeasible"


def test_next_alternatives_stay_on_the_same_level(monkeypatch):
    plan = frozen_plan("three-bedroom", 1)
    _fake_phase(monkeypatch, lambda sides, attempt, n: plan if attempt == ALL[1] else "infeasible")
    assert _solve().attempts == ALL[1:]


def test_windows_come_after_the_boundary_and_before_the_shape(monkeypatch):
    plan = frozen_plan("three-bedroom", 1)
    tried = _fake_phase(monkeypatch, lambda sides, attempt, n: plan if sides == ["left"] else "infeasible")
    g._attach_if_needed(THREE, CATALOG, DEFAULTS, 0, 1, 1, g.Furnishing())
    assert tried == [([], a) for a in ALL + RELAXED] + [(["left"], ALL[0])]


def test_later_alternatives_never_relax_windows(monkeypatch):
    plan = frozen_plan("three-bedroom", 4)  # a 1ª não comporta o mobiliário da suíte (design 7.4): seria rejeitada
    tried = _fake_phase(monkeypatch, lambda sides, attempt, n: plan if n == 1 else "infeasible")
    (alt,) = g.generate_alternatives(THREE, CATALOG, k=2)
    assert [a for _, a in tried] == [ALL[0], *ALL]
    (message,) = [w.message for w in alt.warnings if w.code == "fewer_alternatives"]
    assert "não há mais" in message and "janela em todos" in message and "window_rule" in message


def _warnings(monkeypatch, answer):
    _fake_phase(monkeypatch, answer)
    (alt,) = g.generate_alternatives(THREE, CATALOG, k=1)
    return {w.code: w.message for w in alt.warnings}


def test_relaxed_plan_says_the_windows_were_proven_impossible(monkeypatch):
    plan = frozen_plan("three-bedroom", 2)  # dois banheiros sem parede externa
    codes = _warnings(monkeypatch, lambda sides, attempt, n: "infeasible" if attempt[0] else plan)
    assert "provado" in codes["windows_relaxed"] and "windows_unproven" not in codes


def test_relaxed_plan_says_the_windows_were_not_proven_impossible(monkeypatch):
    plan = frozen_plan("three-bedroom", 2)
    codes = _warnings(monkeypatch, lambda sides, attempt, n: "timeout" if attempt[0] else plan)
    assert "não foi provado" in codes["windows_unproven"] and "--batches" in codes["windows_unproven"]
    assert "windows_relaxed" not in codes


def test_no_window_warning_when_every_window_fits(monkeypatch):
    plan = frozen_plan("three-bedroom", 4)  # a 1ª não comporta o mobiliário da suíte (design 7.4): seria rejeitada
    codes = _warnings(monkeypatch, lambda sides, attempt, n: "timeout" if attempt[0] else plan)
    assert not {"windows_relaxed", "windows_unproven"} & codes.keys()


def test_plan_that_misses_a_mandatory_window_is_rejected(monkeypatch):
    # rede de segurança: o modelo aproxima a janela que dá para um recorte
    plan = frozen_plan("three-bedroom", 2)
    _fake_phase(monkeypatch, lambda sides, attempt, n: plan if n == 1 else "infeasible")
    with pytest.raises(g.GenerationError, match="janela"):
        g.generate_alternatives(THREE, CATALOG, k=1)


def test_skylight_comes_before_the_duct_and_serves_the_circulation():
    (hall,) = check_ventilation(frozen_plan("three-bedroom", 4), CATALOG, DEFAULTS)  # só a circulação fica no meio
    assert hall.code == "skylight" and hall.room_ids == ("circulacao",) and "claraboia" in hall.message
    # na divisa há parede externa, mas não janela: o aviso não pode dizer que falta a parede
    (on_boundary,) = check_ventilation(frozen_plan("small-lot", 2), CATALOG, DEFAULTS)
    assert on_boundary.code == "skylight" and "que aceite janela" in on_boundary.message
    bath = next(i for i in check_ventilation(frozen_plan("three-bedroom", 2), CATALOG, DEFAULTS)
                if i.room_ids == ("banheiro",))
    assert bath.message.index("claraboia") < bath.message.index("duto")


@pytest.mark.slow
@pytest.mark.parametrize("name", ["one-bedroom", "small-lot", "basic-program", "three-bedroom", "large-house"])
def test_every_room_that_asks_for_a_window_gets_one(name):
    _, alts = bench_alternatives(name)
    assert len(alts) == 4
    for alt in alts:
        assert not [r.id for r in alt.plan.rooms if CATALOG.get(r.type).window_need
                    and not window_sides(r, alt.plan, DEFAULTS.window_min_distance_mm)]
