"""Caminhos dentro da casa (DEC-0148): corredor sem sobra e banheiro social sem atravessar a circulação íntima."""

import pytest
from conftest import bench_alternatives, frozen_plan

from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Plan, Rect, Room, Site
from pygridplan.model.request import Request, RoomRequest
from pygridplan.scoring.routes import corridor_lengths, social_bath_value
from pygridplan.scoring.score import score_plan

CATALOG = load_catalog()
SITE = Site(width_mm=30000, depth_mm=30000)


def _plan(**rooms):
    """Cômodos como id=(tipo, x, y, w, h)."""
    return Plan(site=SITE, rooms=tuple(Room(id=i, type=t, rect=Rect(x=x + 3000, y=y + 3000, w=w, h=h))
                                       for i, (t, x, y, w, h) in rooms.items()))


def _criterion(plan, name):
    request = Request(site=plan.site, rooms=tuple(RoomRequest(id=r.id, type=r.type) for r in plan.rooms))
    return next((c for c in score_plan(plan, request, CATALOG).criteria if c.name == name), None)


@pytest.mark.parametrize("name,n,needed,length", [
    ("small-lot", 1, 1800, 5200),  # duas portas de um lado e duas do outro, no meio do corredor de ponta a ponta
    ("small-lot", 2, 1800, 2600),
    ("small-lot", 3, 1800, 2600),
    ("small-lot", 4, 1800, 2600),
    ("three-bedroom", 1, 6800, 6800),  # "corredor mínimo": a sala numa ponta, a suíte na outra
    ("three-bedroom", 2, 4000, 6200),
    ("three-bedroom", 3, 2000, 2000),
    ("three-bedroom", 4, 4900, 4900),
])
def test_needed_corridor_of_the_reviewed_plans(name, n, needed, length):
    assert corridor_lengths(frozen_plan(name, n), CATALOG) == (needed, length)


@pytest.mark.parametrize("name,n,expected", [
    ("small-lot", 1, 1.0), ("small-lot", 2, 0.5), ("small-lot", 3, 0.5), ("small-lot", 4, 1.0),
    ("three-bedroom", 1, 2 / 3), ("three-bedroom", 2, 1.0), ("three-bedroom", 3, 1.0), ("three-bedroom", 4, 0.0),
])
def test_social_bath_of_the_reviewed_plans(name, n, expected):
    assert social_bath_value(frozen_plan(name, n), CATALOG) == pytest.approx(expected)


def test_circulation_criterion_charges_the_idle_length():
    # 800 mm de sobra para 1 800 necessários; todos os íntimos servidos
    circulation = _criterion(frozen_plan("small-lot", 4), "circulation")
    assert circulation.value == pytest.approx(1 - 800 / 1800) and circulation.weight == 3.0
    assert _criterion(frozen_plan("small-lot", 1), "circulation").value == 0.0  # 3 400 de sobra
    assert _criterion(frozen_plan("three-bedroom", 1), "circulation").value == 1.0  # longo, mas todo ele necessário


def test_social_bath_is_a_criterion_only_with_a_circulation():
    bath = _criterion(frozen_plan("three-bedroom", 4), "social_bath")
    assert (bath.value, bath.weight) == (0.0, 1.0)
    without_hall = _plan(sala=("sala", 0, 0, 4000, 4000), banheiro=("banheiro", 4000, 0, 2000, 2000))
    assert _criterion(without_hall, "social_bath") is None


def test_each_end_of_the_corridor_needs_a_door():
    # porta do quarto a partir de 2 100 e do quarto b até 3 900: o corredor de 1 800 é o mínimo
    tight = _plan(sala=("sala", 0, 0, 6000, 3000), hall=("circulacao", 2100, 3000, 1800, 1000),
                  a=("quarto", 0, 4000, 3000, 3000), b=("quarto", 3000, 4000, 3000, 3000))
    assert corridor_lengths(tight, CATALOG) == (1800, 1800)


def test_two_circulations_are_summed():
    plan = _plan(sala=("sala", 0, 0, 12000, 3000),
                 hall=("circulacao", 2100, 3000, 1800, 1000), a=("quarto", 0, 4000, 3000, 3000),
                 b=("quarto", 3000, 4000, 3000, 3000),
                 other=("circulacao", 8000, 3000, 1800, 1000), c=("quarto", 6000, 4000, 2900, 3000))
    assert corridor_lengths(plan, CATALOG) == (1800 + 900, 3600)
    assert _criterion(plan, "circulation").value == pytest.approx(1 - 900 / 2700)


