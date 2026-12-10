"""Diversidade entre plantas pelo padrão de posições relativas (design 9)."""

from collections.abc import Mapping, Sequence
from itertools import permutations, product

from pygridplan.model.furniture import RoomSpec
from pygridplan.model.plan import Plan
from pygridplan.model.request import Request
from pygridplan.scoring.score import bounding_box

# por par (i, j): (i à esquerda de j, à direita, à frente, atrás)
Pattern = dict[tuple[str, str], tuple[bool, bool, bool, bool]]
Groups = Sequence[Sequence[str]]  # cômodos intercambiáveis


def relative_pattern(plan: Plan) -> Pattern:
    rooms = plan.rooms
    return {
        (a.id, b.id): (a.rect.x2 <= b.rect.x, b.rect.x2 <= a.rect.x, a.rect.y2 <= b.rect.y, b.rect.y2 <= a.rect.y)
        for i, a in enumerate(rooms)
        for b in rooms[i + 1 :]
    }


def mirrored(pattern: Pattern) -> Pattern:
    """Padrão da mesma planta espelhada na largura (esquerda e direita trocadas)."""
    return {pair: (right, left, front, back) for pair, (left, right, front, back) in pattern.items()}


def mirror_plan(plan: Plan) -> Plan:
    """A planta espelhada na largura, no mesmo lugar do lote. Não espelha o mobiliário: só vale antes da checagem
    exata, quando `plan.furniture` ainda está vazio."""
    assert not plan.furniture, "mirror_plan não espelha o mobiliário"
    box = bounding_box(plan)
    return plan.model_copy(update={"rooms": tuple(
        r.model_copy(update={"rect": r.rect.model_copy(update={"x": box.x + box.x2 - r.rect.x2})}) for r in plan.rooms)})


def interchangeable(request: Request, specs: Mapping[str, RoomSpec] | None = None) -> list[list[str]]:
    """Grupos de cômodos com o mesmo pedido (tipo, área-alvo e relações): trocá-los de lugar dá a mesma planta. Com
    `specs`, também o mesmo conjunto de mobiliário (ou os dois sem): a ordem fixa do modelo (design 7.3)."""
    specs = specs or {}
    relations = {(frozenset((r.a, r.b)), r.kind, r.intensity) for r in request.relations}

    def same(a: str, b: str) -> bool:
        swap = {a: b, b: a}
        return {(frozenset(swap.get(x, x) for x in pair), kind, level) for pair, kind, level in relations} == relations

    groups: list[list[str]] = []
    first: dict[str, tuple[str, float | None, RoomSpec | None]] = {}
    for r in request.rooms:
        key = (r.type, r.target_area_m2, specs.get(r.id))
        group = next((g for g in groups if first[g[0]] == key and same(g[0], r.id)), None)
        if group is not None:
            group.append(r.id)
        else:
            groups.append([r.id])
            first[r.id] = key
    return [g for g in groups if len(g) > 1]


def equivalents(pattern: Pattern, groups: Groups) -> list[Pattern]:
    """O padrão e os que saem dele trocando cômodos intercambiáveis, sem repetição."""
    found: list[Pattern] = []
    for choice in product(*(permutations(g) for g in groups)):
        new = {old_id: new_id for g, perm in zip(groups, choice) for old_id, new_id in zip(g, perm)}
        renamed: Pattern = {}
        for (a, b), (left, right, front, back) in pattern.items():
            pair = (new.get(a, a), new.get(b, b))
            if pair in pattern:
                renamed[pair] = (left, right, front, back)
            else:  # o par existe na ordem contrária
                renamed[pair[1], pair[0]] = (right, left, back, front)
        if renamed not in found:
            found.append(renamed)
    return found


def plan_distance(a: Plan, b: Plan, groups: Groups = ()) -> float:
    """Fração de pares cuja posição relativa mudou de verdade: nenhuma relação que valia
    numa planta vale na outra (estar "à direita e também atrás" não difere de "à direita").
    Com `groups`, vale o melhor emparelhamento dos cômodos intercambiáveis."""
    pa, pb = relative_pattern(a), relative_pattern(b)
    if pa.keys() != pb.keys():
        raise ValueError("as plantas não têm os mesmos cômodos na mesma ordem")
    differs = min(sum(not any(x and y for x, y in zip(pa[k], other[k])) for k in pa) for other in equivalents(pb, groups))
    return differs / len(pa) if pa else 0.0
