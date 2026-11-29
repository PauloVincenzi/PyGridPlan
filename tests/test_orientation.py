"""Das duas orientações de uma planta (ela e o espelho), fica a melhor; as duas contam como a mesma (DEC-0147)."""

import math
from itertools import combinations

import pytest
from conftest import bench_alternatives, frozen_plan

from pygridplan.generators.cpsat import MIN_DIFF_FRACTION, _best_orientation, generate_alternatives
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Site
from pygridplan.model.request import Request, RoomRequest, load_request
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.scoring.diversity import interchangeable, mirror_plan, plan_distance
from test_request import BASIC_PROGRAM

CATALOG, DEFAULTS = load_catalog(), load_site_defaults()
SMALL_LOT = load_request(BASIC_PROGRAM.parent / "small-lot.json")


def _best(plan, north="back"):
    site = plan.site.model_copy(update={"north": north})
    plan = plan.model_copy(update={"site": site})
    return plan, _best_orientation(plan, SMALL_LOT.model_copy(update={"site": site}), CATALOG, DEFAULTS)


def test_best_orientation_turns_alt3_into_alt2():
    # com a esquerda encostada, o espelho não é equivalente: na alt-3 a sala fica na divisa, sem janela possível
    alt3, best = _best(frozen_plan("small-lot", 3))
    assert best == mirror_plan(alt3)


def test_best_orientation_keeps_alt2():
    alt2, best = _best(frozen_plan("small-lot", 2))
    assert best == alt2


def test_equal_scores_keep_the_original():
    # solta, com o norte no fundo: as duas orientações valem o mesmo
    plan = frozen_plan("basic-program", 1)
    request = load_request(BASIC_PROGRAM)
    assert _best_orientation(plan, request, CATALOG, DEFAULTS) == plan


def test_mirror_never_loses_a_window(monkeypatch):
    from pygridplan.scoring import score

    # alt-1 espelhada: todos com janela, mas com o norte à direita a outra orientação teria muito mais sol
    monkeypatch.setitem(score.WEIGHTS, "solar", 50.0)
    plan, best = _best(mirror_plan(frozen_plan("small-lot", 1)), north="right")
    assert best == plan


@pytest.mark.slow
def test_no_alternative_is_another_with_twins_swapped():
    request, alts = bench_alternatives("small-lot")
    groups = interchangeable(request)
    pairs = math.comb(len(request.rooms), 2)
    needed = math.ceil(MIN_DIFF_FRACTION * pairs) / pairs
    for a, b in combinations(alts, 2):
        assert plan_distance(a.plan, b.plan, groups) >= needed
        assert plan_distance(mirror_plan(a.plan), b.plan, groups) >= needed


@pytest.mark.slow
def test_four_equal_bedrooms_still_generate():
    # 24 permutações por padrão proibido
    types = ("sala", "cozinha", "banheiro", "circulacao", "quarto", "quarto", "quarto", "quarto")
    request = Request(site=Site(width_mm=14000, depth_mm=30000),
                      rooms=tuple(RoomRequest(id=f"{t}{i}", type=t) for i, t in enumerate(types)))
    alts = generate_alternatives(request, CATALOG, k=2)
    assert len(alts) == 2
    assert plan_distance(alts[0].plan, alts[1].plan, interchangeable(request)) > 0
