"""Caminhos dentro da casa, antes das portas (DEC-0148): corredor sem sobra e banheiro social.

Um corredor é medido no eixo do lado maior. Cada vizinho o toca num intervalo desse eixo: uma porta de 900 mm cabe em
qualquer ponto do intervalo; quem toca a ponta do corredor (o lado menor) é um ponto no começo ou no fim.
"""

from itertools import product

from pygridplan.model.catalog import CIRCULATION_TYPE, Catalog
from pygridplan.model.plan import Plan, Rect, Room
from pygridplan.validation.access import MIN_PASSAGE_MM, entrance_hub, passages

Span = tuple[int, int]  # intervalo no eixo do corredor, a partir do começo dele; um ponto quando toca a ponta


class _House:
    """Vizinhança da planta: quem tem passagem com quem e como cada um toca cada corredor."""

    def __init__(self, plan: Plan, catalog: Catalog):
        self.rooms = {r.id: r for r in plan.rooms}
        self.kinds = {r.id: catalog.get(r.type) for r in plan.rooms}
        self.near: dict[str, set[str]] = {r.id: set() for r in plan.rooms}
        for (a, b), length in passages(plan).items():
            if length >= MIN_PASSAGE_MM:
                self.near[a].add(b)
                self.near[b].add(a)
        self.halls = [r for r in plan.rooms if r.type == CIRCULATION_TYPE]
        self.hall_ids = {h.id for h in self.halls}
        self.baths = {i for i, k in self.kinds.items() if k.passage == "private" and k.wet}
        self.bedrooms = {i for i, k in self.kinds.items() if k.passage == "private" and k.stay == "prolonged"}
        best = max((entrance_hub(k) for k in self.kinds.values()), default=0.0)
        self.social = {i for i, k in self.kinds.items() if best and entrance_hub(k) == best}

    def in_suite(self, room_id: str) -> bool:
        return any(self.rooms[room_id].type in self.kinds[o].suite_access for o in self.near[room_id])

    def open_to_hall(self) -> list[str]:
        """Privativos da zona íntima que precisam abrir para a circulação: os que não abrem para a própria suíte."""
        return [i for i, k in self.kinds.items() if k.passage == "private" and k.zone == "intima" and not self.in_suite(i)]

    def parts_without(self, hall: Room) -> list[set[str]]:
        """Grupos de atravessáveis que se ligam sem passar pelo corredor e encostam nele, a partir de onde se chega."""
        pending = [i for i, k in self.kinds.items() if k.passage == "traversable" and i != hall.id]
        parts: list[set[str]] = []
        while pending:
            part, queue = {pending[0]}, [pending[0]]
            while queue:
                for nxt in self.near[queue.pop()] & set(pending) - part:
                    part.add(nxt)
                    queue.append(nxt)
            pending = [i for i in pending if i not in part]
            if part & self.near[hall.id]:
                parts.append(part)
        return sorted(parts, key=lambda part: -max(entrance_hub(self.kinds[i]) for i in part))

    def hosts(self, hall: Room) -> set[str]:
        """Por onde se chega ao corredor: os vizinhos de maior `access_hub` do lado da entrada."""
        parts = self.parts_without(hall)
        options = parts[0] & self.near[hall.id] if parts else set()
        best = max((self.kinds[i].access_hub or 0.0 for i in options), default=0.0)
        return {i for i in options if (self.kinds[i].access_hub or 0.0) == best}

    def spans(self, hall: Room, room_id: str) -> list[Span]:
        return _spans(hall.rect, self.rooms[room_id].rect)


def _length(hall: Rect) -> int:
    return max(hall.w, hall.h)


def _spans(hall: Rect, room: Rect) -> list[Span]:
    """Onde o cômodo toca o corredor com espaço para uma porta."""
    if hall.w >= hall.h:
        start, length, a, b = hall.x, hall.w, room.x, room.x2
        cross = min(hall.y2, room.y2) - max(hall.y, room.y)
        beside = room.y2 == hall.y or room.y == hall.y2
    else:
        start, length, a, b = hall.y, hall.h, room.y, room.y2
        cross = min(hall.x2, room.x2) - max(hall.x, room.x)
        beside = room.x2 == hall.x or room.x == hall.x2
    spans: list[Span] = []
    if cross >= MIN_PASSAGE_MM and b == start:
        spans.append((0, 0))
    if cross >= MIN_PASSAGE_MM and a == start + length:
        spans.append((length, length))
    lo, hi = max(a - start, 0), min(b - start, length)
    if beside and hi - lo >= MIN_PASSAGE_MM:
        spans.append((lo, hi))
    return spans


