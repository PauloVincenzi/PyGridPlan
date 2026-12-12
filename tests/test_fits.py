"""Oráculo "cabe?": regras de composição do mobiliário (design 5, regras 1–9; design 7.2)."""

import dataclasses

import pytest

import pygridplan.validation.furniture as oracle
from pygridplan.model.furniture import ItemSpec, RoomSpec, load_furniture, set_spec
from pygridplan.model.request import FurnitureOverrides
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Plan, Rect, Room, Site
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.model.walls import exterior_stretches, useful_bounds
from pygridplan.validation.access import entrances
from pygridplan.validation.furniture import (
    DOOR_ZONE,
    FREE_ZONE,
    Placed,
    arrangement_errors,
    check_furniture,
    door_walls,
    fits,
    reachable,
)

DATA = load_furniture()
CASAL_NBR = set_spec("quarto_casal", "nbr", DATA)
TABLE_NBR = set_spec("copa", "nbr", DATA)  # só a mesa de 4, sem largura mínima de cômodo
TWIN_MCMV = set_spec("quarto_duplo", "mcmv", DATA)
BATH_MCMV = set_spec("banheiro", "mcmv", DATA)
SINGLE_NBR = set_spec("quarto_solteiro", "nbr", DATA)
SINGLE_MCMV = set_spec("quarto_solteiro", "mcmv", DATA)


def with_item(spec: RoomSpec, item_id: str, **changes) -> RoomSpec:
    items = tuple(dataclasses.replace(i, **changes) if i.id == item_id else i for i in spec.items)
    return dataclasses.replace(spec, items=items)


def test_double_bedroom_nbr_fits_240_by_290():
    assert fits(CASAL_NBR, 2400, 2900) is not None


def test_double_bedroom_nbr_does_not_fit_240_by_280():
    assert fits(CASAL_NBR, 2400, 2800) is None
    assert fits(CASAL_NBR, 2800, 2400) is None


def test_double_bedroom_nbr_needs_240_width():
    assert fits(CASAL_NBR, 2300, 3500) is None


FITTING = [
    (CASAL_NBR, 2400, 2900, None),
    (CASAL_NBR, 2900, 2400, None),
    (CASAL_NBR, 2400, 2900, [("left", 0, 900)]),
    (TABLE_NBR, 1950, 2300, None),
    (TWIN_MCMV, 2600, 3600, None),
    (BATH_MCMV, 2000, 2500, None),
    (SINGLE_NBR, 1500, 2900, None),
]


@pytest.mark.parametrize(("spec", "width", "depth", "walls"), FITTING)
def test_arrangement_respects_rules(spec, width, depth, walls):
    placed = fits(spec, width, depth, walls)
    assert placed is not None
    assert arrangement_errors(spec, width, depth, placed, walls) == []
    assert reachable(width, depth, placed, placed[len(spec.items)].body, spec.circulation)


def test_nightstand_may_sit_in_bed_side_zone():
    assert fits(CASAL_NBR, 2400, 2900) is not None
    # No casal a regra 7 não decide: o criado-mudo cabe ao lado do guarda-roupa, na parede oposta à cabeceira
    # (1600 + 500 ≤ 2400). No solteiro em 1500 × 2900 ela decide: a cama em pé com a zona lateral ocupa 1300 da largura
    # (sobram 200) e o armário com a zona ocupa os 1000 de cima (sobram 300); o criado-mudo de 500 só cabe na zona da
    # cama, junto da cabeceira. Sem a regra não há arranjo, nem ignorando o alcance.
    assert fits(SINGLE_NBR, 1500, 2900) is not None
    assert fits(with_item(SINGLE_NBR, "criado_mudo", nightstand=False), 1500, 2900) is None


def test_table_short_side_may_touch_wall():
    assert fits(TABLE_NBR, 1950, 2300) is not None
    assert fits(with_item(TABLE_NBR, "mesa_4", short_side_on_wall=False), 1950, 2300) is None


def test_twin_beds_mcmv_side_by_side():
    assert fits(TWIN_MCMV, 2600, 3600) is not None
    assert fits(TWIN_MCMV, 2500, 3000) is None


