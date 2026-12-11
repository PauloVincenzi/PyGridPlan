import pytest

from pygridplan.model.plan import PlacedItem, Plan, Rect, Room, Site
from pygridplan.scoring.diversity import mirror_plan, plan_distance, relative_pattern

SITE = Site(width_mm=20000, depth_mm=20000)


def _plan(*rects):
    return Plan(site=SITE, rooms=tuple(Room(id=f"r{i}", type="sala", rect=r) for i, r in enumerate(rects)))


def test_mirror_plan_drops_furniture_and_mirrors_the_rooms():
    item = PlacedItem(room_id="r0", item="cama", rect=Rect(x=100, y=100, w=500, h=500), rotation=0, zones=())
    plan = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=1000, y=0, w=1000, h=1000)).model_copy(
        update={"furniture": (item,)})
    mirrored = mirror_plan(plan)
    assert mirrored.furniture == ()
    assert [r.rect.x for r in mirrored.rooms] == [1000, 0]


def test_pattern_of_two_rooms():
    p = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=1000, y=0, w=1000, h=1000))
    assert relative_pattern(p) == {("r0", "r1"): (True, False, False, False)}


def test_distance_zero_for_same_plan(basic_house):
    assert plan_distance(basic_house, basic_house) == 0.0


def test_mirrored_plan_differs(basic_house):
    w = basic_house.site.width_mm
    mirrored = basic_house.model_copy(update={"rooms": tuple(
        r.model_copy(update={"rect": r.rect.model_copy(update={"x": w - r.rect.x2})}) for r in basic_house.rooms
    )})
    assert plan_distance(basic_house, mirrored) > 0


def test_distance_requires_same_rooms(basic_house):
    with pytest.raises(ValueError):
        plan_distance(basic_house, _plan(Rect(x=0, y=0, w=1000, h=1000)))


def test_diagonal_flip_is_not_a_real_difference():
    # r1 continua à direita de r0; só passou a estar também atrás: mesmo arranjo
    a = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=2000, y=0, w=1000, h=1000))
    b = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=2000, y=3000, w=1000, h=1000))
    assert plan_distance(a, b) == 0.0


def test_left_to_right_is_a_real_difference():
    a = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=2000, y=0, w=1000, h=1000))
    b = _plan(Rect(x=2000, y=0, w=1000, h=1000), Rect(x=0, y=0, w=1000, h=1000))
    assert plan_distance(a, b) == 1.0


def test_mirrored_pattern_matches_the_mirrored_plan():
    from pygridplan.scoring.diversity import mirrored

    plan = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=1000, y=0, w=2000, h=1000), Rect(x=0, y=1000, w=3000, h=1000))
    flipped = _plan(Rect(x=2000, y=0, w=1000, h=1000), Rect(x=0, y=0, w=2000, h=1000), Rect(x=0, y=1000, w=3000, h=1000))
    assert mirrored(relative_pattern(plan)) == relative_pattern(flipped)


# cômodos intercambiáveis (DEC-0147): dois quartos com o mesmo pedido podem trocar de lugar sem virar outra planta
SMALL_LOT_GROUPS = [["quarto1", "quarto2"]]


def _request(name):
    from pygridplan.model.request import load_request
    from test_request import BASIC_PROGRAM

    return load_request(BASIC_PROGRAM.parent / f"{name}.json")


@pytest.mark.parametrize("name,groups", [
    ("small-lot", SMALL_LOT_GROUPS),
    ("three-bedroom", [["quarto2", "quarto3"]]),  # a suíte tem alvo próprio; os banheiros têm relações diferentes
    ("basic-program", []),  # quartos com alvos e relações diferentes (12 m² com closet, 10 m² longe da sala)
    ("large-house", [["quarto2", "quarto3"]]),
])
def test_interchangeable_rooms_have_the_same_type_target_and_relations(name, groups):
    from pygridplan.scoring.diversity import interchangeable

    assert interchangeable(_request(name)) == groups


