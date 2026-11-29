"""Paredes derivadas dos retângulos dos cômodos (modelo de eixos) e área útil.

As paredes não são armazenadas: arestas compartilhadas viram paredes internas,
trechos de lado sem vizinho viram paredes externas.
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict

from pygridplan.model.plan import Plan, Rect, Room

SideName = Literal["left", "right", "bottom", "top"]
OPPOSITE: dict[SideName, SideName] = {"left": "right", "right": "left", "bottom": "top", "top": "bottom"}


class Wall(BaseModel):
    model_config = ConfigDict(frozen=True)

    x1: int
    y1: int
    x2: int
    y2: int
    thickness_mm: int
    kind: Literal["ext", "int"]
    room_ids: tuple[str, ...]


def _side(r: Rect, name: SideName) -> tuple[int, int, int]:
    """(coordenada fixa, início, fim) do lado."""
    return {
        "left": (r.x, r.y, r.y2),
        "right": (r.x2, r.y, r.y2),
        "bottom": (r.y, r.x, r.x2),
        "top": (r.y2, r.x, r.x2),
    }[name]


def _shared(a: Rect, side: SideName, b: Rect) -> tuple[int, int] | None:
    """Trecho (comprimento > 0) do lado `side` de `a` encostado no lado oposto de `b`."""
    ca, lo_a, hi_a = _side(a, side)
    cb, lo_b, hi_b = _side(b, OPPOSITE[side])
    lo, hi = max(lo_a, lo_b), min(hi_a, hi_b)
    return (lo, hi) if ca == cb and lo < hi else None


def _uncovered(lo: int, hi: int, covers: list[tuple[int, int]]) -> list[tuple[int, int]]:
    gaps, pos = [], lo
    for c_lo, c_hi in sorted(covers):
        if c_lo > pos:
            gaps.append((pos, c_lo))
        pos = max(pos, c_hi)
    if pos < hi:
        gaps.append((pos, hi))
    return gaps


def _exterior_parts(room: Room, side: SideName, plan: Plan) -> list[tuple[int, int]]:
    _, lo, hi = _side(room.rect, side)
    covers = [s for o in plan.rooms if o.id != room.id if (s := _shared(room.rect, side, o.rect))]
    return _uncovered(lo, hi, covers)


def _segment(side: SideName, coord: int, lo: int, hi: int) -> tuple[int, int, int, int]:
    return (coord, lo, coord, hi) if side in ("left", "right") else (lo, coord, hi, coord)


def derive_walls(plan: Plan) -> list[Wall]:
    walls: list[Wall] = []
    rooms = plan.rooms
    for i, a in enumerate(rooms):
        for b in rooms[i + 1 :]:
            for side in OPPOSITE:
                if seg := _shared(a.rect, side, b.rect):
                    x1, y1, x2, y2 = _segment(side, _side(a.rect, side)[0], *seg)
                    walls.append(Wall(x1=x1, y1=y1, x2=x2, y2=y2, thickness_mm=plan.wall_int_mm,
                                      kind="int", room_ids=(a.id, b.id)))
    for room in rooms:
        for side in OPPOSITE:
            coord = _side(room.rect, side)[0]
            for lo, hi in _exterior_parts(room, side, plan):
                x1, y1, x2, y2 = _segment(side, coord, lo, hi)
                walls.append(Wall(x1=x1, y1=y1, x2=x2, y2=y2, thickness_mm=plan.wall_ext_mm,
                                  kind="ext", room_ids=(room.id,)))
    return walls


def _half_thickness(room: Room, side: SideName, plan: Plan) -> int:
    """Lado com qualquer trecho externo usa a espessura externa (conservador)."""
    exterior = bool(_exterior_parts(room, side, plan))
    return (plan.wall_ext_mm if exterior else plan.wall_int_mm) // 2


def useful_bounds(room: Room, plan: Plan) -> tuple[int, int, int, int]:
    """(x1, y1, x2, y2) das faces internas das paredes; pode ser invertido se o cômodo
    for menor que as próprias paredes (o validador acusa `too_small`)."""
    t = {side: _half_thickness(room, side, plan) for side in OPPOSITE}
    r = room.rect
    return r.x + t["left"], r.y + t["bottom"], r.x2 - t["right"], r.y2 - t["top"]


def useful_dims_mm(room: Room, plan: Plan) -> tuple[int, int]:
    x1, y1, x2, y2 = useful_bounds(room, plan)
    return x2 - x1, y2 - y1


def useful_area_mm2(room: Room, plan: Plan) -> int:
    w, h = useful_dims_mm(room, plan)
    return w * h


SIDE_ON_LOT = {"left": "left", "right": "right", "bottom": "front", "top": "back"}


def exterior_sides(room: Room, plan: Plan) -> set[str]:
    """Lados do cômodo (no referencial do lote) com algum trecho de parede externa."""
    return {SIDE_ON_LOT[side] for side in OPPOSITE if _exterior_parts(room, side, plan)}


def exterior_stretches(room: Room, plan: Plan) -> dict[str, list[tuple[int, int]]]:
    """Trechos de parede externa por lado do cômodo, no referencial do lote."""
    return {SIDE_ON_LOT[side]: _exterior_parts(room, side, plan) for side in OPPOSITE}


def side_clearance_mm(rect: Rect, plan: Plan) -> dict[str, int]:
    """Distância da face externa da parede à divisa, por lado do lote."""
    e, site = plan.wall_ext_mm // 2, plan.site
    return {"left": rect.x - e, "right": site.width_mm - rect.x2 - e, "front": rect.y - e, "back": site.depth_mm - rect.y2 - e}


def _facing(r: Rect, o: Rect, side: str, reach: int) -> tuple[int, int] | None:
    """Trecho do lado `side` de r que encara o cômodo o a menos de `reach` (as faces se olham, sem encostar)."""
    gap, lo, hi = {
        "front": (r.y - o.y2, o.x, o.x2), "back": (o.y - r.y2, o.x, o.x2),
        "left": (r.x - o.x2, o.y, o.y2), "right": (o.x - r.x2, o.y, o.y2),
    }[side]
    return (lo, hi) if 0 < gap < reach else None


def window_sides(room: Room, plan: Plan, min_distance_mm: int) -> set[str]:
    """Lados externos onde cabe janela: para a rua, ou a `min_distance_mm` da divisa (Código Civil, art. 1.301), e
    sem outra parede da casa a menos disso na frente dela (um recorte estreito é poço, não fachada)."""
    clearance = side_clearance_mm(room.rect, plan)
    found = set()
    for side, stretches in exterior_stretches(room, plan).items():
        if not stretches or (side != "front" and clearance[side] < min_distance_mm):
            continue
        walls = [f for o in plan.rooms if o.id != room.id if (f := _facing(room.rect, o.rect, side, min_distance_mm))]
        if any(_uncovered(lo, hi, walls) for lo, hi in stretches):
            found.add(side)
    return found