def test_free_zone_blocks_bodies_not_zones():
    placed = fits(BATH_MCMV, 2000, 2500)
    assert placed is not None
    n = len(BATH_MCMV.items)
    square = next(p.body for p in placed[n + 1:] if p.item == FREE_ZONE and (p.body.w, p.body.h) == (1500, 1500))
    assert not any(p.body.overlaps_interior(square) for p in placed[:n])
    zones = [z for p in placed[:n] for z in p.zones] + [placed[n].body]
    assert any(z.overlaps_interior(square) for z in zones)


def test_door_zone_restricted_to_given_walls():
    placed = fits(CASAL_NBR, 2400, 2900, door_walls=[("left", 0, 900)])
    assert placed is not None
    door = placed[len(CASAL_NBR.items)]
    assert door.item == DOOR_ZONE
    assert door.body.x == 0 and door.body.y >= 0 and door.body.y2 <= 900
    assert door.rotation == 270
    assert fits(CASAL_NBR, 2400, 2900, door_walls=[("left", 0, 700)]) is None


def test_fits_is_deterministic():
    assert fits(TWIN_MCMV, 2600, 3600) == fits(TWIN_MCMV, 2600, 3600)


def test_min_width_applies_to_shorter_side():
    assert BATH_MCMV.min_width == 1500
    assert fits(BATH_MCMV, 4000, 1400) is None
    assert arrangement_errors(BATH_MCMV, 4000, 1400, ()) != []


def test_zero_clearance_means_no_zone():
    spec = set_spec("quarto_casal", "nbr", DATA, FurnitureOverrides(clearances={"lateral_cama": 0}))
    placed = fits(spec, 2400, 2900)
    assert placed is not None
    assert len(placed[0].zones) == 1  # só o pé da cama
    assert arrangement_errors(spec, 2400, 2900, placed) == []


def test_arrangement_errors_catches_broken_arrangements():
    placed = fits(CASAL_NBR, 2400, 2900)
    assert placed is not None
    n = len(CASAL_NBR.items)
    bed, door = placed[0], placed[n]
    door_on_bed = door.body.model_copy(update={"x": bed.body.x, "y": bed.body.y})
    assert arrangement_errors(CASAL_NBR, 2400, 2900, placed[:n] + (dataclasses.replace(door, body=door_on_bed),)) != []
    assert arrangement_errors(CASAL_NBR, 2400, 2900, placed[:n]) != []  # sem a zona da porta
    assert arrangement_errors(CASAL_NBR, 2400, 2900, (dataclasses.replace(bed, zones=()),) + placed[1:]) != []


def r(x: int, y: int, w: int, h: int) -> Rect:
    return Rect(x=x, y=y, w=w, h=h)


# A conta à mão do design 5, em 2400 × 2900: cabeceira embaixo, criado-mudo na faixa lateral junto da cabeceira,
# guarda-roupa e porta na parede de cima.
HAND_CASAL_NBR = (
    Placed("cama_casal", r(500, 0, 1400, 1900), 0,
           (r(500, 1900, 1400, 500), r(0, 0, 500, 1900), r(1900, 0, 500, 1900))),
    Placed("criado_mudo", r(0, 0, 500, 500), 0, (r(0, 500, 500, 500),)),
    Placed("guarda_roupa_casal", r(0, 2400, 1600, 500), 180, (r(0, 1900, 1600, 500),)),
    Placed(DOOR_ZONE, r(1600, 2400, 800, 500), 180, ()),
)


def test_arrangement_errors_applies_nightstand_rule():
    assert arrangement_errors(CASAL_NBR, 2400, 2900, HAND_CASAL_NBR) == []
    no_rule = with_item(CASAL_NBR, "criado_mudo", nightstand=False)
    assert arrangement_errors(no_rule, 2400, 2900, HAND_CASAL_NBR) == [
        "Criado-mudo invade a zona de uso de Cama de casal"
    ]
    # criado-mudo na faixa lateral, mas com as costas na parede da esquerda, e não na da cabeceira
    side_wall = Placed("criado_mudo", r(0, 0, 500, 500), 270, (r(500, 0, 500, 500),))
    errors = arrangement_errors(CASAL_NBR, 2400, 2900, HAND_CASAL_NBR[:1] + (side_wall,) + HAND_CASAL_NBR[2:])
    assert "Criado-mudo invade a zona de uso de Cama de casal" in errors