def test_interchangeable_requires_same_furniture():
    # na ordem fixa do modelo (design 7.3), só se trocam cômodos com o mesmo conjunto: com escadas diferentes, a troca
    # não dá a mesma planta viável
    from pygridplan.model.furniture import load_furniture, room_specs
    from pygridplan.scoring.diversity import interchangeable

    data, request = load_furniture(), _request("small-lot")
    assert interchangeable(request, room_specs(request, data)) == []  # casal e duplo (ordem da NBR)
    assert interchangeable(request) == SMALL_LOT_GROUPS  # sem os conjuntos, como antes
    same = request.model_copy(update={"rooms": tuple(
        r.model_copy(update={"furniture": "quarto_solteiro"}) if r.type == "quarto" else r for r in request.rooms)})
    assert interchangeable(same, room_specs(same, data)) == SMALL_LOT_GROUPS


def test_rooms_related_to_each_other_stay_interchangeable():
    from pygridplan.model.request import Relation, Request, RoomRequest
    from pygridplan.scoring.diversity import interchangeable

    rooms = tuple(RoomRequest(id=f"q{i}", type="quarto") for i in range(3)) + (RoomRequest(id="s", type="sala"),)
    # q0 e q1 perto um do outro: trocá-los não muda nada; q2 não tem essa relação
    request = Request(site=SITE, rooms=rooms, relations=(Relation(a="q0", b="q1", kind="near", intensity=3),))
    assert interchangeable(request) == [["q0", "q1"]]
    # q0 perto da sala e q1 longe dela: deixam de ser iguais
    request = Request(site=SITE, rooms=rooms, relations=(Relation(a="s", b="q0", kind="near", intensity=3),
                                                         Relation(a="q1", b="s", kind="far", intensity=3)))
    assert interchangeable(request) == []


def test_frozen_alt3_is_alt2_mirrored():
    from conftest import frozen_plan
    from pygridplan.scoring.diversity import equivalents, mirrored

    alt2, alt3 = (relative_pattern(frozen_plan("small-lot", n)) for n in (2, 3))
    assert alt3 != mirrored(alt2)  # por id, escapava
    assert alt3 in equivalents(mirrored(alt2), SMALL_LOT_GROUPS)


def test_swapped_twins_are_the_same_plan():
    from conftest import frozen_plan

    plan = frozen_plan("small-lot", 2)
    rects = {r.id: r.rect for r in plan.rooms}
    rects["quarto1"], rects["quarto2"] = rects["quarto2"], rects["quarto1"]
    swapped = plan.model_copy(update={"rooms": tuple(r.model_copy(update={"rect": rects[r.id]}) for r in plan.rooms)})
    assert plan_distance(plan, swapped) > 0
    assert plan_distance(plan, swapped, SMALL_LOT_GROUPS) == 0.0


def test_equivalents_cover_every_permutation_once():
    from pygridplan.scoring.diversity import equivalents

    row = _plan(*(Rect(x=i * 1000, y=0, w=1000, h=1000) for i in range(4)))
    found = equivalents(relative_pattern(row), [["r0", "r1", "r2"]])
    assert len(found) == 6 and relative_pattern(row) in found
    # trocar dois cômodos que não estão em fila não muda o padrão: não se repete
    stacked = _plan(Rect(x=0, y=0, w=1000, h=1000), Rect(x=5000, y=0, w=1000, h=1000))
    assert len(equivalents(relative_pattern(stacked), [["r0"]])) == 1


def test_mirror_plan_keeps_the_house_in_place():
    from conftest import frozen_plan
    from pygridplan.scoring.diversity import mirror_plan, mirrored
    from pygridplan.scoring.score import bounding_box

    plan = frozen_plan("small-lot", 2)
    flipped = mirror_plan(plan)
    assert bounding_box(flipped) == bounding_box(plan)
    assert relative_pattern(flipped) == mirrored(relative_pattern(plan))
    assert mirror_plan(flipped) == plan
