"""Entrada principal (DEC-0148): de preferência pela sala, pela frente ou pela lateral da metade da frente."""

import pytest
from conftest import bench_alternatives, frozen_plan

from pygridplan.generators.cpsat import generate_alternatives
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Plan, Rect, Room, Site
from pygridplan.model.request import Request, RoomRequest
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.scoring.score import score_plan
from pygridplan.validation.access import check_access, check_entry, entry_value

CATALOG, DEFAULTS = load_catalog(), load_site_defaults()


@pytest.mark.parametrize("name,n,expected", [
    ("small-lot", 1, (1.0, "sala")),  # sala na frente
    ("small-lot", 2, (1.0, "sala")),  # sala à direita, pelo recuo lateral, a 2,0 m da fachada (casa de 8,8 m)
    ("small-lot", 3, (0.5, "cozinha")),  # a sala está no lado encostado
    ("small-lot", 4, (1.0, "sala")),
    ("three-bedroom", 1, (1.0, "sala")),
    ("three-bedroom", 2, (0.5, "cozinha")),  # a parede lateral da sala começa a 5,4 m da fachada (casa de 9,9 m)
    ("three-bedroom", 3, (1.0, "sala")),
    ("three-bedroom", 4, (1.0, "sala")),  # sala atrás da cozinha, com a lateral a 2,1 m da fachada
])
def test_entry_of_the_reviewed_plans(name, n, expected):
    assert entry_value(frozen_plan(name, n), CATALOG, DEFAULTS) == expected


def _behind(front_type, sala_y, *, x=3000, attached=(), width=20000):
    """Cômodo do tipo `front_type` na frente inteira da casa de 10 m de fundo; a sala ocupa o resto, a partir de sala_y."""
    rooms = (Room(id="frente", type=front_type, rect=Rect(x=x, y=4000, w=6000, h=sala_y)),
             Room(id="sala", type="sala", rect=Rect(x=x, y=4000 + sala_y, w=6000, h=10000 - sala_y)))
    return Plan(site=Site(width_mm=width, depth_mm=30000, attached_sides=frozenset(attached)), rooms=rooms)


@pytest.mark.parametrize("sala_y,value", [(2000, 1.0), (5000, 1.0), (5100, 0.0)])
def test_side_entrance_counts_only_in_the_front_half(sala_y, value):
    assert entry_value(_behind("lavanderia", sala_y), CATALOG, DEFAULTS)[0] == value


@pytest.mark.parametrize("x,width,attached,value", [
    (1125, 9000, (), 1.0),  # 1,05 m de recuo à esquerda: cabe o muro (150) e uma passagem (900); à direita, 1,80 m
    (1100, 8100, (), 0.0),  # 1,025 m à esquerda e 0,925 m à direita: não cabe
    (100, 8000, ("left",), 1.0),  # encostada à esquerda, entra-se pela direita (1,825 m)
    (100, 6200, ("left", "right"), 0.0),
])
def test_side_entrance_needs_a_free_passage(x, width, attached, value):
    assert entry_value(_behind("quarto", 2000, x=x, width=width, attached=attached), CATALOG, DEFAULTS)[0] == value


@pytest.mark.parametrize("kind,expected", [("cozinha", 0.5), ("lavanderia", 0.0), ("quarto", 0.0), ("sala_intima", 0.0),
                                           ("sala_jantar", 1.0)])
def test_value_of_each_entrance_room(kind, expected):
    value, room = entry_value(_behind(kind, 6000), CATALOG, DEFAULTS)  # a sala fica nos fundos
    assert value == expected and room == ("frente" if expected else None)


def test_entry_does_not_apply_without_an_access_room():
    plan = Plan(site=Site(width_mm=20000, depth_mm=20000),
                rooms=(Room(id="l", type="lavanderia", rect=Rect(x=3000, y=4000, w=3000, h=3000)),))
    assert entry_value(plan, CATALOG, DEFAULTS) is None
    request = Request(site=plan.site, rooms=(RoomRequest(id="l", type="lavanderia"),))
    assert "entry" not in [c.name for c in score_plan(plan, request, CATALOG).criteria]


def test_entry_is_a_criterion_of_the_score():
    plan = frozen_plan("small-lot", 3)
    request = Request(site=plan.site, rooms=tuple(RoomRequest(id=r.id, type=r.type) for r in plan.rooms))
    entry = next(c for c in score_plan(plan, request, CATALOG).criteria if c.name == "entry")
    assert (entry.value, entry.weight) == (0.5, 2.0)


def test_kitchen_and_missing_entrances_are_flagged():
    assert check_entry(frozen_plan("small-lot", 2), CATALOG, DEFAULTS) == []
    (kitchen,) = check_entry(frozen_plan("small-lot", 3), CATALOG, DEFAULTS)
    assert kitchen.code == "kitchen_entrance" and kitchen.room_ids == ("cozinha",)
    (missing,) = check_entry(_behind("lavanderia", 6000), CATALOG, DEFAULTS)
    assert missing.code == "no_main_entrance"


def test_side_entrance_makes_the_house_reachable():
    # quarto na frente inteira: só se entra pela lateral da sala
    assert check_access(_behind("quarto", 4000), CATALOG) == []
    assert "no_entrance" in [i.code for i in check_access(_behind("quarto", 6000), CATALOG)]


@pytest.mark.slow
def test_program_without_living_room_enters_through_the_kitchen():
    request = Request(site=Site(width_mm=10000, depth_mm=25000),
                      rooms=tuple(RoomRequest(id=t, type=t) for t in ("cozinha", "lavanderia", "quarto", "banheiro")))
    for alt in generate_alternatives(request, CATALOG, k=2):
        assert entry_value(alt.plan, CATALOG, DEFAULTS) == (0.5, "cozinha")
        assert "kitchen_entrance" in [w.code for w in alt.warnings]


@pytest.mark.slow
def test_laundry_is_the_entrance_only_when_there_is_nothing_else():
    rooms = (RoomRequest(id="l", type="lavanderia"), RoomRequest(id="q", type="quarto"))
    (alt,) = generate_alternatives(Request(site=Site(width_mm=10000, depth_mm=25000), rooms=rooms), CATALOG, k=1)
    assert check_access(alt.plan, CATALOG) == []


@pytest.mark.slow
@pytest.mark.parametrize("name", ["one-bedroom", "small-lot", "basic-program", "three-bedroom", "large-house"])
def test_generated_plans_enter_through_a_room_meant_for_it(name):
    # nunca por lavanderia, quarto, circulação ou só pelos fundos; pela cozinha, só marcada
    _, alts = bench_alternatives(name)
    for alt in alts:
        value, _ = entry_value(alt.plan, CATALOG, DEFAULTS)
        assert value >= 0.5
        assert ("kitchen_entrance" in [w.code for w in alt.warnings]) == (value < 1)
    assert entry_value(alts[0].plan, CATALOG, DEFAULTS)[0] == 1.0  # a melhor de cada pedido entra pela sala