def test_room_reached_only_through_the_corridor_justifies_it():
    # a sala íntima fica na ponta do corredor: sem ele, não se chega lá
    plan = _plan(sala=("sala", 0, 0, 3000, 3000), hall=("circulacao", 3000, 0, 4000, 1000),
                 a=("quarto", 3000, 1000, 3000, 3000), tv=("sala_intima", 7000, 0, 3000, 3000))
    assert corridor_lengths(plan, CATALOG) == (4000, 4000)


def test_corridor_without_any_dependent_is_all_idle():
    plan = _plan(sala=("sala", 0, 0, 6000, 3000), hall=("circulacao", 0, 3000, 6000, 1000),
                 cozinha=("cozinha", 6000, 0, 3000, 4000))
    assert _criterion(plan, "circulation").value < 0.5


def test_powder_room_next_to_the_living_room_is_a_social_bath():
    plan = _plan(sala=("sala", 0, 0, 6000, 3000), lavabo=("lavabo", 6000, 0, 2000, 1500),
                 hall=("circulacao", 0, 3000, 1000, 5000), a=("quarto", 1000, 3000, 3000, 2500),
                 b=("quarto", 1000, 5500, 3000, 2500), banheiro=("banheiro", 0, 8000, 2000, 2000))
    assert social_bath_value(plan, CATALOG) == 1.0
    without = plan.model_copy(update={"rooms": tuple(r for r in plan.rooms if r.id != "lavabo")})
    assert social_bath_value(without, CATALOG) == 0.0  # o banheiro fica na ponta, depois dos dois quartos


def test_bath_that_opens_only_to_a_bedroom_is_not_social():
    plan = _plan(sala=("sala", 0, 0, 6000, 3000), hall=("circulacao", 0, 3000, 1000, 3000),
                 a=("quarto", 1000, 3000, 3000, 3000), banheiro=("banheiro", 4000, 3000, 2000, 2000))
    assert social_bath_value(plan.model_copy(update={"rooms": plan.rooms}), CATALOG) == 1.0  # encosta na sala
    moved = _plan(sala=("sala", 0, 0, 3000, 3000), hall=("circulacao", 0, 3000, 1000, 3000),
                  a=("quarto", 1000, 3000, 3000, 3000), banheiro=("banheiro", 4000, 3000, 2000, 2000))
    assert social_bath_value(moved, CATALOG) == 0.0


@pytest.mark.slow
def test_small_lot_corridors_have_no_idle_stretch():
    # DEC-0148: o defeito da alt-1 da S08 era o corredor de ponta a ponta, com 3,4 m sem uso
    _, alts = bench_alternatives("small-lot")
    for alt in alts:
        needed, length = corridor_lengths(alt.plan, CATALOG)
        assert length - needed <= 900


def _hall_with_living_room_in_the_middle(*bedrooms):
    """Corredor de 8 m; a sala encosta no meio do lado de baixo (3 a 6 m) e o banheiro, na ponta direita."""
    return _plan(sala=("sala", 3000, 0, 3000, 3000), hall=("circulacao", 0, 3000, 8000, 1000),
                 banheiro=("banheiro", 8000, 3000, 2000, 2000), **dict(bedrooms))


def test_bedrooms_behind_the_arrival_are_not_passed():
    plan = _hall_with_living_room_in_the_middle(
        ("a", ("quarto", -3000, 2500, 3000, 3000)),  # na ponta esquerda, atrás da chegada
        ("b", ("quarto", 0, 4000, 3000, 3000)),  # em cima, atrás da chegada
        ("c", ("quarto", 6000, 4000, 2000, 3000)))  # em cima, entre a chegada (até 6 m) e o banheiro (8 m)
    assert social_bath_value(plan, CATALOG) == pytest.approx(2 / 3)


def test_living_room_along_the_corridor_can_open_next_to_the_bath():
    plan = _plan(sala=("sala", 0, 0, 8000, 3000), hall=("circulacao", 0, 3000, 8000, 1000),
                 banheiro=("banheiro", 8000, 3000, 2000, 2000),
                 a=("quarto", 0, 4000, 4000, 3000), b=("quarto", 4000, 4000, 4000, 3000))
    assert social_bath_value(plan, CATALOG) == 1.0