def _door_end(span: Span, start: int) -> int | None:
    """Fim da primeira porta do trecho, a partir de `start`; None se não couber."""
    lo, hi = span
    if lo == hi:  # ponta do corredor
        return lo if start <= lo else None
    end = max(lo, start) + MIN_PASSAGE_MM
    return end if end <= hi else None


def _needed(groups: list[list[Span]], length: int) -> int:
    """Menor trecho do corredor em que cada grupo tem porta (um grupo se satisfaz com qualquer dos seus trechos)."""
    if not groups:
        return 0
    starts = {0} | {max(hi - MIN_PASSAGE_MM, 0) for g in groups for _, hi in g} | {lo for g in groups for lo, _ in g}
    best = length
    for start in starts:
        ends = [min((e for s in g if (e := _door_end(s, start)) is not None), default=None) for g in groups]
        if all(e is not None for e in ends):
            best = min(best, max(MIN_PASSAGE_MM, *(e - start for e in ends if e is not None)))
    return best


def corridor_lengths(plan: Plan, catalog: Catalog) -> tuple[int, int]:
    """(comprimento necessário, comprimento real) da circulação, somando os corredores.

    O necessário é o menor trecho em que ainda cabem as portas de quem depende do corredor: um dos cômodos por onde se
    chega a ele, os privativos íntimos, um banheiro, os cômodos de uso concentrado que só têm acesso natural por ele e
    os atravessáveis que, sem ele, ficariam isolados.
    """
    house = _House(plan, catalog)
    needed = length = 0
    for hall in house.halls:
        near, hosts = house.near[hall.id], house.hosts(hall)
        dependents = [{i} for i in house.open_to_hall() if i in near]
        dependents += [{i} for i in near if house.kinds[i].concentrated_use
                       and not any((house.kinds[o].access_hub or 0) >= 1 for o in house.near[i])]
        dependents += [house.baths & near] + [part & near for part in house.parts_without(hall)[1:]]
        groups = [[s for i in group for s in house.spans(hall, i)] for group in (hosts, *dependents)]
        # sem ninguém que dependa dele, o corredor inteiro sobra
        needed += _needed([g for g in groups if g], _length(hall.rect)) if any(dependents) else 0
        length += _length(hall.rect)
    return needed, length


def circulation_value(plan: Plan, catalog: Catalog) -> float | None:
    """Função x ausência de sobra (design 21.2); sem cômodo de circulação o critério não se aplica.

    Função: fração dos privativos da zona íntima que abrem para a circulação. Quem abre para a própria suíte (closet,
    banheiro de suíte) não entra na conta. Sobra: o comprimento que não serve a nenhum acesso, em relação ao necessário.
    """
    house = _House(plan, catalog)
    if not house.halls:
        return None
    needing = house.open_to_hall()
    served = sum(bool(house.near[i] & house.hall_ids) for i in needing) / len(needing) if needing else 1.0
    needed, length = corridor_lengths(plan, catalog)
    return served * max(0.0, 1 - (length - needed) / needed) if needed else 0.0


def social_bath_value(plan: Plan, catalog: Catalog) -> float | None:
    """Quanto a visita chega a um banheiro sem passar pela porta dos quartos: 1 − quartos por cuja porta ela é obrigada
    a passar ÷ quartos do corredor. Vale 1 se um banheiro ou lavabo abre direto para a área social.
    Sem circulação, sem banheiro ou sem área social, não se aplica."""
    house = _House(plan, catalog)
    if not (house.halls and house.baths and house.social):
        return None
    if any(house.near[b] & house.social for b in house.baths):
        return 1.0
    best = 0.0
    for hall in house.halls:
        near = house.near[hall.id]
        bedrooms = [house.spans(hall, i) for i in house.bedrooms & near]
        starts = [s for i in house.hosts(hall) for s in house.spans(hall, i)]
        ends = [s for i in house.baths & near for s in house.spans(hall, i)]
        for start, end in product(starts, ends):
            passed = sum(all(_before(span, start, end) for span in spans) for spans in bedrooms)
            best = max(best, 1 - passed / len(bedrooms) if bedrooms else 1.0)
    return best


def _before(bedroom: Span, start: Span, bath: Span) -> bool:
    """A porta do quarto fica, em qualquer posição, entre a chegada ao corredor e a porta do banheiro."""
    if bath[0] >= start[1]:  # caminha para o fim do corredor
        return start[1] <= bedroom[0] and bedroom[1] <= bath[0]
    if start[0] >= bath[1]:  # caminha para o começo
        return bath[1] <= bedroom[0] and bedroom[1] <= start[0]
    return False  # o banheiro fica em frente à chegada
