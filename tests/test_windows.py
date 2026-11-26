"""Parede onde a lei permite janela: a ≥ 1,50 m da divisa ou para a rua (Código Civil, art. 1.301; DEC-0146)."""

import pytest
from conftest import bench_alternatives, frozen_plan

from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Plan, Rect, Room, Site
from pygridplan.model.request import load_request
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.model.walls import window_sides
from test_request import BASIC_PROGRAM

CATALOG, DEFAULTS = load_catalog(), load_site_defaults()
SMALL_LOT = load_request(BASIC_PROGRAM.parent / "small-lot.json")


def _without_window(plan):
    return {r.id for r in plan.rooms
            if CATALOG.get(r.type).window_need and not window_sides(r, plan, DEFAULTS.window_min_distance_mm)}


@pytest.mark.parametrize("n,missing", [(1, {"banheiro"}), (2, set()), (3, {"sala"}), (4, set())])
def test_wall_on_the_boundary_has_no_window(n, missing):
    # casa encostada à esquerda: na alt-3 a única parede externa da sala é a da divisa; na alt-1, a do banheiro
    assert _without_window(frozen_plan("small-lot", n)) == missing


@pytest.mark.parametrize("clearance,sides", [(1500, {"left"}), (1400, set())])
def test_side_window_needs_1500_mm_to_the_boundary(clearance, sides):
    x = clearance + 75  # o eixo fica a meia parede externa da face
    rooms = (Room(id="a", type="banheiro", rect=Rect(x=x, y=3000, w=2000, h=2000)),  # só o lado esquerdo é externo
             Room(id="front", type="sala", rect=Rect(x=x, y=1000, w=5000, h=2000)),
             Room(id="right", type="sala", rect=Rect(x=x + 2000, y=3000, w=3000, h=2000)),
             Room(id="back", type="sala", rect=Rect(x=x, y=5000, w=5000, h=2000)))
    plan = Plan(site=Site(width_mm=20000, depth_mm=20000), rooms=rooms)
    assert window_sides(rooms[0], plan, 1500) == sides


def test_street_side_always_accepts_a_window():
    room = Room(id="s", type="sala", rect=Rect(x=100, y=100, w=3000, h=3000))  # colada à rua e à divisa esquerda
    plan = Plan(site=Site(width_mm=4000, depth_mm=4000), rooms=(room,))
    assert window_sides(room, plan, 1500) == {"front"}


def test_score_and_warning_ignore_the_wall_on_the_boundary():
    from pygridplan.scoring.score import score_plan
    from pygridplan.validation.checks import check_ventilation

    plan = frozen_plan("small-lot", 3)
    request = SMALL_LOT.model_copy(update={"site": plan.site})
    ventilation = next(c for c in score_plan(plan, request, CATALOG).criteria if c.name == "ventilation")
    assert ventilation.value == pytest.approx(4 / 5)
    assert [i.room_ids for i in check_ventilation(plan, CATALOG, DEFAULTS)] == [("sala",)]


@pytest.mark.slow
def test_small_lot_required_rooms_get_a_legal_window():
    for alt in bench_alternatives("small-lot")[1]:
        missing = _without_window(alt.plan)
        assert not [r.id for r in alt.plan.rooms if r.id in missing and CATALOG.get(r.type).window_need == "required"]


@pytest.mark.slow
@pytest.mark.parametrize("rule,hint", [("default", True), ("relaxed", False)])
def test_no_fit_message_suggests_relaxing_the_windows(rule, hint):
    from pygridplan.generators.cpsat import GenerationError, generate_alternatives
    from pygridplan.model.request import Request, RoomRequest

    rooms = (RoomRequest(id="s", type="sala"), RoomRequest(id="q", type="quarto"))
    with pytest.raises(GenerationError) as error:
        generate_alternatives(Request(site=Site(width_mm=4000, depth_mm=4000), rooms=rooms, window_rule=rule), CATALOG,
                              defaults=DEFAULTS.model_copy(update={"window_min_distance_mm": 2000}))
    assert ("window_rule" in str(error.value)) == hint and ("2,00 m" in str(error.value)) == hint


def test_wall_facing_the_house_across_a_narrow_recess_has_no_window():
    # recorte de 0,9 m entre dois cômodos, aberto só para a lateral: é poço, não fachada (o MCMV veda para quarto)
    front = Room(id="frente", type="sala", rect=Rect(x=3100, y=4100, w=6000, h=3000))
    back = Room(id="fundo", type="quarto", rect=Rect(x=4100, y=8000, w=5000, h=3000))
    side = Room(id="lado", type="cozinha", rect=Rect(x=3100, y=7100, w=1000, h=3900))
    behind = Room(id="atras", type="sala", rect=Rect(x=3100, y=11000, w=6000, h=3000))
    plan = Plan(site=Site(width_mm=12000, depth_mm=20000), rooms=(front, back, side, behind))
    assert "front" not in window_sides(back, plan, 1500)
    assert "right" in window_sides(back, plan, 1500)  # 2,9 m até a divisa


def test_wall_behind_a_recess_open_to_the_street_keeps_its_window():
    corner = Room(id="canto", type="sala", rect=Rect(x=3100, y=4100, w=3000, h=3000))
    setback = Room(id="recuado", type="quarto", rect=Rect(x=6100, y=7100, w=3000, h=3000))
    plan = Plan(site=Site(width_mm=12000, depth_mm=20000), rooms=(corner, setback))
    assert "front" in window_sides(setback, plan, 1500)
