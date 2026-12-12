import pytest

from pygridplan.generators.cpsat import DEFAULT_BATCHES as BATCHES, solve_layout
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Site
from pygridplan.model.request import Request, RoomRequest, load_request
from pygridplan.scoring.diversity import plan_distance, relative_pattern
from pygridplan.validation.checks import check_recommendations, validate_geometry
from test_request import BASIC_PROGRAM

pytestmark = pytest.mark.slow  # roda o solver: fora da suíte rápida (pytest -m "not slow")


@pytest.fixture(scope="module")
def solved():
    request, catalog = load_request(BASIC_PROGRAM), load_catalog()
    return request, catalog, solve_layout(request, catalog, batches=BATCHES)


def test_solution_is_valid(solved):
    _, _, plan = solved
    assert plan is not None
    assert validate_geometry(plan) == []


def test_respects_setbacks_and_grid(solved):
    _, catalog, plan = solved
    assert not [i for i in check_recommendations(plan, catalog) if i.code == "setback"]
    for r in plan.rooms:
        assert all(v % 100 == 0 for v in (r.rect.x, r.rect.y, r.rect.w, r.rect.h))


def test_respects_minimums(solved):
    # DEC-0139 (resposta 2): num cômodo com conjunto, o piso é a escada, e o mínimo do catálogo só avisa; nos demais,
    # a largura do catálogo continua sendo piso, e a área só avisa (DEC-0191)
    from pygridplan.generators.cpsat import GRID, MAX_ASPECT
    from pygridplan.model.furniture import load_furniture, room_specs
    from pygridplan.model.walls import useful_dims_mm
    from pygridplan.validation.furniture import staircase

    request, catalog, plan = solved
    specs = room_specs(request, load_furniture())
    assert specs  # a premissa: o pedido tem cômodos com conjunto
    assert not [i for i in check_recommendations(plan, catalog)
                if i.code == "min_width" and i.room_ids[0] not in specs]
    for r in plan.rooms:
        if r.id in specs:
            min_side = staircase(specs[r.id], GRID, plan.wall_ext_mm, MAX_ASPECT).min_side
            assert min_side is not None and min(useful_dims_mm(r, plan)) >= min_side, r.id


def test_forbidden_pattern_is_avoided(solved):
    request, catalog, first = solved
    second = solve_layout(request, catalog, batches=BATCHES, forbidden=[relative_pattern(first)], min_diff=3)
    assert second is not None
    pairs = len(relative_pattern(first))
    assert plan_distance(first, second) >= 3 / pairs


def test_infeasible_returns_none():
    # cada cômodo precisa de >= 2,55 m nos dois sentidos; num lote útil de 4,85 m só cabe um
    site = Site(width_mm=5000, depth_mm=5000)
    rooms = (RoomRequest(id="s", type="sala"), RoomRequest(id="q1", type="quarto"), RoomRequest(id="q2", type="quarto"))
    assert solve_layout(Request(site=site, rooms=rooms), load_catalog(), batches=BATCHES) is None


def test_zero_batches_is_rejected():
    # no CP-SAT, 0 lote significa "sem limite": a busca rodaria até provar o ótimo, sem orçamento nenhum
    with pytest.raises(ValueError, match="batches"):
        solve_layout(load_request(BASIC_PROGRAM), load_catalog(), batches=0)


def _small_rooms_request():
    rooms = (RoomRequest(id="sala", type="sala"), RoomRequest(id="cozinha", type="cozinha"),
             RoomRequest(id="despensa", type="despensa"), RoomRequest(id="deposito", type="deposito"))
    return Request(site=Site(width_mm=10000, depth_mm=25000), rooms=rooms)


def test_small_rooms_get_real_passage_and_usable_size():
    from pygridplan.validation.access import check_access

    plan = solve_layout(_small_rooms_request(), load_catalog(), batches=BATCHES)
    assert plan is not None
    assert check_access(plan, load_catalog()) == []
    assert all(min(r.rect.w, r.rect.h) >= 1100 for r in plan.rooms)  # porta (900) + paredes


