"""Acesso potencial antes das portas: entrada (pela frente ou pela lateral) e alcançabilidade (design 5.1, 5.5)."""

from collections import deque

from pygridplan.model.catalog import CIRCULATION_TYPE, Catalog, RoomType
from pygridplan.model.plan import Plan, Room
from pygridplan.model.site_defaults import SiteDefaults, load_site_defaults
from pygridplan.model.walls import derive_walls, exterior_stretches, side_clearance_mm
from pygridplan.validation.checks import Issue

MIN_PASSAGE_MM = 900  # parede comum mínima para caber uma porta com folga


def passages(plan: Plan) -> dict[tuple[str, str], int]:
    """Comprimento total de parede interna compartilhada por par (ordem de `plan.rooms`)."""
    shared: dict[tuple[str, str], int] = {}
    for w in derive_walls(plan):
        if w.kind == "int":
            a, b = w.room_ids
            shared[(a, b)] = shared.get((a, b), 0) + abs(w.x2 - w.x1) + abs(w.y2 - w.y1)
    return shared


def min_side_passage_mm(defaults: SiteDefaults) -> int:
    """Recuo lateral em que cabem o muro e uma passagem até a porta."""
    return defaults.fence_thickness_mm + MIN_PASSAGE_MM


def _house_front_depth(plan: Plan) -> tuple[int, int]:
    front = min(r.rect.y for r in plan.rooms)
    return front, max(r.rect.y2 for r in plan.rooms) - front


def side_entrance_stretches(room: Room, plan: Plan) -> dict[str, list[tuple[int, int]]]:
    """Trechos de parede externa das laterais (y absoluto) que servem de entrada: com passagem (MIN_PASSAGE_MM) e
    começando na metade da frente da casa. Mais para trás é entrada pelos fundos (DEC-0148)."""
    front, depth = _house_front_depth(plan)
    stretches = exterior_stretches(room, plan)
    return {side: [(lo, hi) for lo, hi in stretches[side] if hi - lo >= MIN_PASSAGE_MM and 2 * (lo - front) <= depth]
            for side in ("left", "right")}


def entrances(room: Room, plan: Plan, defaults: SiteDefaults) -> dict[str, float]:
    """Por onde se entra vindo da rua (DEC-0148): lado do cômodo -> distância da fachada, como fração do fundo da casa.

    Vale a frente (0) ou uma lateral não encostada, com recuo que dê passagem e um trecho de `side_entrance_stretches`.
    """
    front, depth = _house_front_depth(plan)
    found = {"front": 0.0} if room.rect.y == front else {}
    clearance = side_clearance_mm(room.rect, plan)
    for side, stretches in side_entrance_stretches(room, plan).items():
        if stretches and side not in plan.site.attached_sides and clearance[side] >= min_side_passage_mm(defaults):
            found[side] = (min(lo for lo, _ in stretches) - front) / depth
    return found


def entrance_hub(kind: RoomType) -> float:
    """Quanto o cômodo serve de entrada principal: o `access_hub` dele, fora da zona íntima."""
    return 0.0 if kind.zone == "intima" else kind.access_hub or 0.0


def entry_value(plan: Plan, catalog: Catalog, defaults: SiteDefaults) -> tuple[float, str | None] | None:
    """Melhor entrada da casa (DEC-0148) e o cômodo dela: sala 1, cozinha 0,5 e os demais 0, menos a distância da
    fachada quando se entra pela lateral. Sem nenhum cômodo que sirva de entrada no programa, não se aplica."""
    hubs = {r.id: entrance_hub(catalog.get(r.type)) for r in plan.rooms}
    if not any(hubs.values()):
        return None
    options = [(hubs[r.id] * (1 - distance), hubs[r.id], r.id) for r in plan.rooms if hubs[r.id]
               for distance in entrances(r, plan, defaults).values()]
    value, _, room_id = max(options, key=lambda option: option[:2], default=(0.0, 0.0, None))
    return value, room_id


def check_entry(plan: Plan, catalog: Catalog, defaults: SiteDefaults) -> list[Issue]:
    entry = entry_value(plan, catalog, defaults)
    if entry is None:
        return []
    _, room_id = entry
    if room_id is None:
        return [Issue(code="no_main_entrance", message="nenhuma sala ou cozinha na frente, nem na lateral da metade da "
                                                       "frente: a entrada principal fica sem lugar natural")]
    if entrance_hub(catalog.get(next(r.type for r in plan.rooms if r.id == room_id))) == 1.0:
        return []
    return [Issue(code="kitchen_entrance", room_ids=(room_id,),
                  message=f"entrada principal só por {room_id}: alternativa, e não a entrada natural (pela sala)")]


def enters(here: RoomType, there: RoomType) -> bool:
    """Passa-se de `here` para o vizinho `there`: entra-se em qualquer vizinho; sai-se de um atravessável para qualquer
    um, e de um privativo só para os tipos do seu suite_access (quarto -> closet -> banheiro)."""
    return here.passage == "traversable" or there.id in here.suite_access


def check_access(plan: Plan, catalog: Catalog, defaults: SiteDefaults | None = None) -> list[Issue]:
    if not plan.rooms:
        return []
    defaults = defaults or load_site_defaults()
    types = {r.id: catalog.get(r.type) for r in plan.rooms}
    neighbors: dict[str, set[str]] = {r.id: set() for r in plan.rooms}
    for (a, b), length in passages(plan).items():
        if length >= MIN_PASSAGE_MM:
            neighbors[a].add(b)
            neighbors[b].add(a)

    gates = [r.id for r in plan.rooms if types[r.id].passage == "traversable" and entrances(r, plan, defaults)]
    issues: list[Issue] = []
    if not gates:
        issues.append(Issue(code="no_entrance", message="nenhum cômodo atravessável na frente da casa, nem na lateral da "
                                                        "metade da frente"))

    reached, queue = set(gates), deque(gates)
    while queue:
        here = types[current := queue.popleft()]
        for nxt in neighbors[current] - reached:
            if enters(here, types[nxt]):
                reached.add(nxt)
                queue.append(nxt)

    for r in plan.rooms:
        if r.id not in reached:
            issues.append(Issue(code="unreachable", message=f"{r.id}: sem acesso a partir da entrada",
                                room_ids=(r.id,)))
    return issues
