"""Modelo de mobiliário: perfis com fallback, personalização e conjunto de cada cômodo (design 4, 6, 9)."""

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict

from pygridplan.model.catalog import load_catalog
from pygridplan.model.request import FurnitureOverrides, Request
from pygridplan.model.sources import DATA_DIR, check_sourced, load_sources

DEFAULT_FURNITURE_PATH = DATA_DIR / "furniture.yaml"

# Quartos pela ordem da NBR 15575-1, que numera os dormitórios: 1.º casal, 2.º duas pessoas, 3.º uma pessoa
# (DEC-0139). Do 3.º em diante, todos usam o último conjunto.
BEDROOM_SETS = ("quarto_casal", "quarto_duplo", "quarto_solteiro")
BEDROOM_TYPE = "quarto"
# Ordem de composição dos assentos que faltam (design 6, regra 1): um sofá de 2, depois poltronas, uma a uma.
SEAT_FILLERS = ("sofa_2", "poltrona")
DINING_ITEM = "mesa_4"  # a mesa que vai para a sala sem sala de jantar nem copa (design 6, regra 2)


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class Dim(_Model):
    mm: int
    source: str


class Size(_Model):
    w: int
    d: int
    source: str


class FreeZoneDef(_Model):
    w: int | None = None
    d: int | None = None
    mm: int | None = None
    shape: Literal["circle"] | None = None
    rooms: tuple[str, ...] | None = None
    rooms_except: tuple[str, ...] = ()
    source: str


class Profile(_Model):
    name: str
    description: str
    fallback: str | None
    free_zones: dict[str, FreeZoneDef] = {}


class ItemDef(_Model):
    name: str
    footprint: Size
    by_profile: dict[str, Size] = {}
    wall: str | None = None
    zones: dict[str, str] = {}
    paired_side: str | None = None
    nightstand: bool = False
    short_side_on_wall: bool = False
    sleeps: int = 0
    seats: int = 0


class RoomSet(_Model):
    type: str
    default: bool = False
    items: tuple[str, ...]
    seats_from_beds: bool = False
    dining_unless: tuple[str, ...] = ()
    source: str


class FurnitureData(_Model):
    version: str
    updated: str
    default_profile: str
    profiles: dict[str, Profile]
    room_min_width: dict[str, dict[str, Dim]]
    door_zone_width: Dim
    clearances: dict[str, dict[str, Dim]]
    items: dict[str, ItemDef]
    room_sets: dict[str, RoomSet]


@dataclass(frozen=True)
class FreeZone:
    w: int
    d: int


@dataclass(frozen=True)
class ItemSpec:
    id: str
    name: str
    w: int
    d: int
    wall: bool
    zones: tuple[tuple[str, int], ...]  # (lado, folga em mm) ordenado por lado; folga ausente no perfil não entra
    side_zone: int | None
    nightstand: bool
    short_side_on_wall: bool
    sleeps: int
    seats: int


@dataclass(frozen=True)
class RoomSpec:
    items: tuple[ItemSpec, ...]
    min_width: int | None
    door_width: int
    door_depth: int
    circulation: int
    free_zones: tuple[FreeZone, ...]


def load_furniture(path: Path = DEFAULT_FURNITURE_PATH) -> FurnitureData:
    data = FurnitureData.model_validate(yaml.safe_load(Path(path).read_text(encoding="utf-8")))
    known = load_sources()

    def check(owner: str, source: str) -> None:
        check_sourced(owner, {"valor": 1}, {"valor": source}, known)

    for pid, profile in data.profiles.items():
        for zid, z in profile.free_zones.items():
            check(f"profiles.{pid}.free_zones.{zid}", z.source)
    for table_name, table in (("room_min_width", data.room_min_width), ("clearances", data.clearances)):
        for key, by_profile in table.items():
            for pid, dim in by_profile.items():
                check(f"{table_name}.{key}.{pid}", dim.source)
    check("door_zone_width", data.door_zone_width.source)
    for iid, item in data.items.items():
        check(f"items.{iid}", item.footprint.source)
        for pid, size in item.by_profile.items():
            check(f"items.{iid}.by_profile.{pid}", size.source)
    for sid, room_set in data.room_sets.items():
        check(f"room_sets.{sid}", room_set.source)
    for filler in SEAT_FILLERS:  # sem assentos, a composição dos assentos de `room_specs` não terminaria
        if data.items[filler].seats <= 0:
            raise ValueError(f"O item '{filler}' completa os assentos da sala e precisa ter assentos maiores que zero")
    return data


def _chain(profile: str, data: FurnitureData) -> list[str]:
    if profile not in data.profiles:
        raise ValueError(f"Perfil de mobiliário desconhecido: '{profile}'")
    chain: list[str] = []
    current: str | None = profile
    while current is not None:
        chain.append(current)
        current = data.profiles[current].fallback
    return chain


def _first(by_profile: dict, chain: list[str]):
    return next((by_profile[p] for p in chain if p in by_profile), None)


def _check_overrides(overrides: FurnitureOverrides, data: FurnitureData) -> None:
    for kind, given, known in (
        ("folga", overrides.clearances, data.clearances),
        ("item", overrides.items, data.items),
    ):
        for key in given:
            if key not in known:
                raise ValueError(f"Personalização com {kind} desconhecido: '{key}'")
    if overrides.room_min_width:
        types = load_catalog().types.keys() | data.room_min_width.keys()
        for key in overrides.room_min_width:
            if key not in types:
                raise ValueError(f"Personalização com tipo de cômodo desconhecido: '{key}'")