def test_no_sliver_gaps_between_rooms(solved):
    _, _, plan = solved
    rooms = plan.rooms
    for i, a in enumerate(rooms):
        for b in rooms[i + 1:]:
            for gap in (b.rect.x - a.rect.x2, a.rect.x - b.rect.x2, b.rect.y - a.rect.y2, a.rect.y - b.rect.y2):
                assert gap < 0 or gap == 0 or gap >= 900, (a.id, b.id, gap)


def test_big_lot_is_feasible():
    site = Site(width_mm=100000, depth_mm=100000)
    rooms = (RoomRequest(id="sala", type="sala"), RoomRequest(id="quarto", type="quarto"),
             RoomRequest(id="banheiro", type="banheiro"))
    assert solve_layout(Request(site=site, rooms=rooms), load_catalog(), batches=BATCHES) is not None


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_solutions_are_globally_reachable(seed):
    from pygridplan.validation.access import check_access

    request, catalog = load_request(BASIC_PROGRAM), load_catalog()
    plan = solve_layout(request, catalog, seed=seed, batches=BATCHES)
    assert check_access(plan, catalog) == []


def test_house_on_front_setback_and_centered(solved):
    _, _, plan = solved
    assert min(r.rect.y for r in plan.rooms) == 4100  # recuo frontal 4 000 + meia parede 75, na grade
    left = min(r.rect.x for r in plan.rooms) - 1600
    right = 8400 - max(r.rect.x2 for r in plan.rooms)
    assert abs(left - right) <= 100


def test_attached_left_touches_left_bound():
    request = load_request(BASIC_PROGRAM)
    request = request.model_copy(update={"site": request.site.model_copy(update={"attached_sides": frozenset({"left"})})})
    plan = solve_layout(request, load_catalog(), batches=BATCHES)
    assert min(r.rect.x for r in plan.rooms) == 100


def test_generated_house_is_compact(solved):
    from pygridplan.scoring.score import score_plan

    request, catalog, plan = solved
    criteria = {c.name: c.value for c in score_plan(plan, request, catalog).criteria}
    assert criteria["compactness"] >= 0.95
    assert "enclosed_void" not in [i.code for i in validate_geometry(plan)]


def test_three_bedrooms_tend_to_match():
    types = ("sala", "cozinha", "banheiro", "circulacao", "quarto", "quarto", "quarto")
    request = Request(site=Site(width_mm=12000, depth_mm=30000),
                      rooms=tuple(RoomRequest(id=f"{t}{i}", type=t) for i, t in enumerate(types)))
    plan = solve_layout(request, load_catalog(), batches=BATCHES)
    dims = [tuple(sorted((r.rect.w, r.rect.h))) for r in plan.rooms if r.type == "quarto"]
    assert len(set(dims)) < 3


def test_rooms_without_target_do_not_inflate():
    # hall e sala de jantar não têm área-alvo; não podem crescer para "encher" o bloco
    types = ("sala", "cozinha", "banheiro", "quarto", "hall", "sala_jantar")
    request = Request(site=Site(width_mm=20000, depth_mm=40000),
                      rooms=tuple(RoomRequest(id=t, type=t) for t in types))
    plan = solve_layout(request, load_catalog(), batches=BATCHES)
    from pygridplan.model.walls import useful_area_mm2

    # critério original do M1.1 (DEC-0104 desfaz a DEC-0095): antes da correção a sala de jantar chegava a 20 m²
    for rid in ("hall", "sala_jantar"):
        room = next(r for r in plan.rooms if r.id == rid)
        assert useful_area_mm2(room, plan) / 1e6 < 8.0, rid


def test_intimate_rooms_open_to_the_circulation(solved):
    # a circulação tem função (design 21.2): quartos e banheiro abrem para ela ou para a própria suíte
    from pygridplan.validation.access import MIN_PASSAGE_MM, passages

    _, catalog, plan = solved
    touching = {frozenset(pair) for pair, length in passages(plan).items() if length >= MIN_PASSAGE_MM}
    kinds = {r.id: catalog.get(r.type) for r in plan.rooms}
    for room in plan.rooms:
        if kinds[room.id].passage == "private" and kinds[room.id].zone == "intima":
            hosts = [o.id for o in plan.rooms if frozenset((room.id, o.id)) in touching
                     and (o.type == "circulacao" or room.type in kinds[o.id].suite_access)]
            assert hosts, room.id


