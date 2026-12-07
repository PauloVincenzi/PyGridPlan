"""Oráculo "cabe?": regras de composição do mobiliário (design 5, regras 1–5 e 7–9; design 7.2)."""

import dataclasses

import pytest

from pygridplan.model.furniture import RoomSpec, load_furniture, set_spec
from pygridplan.model.request import FurnitureOverrides
from pygridplan.model.plan import Rect
from pygridplan.validation.furniture import DOOR_ZONE, FREE_ZONE, Placed, arrangement_errors, fits

DATA = load_furniture()
CASAL_NBR = set_spec("quarto_casal", "nbr", DATA)
TABLE_NBR = set_spec("copa", "nbr", DATA)  # só a mesa de 4, sem largura mínima de cômodo
TWIN_MCMV = set_spec("quarto_duplo", "mcmv", DATA)
BATH_MCMV = set_spec("banheiro", "mcmv", DATA)
SINGLE_NBR = set_spec("quarto_solteiro", "nbr", DATA)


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
    (SINGLE_NBR, 2000, 2000, None),
]


@pytest.mark.parametrize(("spec", "width", "depth", "walls"), FITTING)
def test_arrangement_respects_rules(spec, width, depth, walls):
    placed = fits(spec, width, depth, walls)
    assert placed is not None
    assert arrangement_errors(spec, width, depth, placed, walls) == []


def test_nightstand_may_sit_in_bed_side_zone():
    assert fits(CASAL_NBR, 2400, 2900) is not None
    # No casal a regra 7 não decide: o criado-mudo cabe ao lado do guarda-roupa, na parede oposta à cabeceira
    # (1600 + 500 ≤ 2400). No solteiro em 2000 × 2000 ela decide (conta à mão no relatório da tarefa 3).
    assert fits(SINGLE_NBR, 2000, 2000) is not None
    assert fits(with_item(SINGLE_NBR, "criado_mudo", nightstand=False), 2000, 2000) is None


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