# Alcance (regra 6). Cômodo 2000 × 3000: porta embaixo; estante com as costas na parede de cima e a zona de uso
# logo abaixo; uma barra que vai da parede esquerda até deixar uma passagem de `gap` na direita.
def barred_room(gap: int) -> tuple[Placed, ...]:
    return (
        Placed("barra", r(0, 800, 2000 - gap, 500), 0, ()),
        Placed("estante_tv", r(0, 2500, 800, 500), 180, (r(0, 2000, 800, 500),)),
    )


DOOR_BELOW = r(0, 0, 800, 500)


def test_reachable_false_when_body_splits_room():
    split = (Placed("barra", r(0, 800, 2000, 500), 0, ()),) + barred_room(600)[1:]
    assert not reachable(2000, 3000, split, DOOR_BELOW, 500)
    assert reachable(2000, 3000, barred_room(600), DOOR_BELOW, 500)


def test_reachable_respects_circulation_width():
    assert not reachable(2000, 3000, barred_room(450), DOOR_BELOW, 500)
    assert reachable(2000, 3000, barred_room(500), DOOR_BELOW, 500)
    assert reachable(2000, 3000, barred_room(450), DOOR_BELOW, 400)
    # exato na resolução do oráculo (10 mm): 760 passa em 760 e não em 750
    assert not reachable(2000, 3000, barred_room(750), DOOR_BELOW, 760)
    assert reachable(2000, 3000, barred_room(760), DOOR_BELOW, 760)


def test_reachable_ignores_door_and_free_zone_entries():
    free = (Placed(DOOR_ZONE, DOOR_BELOW, 0, ()), Placed(FREE_ZONE, r(0, 0, 2000, 3000), 0, ()))
    assert reachable(2000, 3000, barred_room(500) + free, DOOR_BELOW, 500)


# Uma divisória sem encosto, com zona de uso na frente e atrás, da largura do cômodo de 1000: atravessada, ela
# separa a porta de uma das zonas; girada, não cabe. Com 1500 de largura sobra a passagem de 500; com 1450, não.
DIVIDER = RoomSpec(
    items=(ItemSpec(id="divisoria", name="Divisória", w=1000, d=500, wall=False,
                    zones=(("back", 500), ("front", 500)), side_zone=None, nightstand=False,
                    short_side_on_wall=False, sleeps=0, seats=0),),
    min_width=None, door_width=800, door_depth=500, circulation=500, free_zones=(),
)


def test_fits_rejects_layout_without_reach():
    assert fits(DIVIDER, 1000, 1500) is None
    assert fits(DIVIDER, 1450, 1500) is None
    placed = fits(DIVIDER, 1500, 1500)
    assert placed is not None
    assert reachable(1500, 1500, placed, placed[1].body, 500)
    # Solteiro nbr em 2000 × 2000: as regras 1–5 e 7–9 admitem arranjos, mas em todos uma zona fica sem passagem de
    # 500 até a porta; o oráculo escolhe a passagem no próprio modelo e confirma que não há arranjo com alcance.
    assert fits(SINGLE_NBR, 2000, 2000) is None


def test_larger_room_still_fits():
    # A escada da tarefa 5 supõe monotonia. O laço de cortes antigo dava None em 2400 × 3850 (limite de voltas).
    assert fits(CASAL_NBR, 2400, 3500) is not None
    assert fits(CASAL_NBR, 2400, 3850) is not None


# Solteiro mcmv: a força bruta (posições múltiplas de 50) acha arranjo nesses tamanhos, e o laço de cortes com a
# quebra de simetria dava None (cortes por relação proibiam também posições com alcance).
@pytest.mark.parametrize(("width", "depth"), [(2200, 2450), (2250, 2450), (2300, 2450), (2350, 2450), (2450, 2350)])
def test_single_mcmv_brute_force_points_fit(width, depth):
    placed = fits(SINGLE_MCMV, width, depth)
    assert placed is not None
    assert arrangement_errors(SINGLE_MCMV, width, depth, placed) == []
    assert reachable(width, depth, placed, placed[len(SINGLE_MCMV.items)].body, SINGLE_MCMV.circulation)