def test_circulation_is_a_narrow_strip_linking_rooms(solved):
    from pygridplan.validation.access import MIN_PASSAGE_MM, passages

    _, _, plan = solved
    hall = next(r for r in plan.rooms if r.type == "circulacao")
    assert min(hall.rect.w, hall.rect.h) <= 1500
    linked = [pair for pair, length in passages(plan).items() if hall.id in pair and length >= MIN_PASSAGE_MM]
    assert len(linked) >= 2


def test_entrance_is_not_through_the_circulation(solved):
    _, catalog, plan = solved
    front = min(r.rect.y for r in plan.rooms)
    assert any(r.rect.y == front and r.type != "circulacao" and catalog.get(r.type).passage == "traversable"
               for r in plan.rooms)


def test_rooms_are_not_too_elongated(solved):
    _, _, plan = solved
    for r in plan.rooms:
        if r.type != "circulacao":
            assert max(r.rect.w, r.rect.h) <= 2.5 * min(r.rect.w, r.rect.h), r.id


REQUESTS = BASIC_PROGRAM.parent


@pytest.mark.parametrize("name,attached", [("one-bedroom", ()), ("small-lot", ("left",)), ("basic-program", ()),
                                           ("three-bedroom", ()), ("large-house", ())])
def test_benchmark_requests_give_full_block_with_sane_areas(name, attached):
    # metas da calibração (DEC-0087/0089): bloco cheio, áreas perto do alvo, planta válida
    from pygridplan.scoring.score import score_plan
    from pygridplan.validation.access import check_access

    request, catalog = load_request(REQUESTS / f"{name}.json"), load_catalog()
    request = request.model_copy(update={"site": request.site.model_copy(update={"attached_sides": frozenset(attached)})})
    plan = solve_layout(request, catalog, batches=BATCHES)
    assert plan is not None
    assert validate_geometry(plan) == [] and check_access(plan, catalog) == []
    criteria = {c.name: c.value for c in score_plan(plan, request, catalog).criteria}
    assert criteria["compactness"] >= 0.95
    assert criteria["area_fit"] >= 0.75


def test_tiny_explicit_target_stays_feasible():
    # alvo pedido abaixo do mínimo da sala (largura 2,40 m): a janela de área (0,7 a 1,5 x) não pode inviabilizar
    rooms = (RoomRequest(id="sala", type="sala", target_area_m2=2.0), RoomRequest(id="cozinha", type="cozinha"))
    plan = solve_layout(Request(site=Site(width_mm=10000, depth_mm=25000), rooms=rooms), load_catalog(), batches=BATCHES)
    assert plan is not None


def test_unreachable_target_explains_requested_areas():
    # alvo pedido maior que o lote: a mensagem soma os pisos de área que o gerador exige, não só os mínimos
    from pygridplan.generators.cpsat import GenerationError, generate_alternatives

    rooms = (RoomRequest(id="sala", type="sala", target_area_m2=500), RoomRequest(id="cozinha", type="cozinha"))
    with pytest.raises(GenerationError, match="áreas pedidas"):
        generate_alternatives(Request(site=Site(width_mm=10000, depth_mm=25000), rooms=rooms), load_catalog(),
                              batches=BATCHES)


def test_bare_room_width_floor_is_capped_by_its_set():
    # DEC-0191: num lote de 2,30 m, o solteiro com `[]` só cabe porque a largura do catálogo (2,10 m) desce ao lado que
    # o conjunto exigiria em `enforce` (1,55 m no mcmv). Sem o teto ligado ao modelo, não há planta
    from pygridplan.model.plan import Setbacks
    from pygridplan.model.walls import useful_dims_mm

    site = Site(width_mm=2300, depth_mm=20000, setbacks=Setbacks(front=0, back=0, left=0, right=0))
    request = Request(site=site, rooms=(RoomRequest(id="c", type="circulacao"),
                                        RoomRequest(id="q", type="quarto_solteiro", furniture=())),
                      window_rule="relaxed", furniture_profile="mcmv")
    plan = solve_layout(request, load_catalog(), batches=3)
    assert plan is not None
    room = next(r for r in plan.rooms if r.id == "q")
    assert 1550 <= min(useful_dims_mm(room, plan)) < 2100