def _build(
    item_ids: list[str], room_type: str, profile: str, data: FurnitureData, overrides: FurnitureOverrides, label: str
) -> RoomSpec:
    """`label`: o conjunto (ou o cômodo, numa lista explícita), para as mensagens de erro."""
    chain = _chain(profile, data)

    def clearance(key: str) -> int | None:
        if key in overrides.clearances:
            return overrides.clearances[key]
        dim = _first(data.clearances[key], chain)
        return dim.mm if dim else None

    items = []
    for item_id in item_ids:
        defn = data.items[item_id]
        size = overrides.items.get(item_id) or _first(defn.by_profile, chain) or defn.footprint
        zones = {side: clearance(key) for side, key in defn.zones.items()}
        side_zone = zones.pop("side", None)
        if side_zone is not None and defn.paired_side and item_ids.count(item_id) >= 2:
            side_zone = max(side_zone, clearance(defn.paired_side) or 0)
        items.append(ItemSpec(
            id=item_id, name=defn.name, w=size.w, d=size.d, wall=defn.wall is not None,
            zones=tuple(sorted((s, v) for s, v in zones.items() if v is not None)),
            side_zone=side_zone, nightstand=defn.nightstand, short_side_on_wall=defn.short_side_on_wall,
            sleeps=defn.sleeps, seats=defn.seats,
        ))

    min_width = overrides.room_min_width.get(room_type)
    if min_width is None and room_type in data.room_min_width:
        dim = _first(data.room_min_width[room_type], chain)
        min_width = dim.mm if dim else None

    free: dict[str, FreeZone] = {}
    for p in chain:
        for zid, z in data.profiles[p].free_zones.items():
            applies = (z.rooms is None or room_type in z.rooms) and room_type not in z.rooms_except
            if applies and zid not in free:
                free[zid] = FreeZone(z.mm or 0, z.mm or 0) if z.shape == "circle" else FreeZone(z.w or 0, z.d or 0)

    circulation = clearance("circulacao") or 0
    if circulation <= 0:  # a zona da porta e o alcance (design 5, regras 5 e 6) dependem dela
        raise ValueError(
            f"A circulação de '{label}' no perfil '{profile}' é de {circulation} mm; ela precisa ser maior que zero"
        )
    return RoomSpec(
        items=tuple(items),
        min_width=min_width,
        door_width=data.door_zone_width.mm,
        door_depth=clearance("frente_porta") or circulation,
        circulation=circulation,
        free_zones=tuple(free.values()),
    )


def _set(set_id: str, data: FurnitureData):
    if set_id not in data.room_sets:
        raise ValueError(f"Conjunto de mobiliário desconhecido: '{set_id}'")
    return data.room_sets[set_id]


def set_spec(
    set_id: str, profile: str, data: FurnitureData, overrides: FurnitureOverrides = FurnitureOverrides()
) -> RoomSpec:
    """Itens base do conjunto, sem as regras do programa."""
    _check_overrides(overrides, data)
    room_set = _set(set_id, data)
    return _build(list(room_set.items), room_set.type, profile, data, overrides, set_id)


def room_specs(request: Request, data: FurnitureData) -> dict[str, RoomSpec]:
    """Conjunto de cada cômodo com conjunto ou com lista explícita não vazia."""
    overrides = request.furniture_overrides
    _check_overrides(overrides, data)
    present = {r.type for r in request.rooms}

    plan: dict[str, tuple[list[str], str, str | None]] = {}  # cômodo -> (itens, tipo, conjunto)
    bedroom = 0
    for room in request.rooms:
        position = bedroom
        if room.type == BEDROOM_TYPE:
            bedroom += 1
        if room.furniture is not None and not isinstance(room.furniture, str):
            if room.furniture:
                plan[room.id] = (list(room.furniture), room.type, None)
            continue
        if room.furniture is not None:
            set_id = room.furniture
        elif room.type == BEDROOM_TYPE:
            set_id = BEDROOM_SETS[min(position, len(BEDROOM_SETS) - 1)]
        else:
            set_id = next((s for s, v in data.room_sets.items() if v.default and v.type == room.type), None)
            if set_id is None:
                continue
        plan[room.id] = (list(_set(set_id, data).items), room.type, set_id)

    for item_id in (i for ids, _, _ in plan.values() for i in ids):
        if item_id not in data.items:
            raise ValueError(f"Item de mobiliário desconhecido: '{item_id}'")
    beds = sum(data.items[i].sleeps for ids, _, _ in plan.values() for i in ids)

    specs = {}
    for room_id, (ids, room_type, set_id) in plan.items():
        if set_id is not None:
            room_set = data.room_sets[set_id]
            if room_set.seats_from_beds:
                seats = sum(data.items[i].seats for i in ids)
                added = 0
                while seats < beds:
                    filler = SEAT_FILLERS[min(added, len(SEAT_FILLERS) - 1)]
                    ids.append(filler)
                    seats += data.items[filler].seats
                    added += 1
            if room_set.dining_unless and not present & set(room_set.dining_unless):
                ids.append(DINING_ITEM)
        specs[room_id] = _build(ids, room_type, request.furniture_profile, data, overrides, set_id or room_id)
    return specs


def profile_label(request: Request, data: FurnitureData) -> str:
    ov = request.furniture_overrides
    custom = len(ov.clearances) + len(ov.items) + len(ov.room_min_width)
    parts = [data.profiles[request.furniture_profile].name, "impor" if request.furniture_rule == "enforce" else "só avisar"]
    if custom:
        parts.append("1 valor personalizado" if custom == 1 else f"{custom} valores personalizados")
    return " · ".join(parts)