def test_reach_starts_at_any_window_touching_the_door():
    # Solteiro ergonomico em 1900 × 2050 (circulação 600): no arranjo da força bruta, o criado-mudo fica na zona da
    # cama, junto da porta, e a primeira janela de 600 passa por cima dele tocando a zona da porta, sem caber nela.
    spec = set_spec("quarto_solteiro", "ergonomico", DATA)
    placed = fits(spec, 1900, 2050)
    assert placed is not None
    assert arrangement_errors(spec, 1900, 2050, placed) == []
    assert reachable(1900, 2050, placed, placed[len(spec.items)].body, spec.circulation)


# Zona da porta mais estreita que a circulação (800 < 900, ou 400 < 500 de profundidade): nenhuma janela cabe nela,
# mas a janela de um nó grosso que a toca é ponto de partida.
@pytest.mark.parametrize("clearances", [{"circulacao": 900}, {"frente_porta": 400}])
def test_door_narrower_than_circulation_still_roots_reach(clearances):
    spec = set_spec("quarto_solteiro", "nbr", DATA, FurnitureOverrides(clearances=clearances))
    assert min(spec.door_width, spec.door_depth) < spec.circulation
    placed = fits(spec, 2500, 3000)
    assert placed is not None
    assert arrangement_errors(spec, 2500, 3000, placed) == []
    assert reachable(2500, 3000, placed, placed[len(spec.items)].body, spec.circulation)


# Fora dos quartos (sala, cozinha, banheiro): todo arranjo que o oráculo devolve passa no verificador independente.
NON_BEDROOM = [
    ("sala_estar", 2400, 2400), ("sala_estar", 3000, 3500), ("sala_estar", 3500, 4500),
    ("cozinha", 1500, 2500), ("cozinha", 1900, 1900), ("cozinha", 2500, 3500),
    ("banheiro", 1100, 2000), ("banheiro", 1400, 1400), ("banheiro", 1800, 2400),
]


@pytest.mark.parametrize(("set_id", "width", "depth"), NON_BEDROOM)
def test_non_bedroom_fits_pass_the_checker(set_id, width, depth):
    spec = set_spec(set_id, "nbr", DATA)
    placed = fits(spec, width, depth)
    assert placed is not None
    assert arrangement_errors(spec, width, depth, placed) == []
    assert reachable(width, depth, placed, placed[len(spec.items)].body, spec.circulation)


def test_single_mcmv_2200_by_2450_has_reachable_arrangement():
    # O contraexemplo: armário em cima à esquerda, cama encostada à direita, porta embaixo. Com a cama 100 mm para a
    # esquerda (e a porta junto) nenhuma relação entre corpos e zonas muda, mas a zona do criado-mudo fica sem passagem.
    def arrangement(x: int) -> tuple[Placed, ...]:
        return (
            Placed("cama_solteiro", r(x, 0, 900, 1900), 0, (r(x - 500, 0, 500, 1900),)),
            Placed("criado_mudo", r(1700, 1900, 500, 500), 90, (r(1200, 1900, 500, 500),)),
            Placed("armario_solteiro", r(0, 1950, 1200, 500), 180, (r(0, 1450, 1200, 500),)),
            Placed(DOOR_ZONE, r(x - 800, 0, 800, 1200), 0, ()),
            Placed(FREE_ZONE, r(x - 1200, 410, 1200, 1500), 0, ()),
        )

    for x, reach in ((1300, True), (1200, False)):
        placed = arrangement(x)
        assert arrangement_errors(SINGLE_MCMV, 2200, 2450, placed) == []
        assert reachable(2200, 2450, placed, placed[3].body, SINGLE_MCMV.circulation) is reach


def test_exhausted_budget_returns_none(monkeypatch):
    monkeypatch.setattr(oracle, "SOLVE_BUDGET_S", 1e-9)
    assert fits(CASAL_NBR, 2400, 2900) is None


# Checagem exata na planta (design 7.4): paredes de porta e arranjo em mm absolutos.
CATALOG = load_catalog()
DEFAULTS = load_site_defaults()
SITE = Site(width_mm=20000, depth_mm=20000)


