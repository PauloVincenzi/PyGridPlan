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


def entrance_sides(room: Room, plan: Plan, defaults: SiteDefaults) -> set[str]:
    """Lados por onde se entra vindo da rua (DEC-0148): a frente, ou uma lateral não encostada, com recuo que dê
    passagem e parede que comece na metade da frente da casa. Mais para trás é entrada pelos fundos."""
    front = min(r.rect.y for r in plan.rooms)
    back = max(r.rect.y2 for r in plan.rooms)
    sides = {"front"} if room.rect.y == front else set()
    stretches, clearance = exterior_stretches(room, plan), side_clearance_mm(room.rect, plan)
    for side in ("left", "right"):
        if side not in plan.site.attached_sides and clearance[side] >= min_side_passage_mm(defaults) and any(
                hi - lo >= MIN_PASSAGE_MM and 2 * lo <= front + back for lo, hi in stretches[side]):
            sides.add(side)
    return sides


def entrance_hub(kind: RoomType) -> float:
    """Quanto o cômodo serve de entrada principal: o `access_hub` dele, fora da zona íntima."""
    return 0.0 if kind.zone == "intima" else kind.access_hub or 0.0


def entry_value(plan: Plan, catalog: Catalog, defaults: SiteDefaults) -> tuple[float, str | None] | None:
    """Melhor entrada da casa (DEC-0148) e o cômodo dela: sala 1, cozinha 0,5 e os demais 0.
    Sem nenhum cômodo que sirva de entrada no programa, não se aplica."""
    hubs = {r.id: entrance_hub(catalog.get(r.type)) for r in plan.rooms}
    if not any(hubs.values()):
        return None
    reachable = [r for r in plan.rooms if hubs[r.id] and entrance_sides(r, plan, defaults)]
    best = max(reachable, key=lambda r: hubs[r.id], default=None)
    return (hubs[best.id], best.id) if best else (0.0, None)


def check_entry(plan: Plan, catalog: Catalog, defaults: SiteDefaults) -> list[Issue]:
    entry = entry_value(plan, catalog, defaults)
    if entry is None or entry[0] == 1.0:
        return []
    if entry[1] is None:
        return [Issue(code="no_main_entrance", message="nenhuma sala ou cozinha na frente, nem na lateral da metade da "
                                                       "frente: a entrada principal fica sem lugar natural")]
    return [Issue(code="kitchen_entrance", room_ids=(entry[1],),
                  message=f"entrada principal só por {entry[1]}: alternativa, e não a entrada natural (pela sala)")]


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

    entrances = [r.id for r in plan.rooms if types[r.id].passage == "traversable" and entrance_sides(r, plan, defaults)]
    issues: list[Issue] = []
    if not entrances:
        issues.append(Issue(code="no_entrance", message="nenhum cômodo atravessável na frente da casa, nem na lateral da "
                                                        "metade da frente"))

    # entra-se em qualquer vizinho; sai-se de um atravessável para qualquer um,
    # e de um privativo só para os tipos do seu suite_access (quarto -> closet -> banheiro)
    reached, queue = set(entrances), deque(entrances)
    while queue:
        here = types[current := queue.popleft()]
        for nxt in neighbors[current] - reached:
            if here.passage == "traversable" or types[nxt].id in here.suite_access:
                reached.add(nxt)
                queue.append(nxt)

    for r in plan.rooms:
        if r.id not in reached:
            issues.append(Issue(code="unreachable", message=f"{r.id}: sem acesso a partir da entrada",
                                room_ids=(r.id,)))
    return issues