def bedroom_row(q1_width: int) -> Plan:
    """Circulação, q1 e q2 lado a lado na frente. q1 tem paredes internas (50 mm de cada lado) à esquerda e à direita e
    externas (75 mm) embaixo e em cima: útil de (q1_width − 100) × 3100. q2 tem 2800 × 3100 úteis."""
    return Plan(site=SITE, rooms=(
        Room(id="c", type="circulacao", rect=Rect(x=5000, y=1000, w=1000, h=4000)),
        Room(id="q1", type="quarto", rect=Rect(x=6000, y=1000, w=q1_width, h=3250)),
        Room(id="q2", type="quarto", rect=Rect(x=6000 + q1_width, y=1000, w=2925, h=3250)),
    ))


def test_door_walls_follow_access_rules():
    plan = bedroom_row(2700)
    # a parede com a circulação (3250 mm em comum), recortada ao útil e em coordenadas locais; não a parede com q2
    assert door_walls(plan, "q1", CATALOG, DEFAULTS) == [("left", 0, 3100)]
    assert door_walls(plan, "q2", CATALOG, DEFAULTS) == []  # o único vizinho é outro quarto (privativo)


def test_door_walls_on_the_right_and_top_sides():
    # menor do M1.2: os lados direito e superior; útil de q: x de 6075 a 8650 e y de 1075 a 4200
    q = Room(id="q", type="quarto", rect=Rect(x=6000, y=1000, w=2700, h=3250))
    right = Room(id="c", type="circulacao", rect=Rect(x=8700, y=1000, w=1000, h=4250))
    top = Room(id="c2", type="circulacao", rect=Rect(x=6000, y=4250, w=2700, h=1000))
    plan = Plan(site=SITE, rooms=(q, right, top))
    assert sorted(door_walls(plan, "q", CATALOG, DEFAULTS)) == [("right", 0, 3125), ("top", 0, 2575)]


def test_door_walls_of_a_suite_follow_suite_access():
    # menor do M1.2: do quarto (privativo) entra-se no banheiro da suíte (suite_access), mas não do banheiro no quarto
    plan = bedroom_row(2700).model_copy(update={"rooms": (
        Room(id="c", type="circulacao", rect=Rect(x=5000, y=1000, w=1000, h=4000)),
        Room(id="q1", type="quarto", rect=Rect(x=6000, y=1000, w=2700, h=3250)),
        Room(id="b", type="banheiro", rect=Rect(x=8700, y=1000, w=1800, h=3250)),
    )})
    assert door_walls(plan, "b", CATALOG, DEFAULTS) == [("left", 0, 3100)]  # a parede com o quarto
    assert door_walls(plan, "q1", CATALOG, DEFAULTS) == [("left", 0, 3100)]  # só a circulação, não o banheiro


def test_door_walls_include_side_entrance():
    # sala na frente, encostada no recuo lateral esquerdo livre (DEC-0169); à direita, um quarto
    sala = Room(id="sala", type="sala", rect=Rect(x=2000, y=1000, w=4000, h=4000))
    q = Room(id="q", type="quarto", rect=Rect(x=6000, y=1000, w=3000, h=4000))
    plan = Plan(site=SITE, rooms=(sala, q))
    assert entrances(sala, plan, DEFAULTS).keys() == {"front", "left"}
    # útil: x de 2075 a 5950, y de 1075 a 4925; a parede do fundo é externa, mas não é entrada
    assert sorted(door_walls(plan, "sala", CATALOG, DEFAULTS)) == [("bottom", 0, 3875), ("left", 0, 3850)]



def test_door_walls_skip_side_stretch_in_back_half():
    # a lateral esquerda da sala tem dois trechos externos, separados pelo quarto "a"; a casa vai de y = 1000 a 7000.
    # O de trás começa em 4500, na metade do fundo: porta ali é entrada pelos fundos (DEC-0148), e não conta.
    sala = Room(id="sala", type="sala", rect=Rect(x=2000, y=1000, w=4000, h=6000))
    a = Room(id="a", type="quarto", rect=Rect(x=1000, y=3000, w=1000, h=1500))
    q = Room(id="q", type="quarto", rect=Rect(x=6000, y=1000, w=3000, h=6000))
    plan = Plan(site=SITE, rooms=(sala, a, q))
    assert exterior_stretches(sala, plan)["left"] == [(1000, 3000), (4500, 7000)]
    # útil: x de 2075 a 5950, y de 1075 a 6925
    assert sorted(door_walls(plan, "sala", CATALOG, DEFAULTS)) == [("bottom", 0, 3875), ("left", 0, 1925)]

def test_check_furniture_fills_plan():
    plan = bedroom_row(2700)
    checked, issues = check_furniture(plan, {"q1": CASAL_NBR}, CATALOG, DEFAULTS, {"q1": (2400, 2900)})
    assert issues == []
    assert checked.rooms == plan.rooms
    x1, y1, x2, y2 = useful_bounds(plan.rooms[1], plan)
    useful = Rect(x=x1, y=y1, w=x2 - x1, h=y2 - y1)
    assert (useful.w, useful.h) == (2600, 3100)
    assert [p.item for p in checked.furniture] == [i.id for i in CASAL_NBR.items]  # sem zona da porta nem área livre
    for p in checked.furniture:
        assert p.room_id == "q1" and useful.contains(p.rect) and all(useful.contains(z) for z in p.zones)

    def shift(rect: Rect) -> Rect:
        return Rect(x=rect.x + x1, y=rect.y + y1, w=rect.w, h=rect.h)

    local = fits(CASAL_NBR, 2600, 3100, [("left", 0, 3100)])  # determinístico: o mesmo arranjo, transladado
    assert local is not None
    assert [(p.rect, p.rotation, p.zones) for p in checked.furniture] == [
        (shift(q.body), q.rotation, tuple(shift(z) for z in q.zones)) for q in local[:len(CASAL_NBR.items)]
    ]


def test_check_furniture_reports_no_fit_with_sizes():
    plan = bedroom_row(2300)  # 2,20 m úteis de largura, abaixo dos 2,40 m do casal
    # o mínimo é (lado mínimo da escada, área do `min_rect`): o que o modelo exige
    checked, issues = check_furniture(plan, {"q1": CASAL_NBR}, CATALOG, DEFAULTS, {"q1": (2400, 6_960_000)})
    assert checked.furniture == ()
    [issue] = issues
    assert (issue.code, issue.room_ids) == ("furniture_no_fit", ("q1",))
    assert issue.message == "q1: o mobiliário não cabe em 2,20 × 3,10 m úteis (lado mín. 2,40 m · área mín. 6,96 m²)"
    assert issue.recommended == pytest.approx(6.96)
    assert issue.actual == pytest.approx(6.82)


def test_no_fit_message_and_report_table_round_measures_the_same_way():
    plan = bedroom_row(2300)
    _, [issue] = check_furniture(plan, {"q1": CASAL_NBR}, CATALOG, DEFAULTS, {"q1": (2625, 7_615_000)})
    # 2625 mm e 7,615 m² arredondam para cima, como na tabela do relatório
    assert "(lado mín. 2,63 m · área mín. 7,62 m²)" in issue.message


def test_check_furniture_without_door_wall_or_useful_area_is_no_fit():
    plan = bedroom_row(2700)
    assert fits(SINGLE_NBR, 2800, 3100) is not None  # com a porta livre, q2 cabe; sem parede de porta, não
    checked, issues = check_furniture(plan, {"q2": SINGLE_NBR, "q1": CASAL_NBR}, CATALOG, DEFAULTS, {})
    assert {p.room_id for p in checked.furniture} == {"q1"}
    [issue] = issues
    assert issue.room_ids == ("q2",)
    # o cômodo é maior que o mínimo: o motivo é a falta de parede de porta, e não as medidas
    assert issue.message == "q2: o mobiliário não cabe porque o cômodo não tem parede de porta válida"
    assert issue.code == "furniture_no_fit" and issue.recommended is None
    _, issues = check_furniture(plan, {"q2": SINGLE_NBR}, CATALOG, DEFAULTS, {"q2": (1450, 2_972_500)})
    assert [i.message for i in issues] == ["q2: o mobiliário não cabe porque o cômodo não tem parede de porta válida"]

    tiny = Plan(site=SITE, rooms=(Room(id="q", type="quarto", rect=Rect(x=1000, y=1000, w=100, h=3000)),))
    _, issues = check_furniture(tiny, {"q": SINGLE_NBR}, CATALOG, DEFAULTS, {})  # útil invertido: não cabe, sem erro
    assert [(i.code, i.actual) for i in issues] == [("furniture_no_fit", 0.0)]
