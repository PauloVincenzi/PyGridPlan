"""Oráculo "cabe?": o mobiliário de um cômodo, com as zonas de uso, num retângulo W × D (design 5 e 7.2).

Coordenadas locais do cômodo: origem no canto inferior esquerdo, x ao longo da largura, y ao longo da profundidade.
No giro 0, as costas do móvel olham para -y (a parede de baixo) e a frente para +y; `w` corre em x e `d` em y;
`left` é o lado -x e `right` o lado +x. O giro r ∈ {0, 90, 180, 270} roda o móvel r graus no sentido anti-horário
(o mesmo ângulo do INSERT no DXF). Zona de uso: retângulo colado a um lado do corpo, com o comprimento desse lado e a
profundidade da folga. O alcance (regra 6) entra no modelo como condição suficiente, com retângulos de passagem, e
`reachable` o confere à parte. A escada (design 7.3) dá, a partir de `fits`, a menor profundidade útil de cada largura
útil na grade do gerador.
"""

import hashlib
import json
import os
from collections.abc import Mapping, Sequence
from contextlib import suppress
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import cast

import ortools
from ortools.sat.python import cp_model

from pygridplan.model.catalog import Catalog
from pygridplan.model.furniture import ItemSpec, RoomSpec
from pygridplan.model.plan import PlacedItem, Plan, Rect, Rotation
from pygridplan.model.site_defaults import SiteDefaults
from pygridplan.model.sources import DATA_DIR
from pygridplan.model.walls import SIDE_ON_LOT, derive_walls, exterior_stretches, useful_bounds
from pygridplan.validation.access import MIN_PASSAGE_MM, enters, entrances, side_entrance_stretches
from pygridplan.validation.checks import Issue

# Unidade do modelo CP-SAT, em mm (design 7.2). Os dados são múltiplos dela; fora disso, o cômodo é arredondado para
# baixo e os móveis, folgas e zonas para cima (o lado conservador). O resultado volta em mm, nessa grade.
UNIT = 10
DOOR_ZONE = "zona_porta"
FREE_ZONE = "area_livre"
ROTATIONS = (0, 90, 180, 270)
# Direções (graus anti-horários a partir de +x): para onde olha cada lado do móvel no giro 0; onde fica cada parede.
SIDE_ANGLE = {"right": 0, "front": 90, "left": 180, "back": 270}
WALL_ANGLE = {"right": 0, "top": 90, "left": 180, "bottom": 270}
LATERAL = ("left", "right")  # lados longos da cama e lados menores da mesa
# Retângulos de passagem opcionais do alcance (regra 6), além das zonas de uso e da zona da porta. Calibrado por
# varredura de 19 124 pontos (10 conjuntos × 4 perfis): com 2 nenhum ponto dá None onde 4 acha arranjo, e subir a 4 só
# multiplica o tempo por ~6. Dados e scripts: docs/research/notes/Bancada do gerador/raw-data/m1-2/oracle/.
PASSAGES = 2
# Teto de tempo determinístico do CP-SAT por chamada de `fits`; esgotado, dá None (não confirmado = não cabe,
# design 7.2). Medido na tarefa 5: nas 40 escadas, só 4 chamadas o esgotam (quarto_duplo mcmv), e as 4 dão INFEASIBLE
# refeitas com 60 s.
SOLVE_BUDGET_S = 1.0
# Maior lado externo (mm) que a escada procura, o mesmo para todo lote (o do furniture-minimums): um conjunto cujo menor
# quadrado passa dele tem escada vazia. Abaixo dele, o teto de cada largura é a proporção máxima do gerador.
STAIR_MAX_SIDE_MM = 8000
# Cache em disco das escadas (design 7.6), no out/ da raiz do repositório, fora do git. A chave leva, além dos
# argumentos, o código deste módulo, o lado universal (MIN_PASSAGE_MM) e a versão do OR-Tools, que decide quais
# chamadas esgotam o orçamento: mudar qualquer um invalida o cache. Um arquivo ilegível é recalculado. A variável de
# ambiente PYGRIDPLAN_CACHE_DIR troca a pasta (os testes a usam, e os subprocessos a herdam).
CACHE_DIR = Path(os.environ.get("PYGRIDPLAN_CACHE_DIR") or DATA_DIR.parent / "out" / "cache")
_SOURCE_HASH = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

Segment = tuple[str, int, int]  # (parede, início, fim) em mm locais: ao longo de x em bottom/top, de y em left/right


@dataclass(frozen=True)
class Placed:
    item: str
    body: Rect
    rotation: int
    zones: tuple[Rect, ...]


def _down(mm: int) -> int:
    return mm // UNIT


def _up(mm: int) -> int:
    return -(-mm // UNIT)


def _angle(side: str, rotation: int) -> int:
    return (SIDE_ANGLE[side] + rotation) % 360


def _glue(x1, x2, y1, y2, angle: int, depth: int):
    """Cantos (x1, x2, y1, y2) da faixa de profundidade `depth` colada ao lado do retângulo que olha para `angle`."""
    return {
        0: (x2, x2 + depth, y1, y2),
        90: (x1, x2, y2, y2 + depth),
        180: (x1 - depth, x1, y1, y2),
        270: (x1, x2, y1 - depth, y1),
    }[angle]


def _sized(zones: tuple[tuple[str, int], ...]) -> list[tuple[str, int]]:
    """Folga 0 (personalização) = sem zona."""
    return [(side, mm) for side, mm in zones if mm > 0]


def _edge(x1, x2, y1, y2, angle: int, width: int, depth: int):
    """(coordenada do lado que olha para `angle`, coordenada da parede desse lado)."""
    return {0: (x2, width), 90: (y2, depth), 180: (x1, 0), 270: (y1, 0)}[angle]


@dataclass
class _Vars:
    x1: cp_model.IntVar
    x2: cp_model.IntVar
    y1: cp_model.IntVar
    y2: cp_model.IntVar

    def corners(self):
        return self.x1, self.x2, self.y1, self.y2


@dataclass
class _Box(_Vars):
    rotations: tuple[int, ...]
    rot: list[cp_model.IntVar]  # um literal por giro
    ix: cp_model.IntervalVar
    iy: cp_model.IntervalVar


def reachable(width: int, depth: int, placed: Sequence[Placed], door: Rect, circulation: int) -> bool:
    """Regra 6: toda zona de uso se liga à porta por espaço livre de corpos com `circulation` de largura.

    Grade de UNIT, a resolução do oráculo: exata em coordenadas múltiplas de UNIT; fora delas, arredondada para o lado
    conservador (o cômodo para dentro, os corpos para fora: toda célula que um corpo toca fica ocupada; a circulação
    para cima). Uma janela é um quadrado livre de circulação × circulação dentro do cômodo; erodir o espaço livre por
    meia circulação é o mesmo que andar com as posições da janela. O flood fill parte de toda janela que toca a porta e
    anda uma célula por vez (4 vizinhos). Uma zona de uso é alcançada se divide ao menos uma célula com uma janela
    alcançada. A zona da porta e as áreas livres são espaço livre; as áreas livres não são zonas de uso e não pedem
    alcance."""
    g = UNIT
    c = -(-circulation // g)
    nx, ny = width // g - c + 1, depth // g - c + 1  # posições da janela pelo canto inferior esquerdo, em células

    def windows(rect: Rect) -> tuple[range, range]:
        """Posições das janelas que dividem ao menos uma célula com `rect`."""
        return (range(max(rect.x // g - c + 1, 0), min(-(-rect.x2 // g), nx)),
                range(max(rect.y // g - c + 1, 0), min(-(-rect.y2 // g), ny)))

    free = [[True] * ny for _ in range(nx)]  # vazio se o cômodo não comporta nenhuma janela
    for p in placed:
        if p.item not in (DOOR_ZONE, FREE_ZONE):
            xs, ys = windows(p.body)
            for i in xs:
                free[i][ys.start:ys.stop] = [False] * len(ys)
    xs, ys = windows(door)
    stack = [(i, j) for i in xs for j in ys if free[i][j]]
    seen = set(stack)
    while stack:
        i, j = stack.pop()
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < nx and 0 <= b < ny and free[a][b] and (a, b) not in seen:
                seen.add((a, b))
                stack.append((a, b))
    zones = [windows(z) for p in placed for z in p.zones]
    return all(any((i, j) in seen for i in xs for j in ys) for xs, ys in zones)


# Zona de uso no modelo: lado, retângulo, literal de ativa (None = sempre) e, se ela é grossa (os dois lados ≥ a
# circulação), o literal "livre de corpos e alcançada", com o qual ela serve de nó do alcance.
_Zone = tuple[str, _Vars, cp_model.LiteralT | None, cp_model.IntVar | None]


def fits(
    spec: RoomSpec, width: int, depth: int, door_walls: Sequence[Segment] | None = None
) -> tuple[Placed, ...] | None:
    """Um arranjo que cumpre as regras de composição, com alcance, ou None. Ordem: os itens do conjunto, a zona da
    porta e as áreas livres. `door_walls=None` libera a porta em qualquer parede. None também quando o tempo passa de
    SOLVE_BUDGET_S (não confirmado = não cabe, design 7.2)."""
    if spec.min_width is not None and min(width, depth) < spec.min_width:
        return None
    W, D = _down(width), _down(depth)
    c = _up(spec.circulation)
    m = cp_model.CpModel()

    def rect_vars() -> _Vars:
        return _Vars(m.new_int_var(0, W, ""), m.new_int_var(0, W, ""), m.new_int_var(0, D, ""), m.new_int_var(0, D, ""))

    def flush(b: _Vars, angle: int, enforce: list) -> None:
        coord, wall = _edge(*b.corners(), angle, W, D)
        m.add(coord == wall).only_enforce_if(enforce)

    def box(w: int, d: int, rotations: tuple[int, ...], wall: bool) -> _Box:
        rot = [m.new_bool_var("") for _ in rotations]
        m.add_exactly_one(rot)
        turned = m.new_bool_var("")
        m.add(turned == sum(lit for lit, r in zip(rot, rotations) if r % 180))
        v = rect_vars()
        b = _Box(*v.corners(), rotations, rot,
                 m.new_interval_var(v.x1, w + (d - w) * turned, v.x2, ""),
                 m.new_interval_var(v.y1, d + (w - d) * turned, v.y2, ""))
        if wall:
            for lit, r in zip(rot, rotations):
                flush(b, _angle("back", r), [lit])
        return b

    def glued(b: _Box, side: str, depth_u: int, active) -> _Vars:
        z = rect_vars()
        for lit, r in zip(b.rot, b.rotations):
            when = [lit] if active is None else [lit, active]
            for var, value in zip(z.corners(), _glue(*b.corners(), _angle(side, r), depth_u)):
                m.add(var == value).only_enforce_if(when)
        return z

    def use_zone(item: ItemSpec, b: _Box, side: str, mm: int, active) -> _Zone:
        length = item.w if side in ("front", "back") else item.d
        clear = m.new_bool_var("") if min(_up(mm), _up(length)) >= c else None
        if clear is not None and active is not None:
            m.add_implication(clear, active)
        return side, glued(b, side, _up(mm), active), active, clear

    def apart(b: _Vars, z: _Vars, active=None, unless: Sequence = ()) -> list[cp_model.IntVar]:
        lits = [m.new_bool_var("") for _ in range(4)]
        for lit, (lo, hi) in zip(lits, ((b.x2, z.x1), (z.x2, b.x1), (b.y2, z.y1), (z.y2, b.y1))):
            m.add(lo <= hi).only_enforce_if(lit)
        clause = m.add_bool_or(lits + list(unless))
        if active is not None:
            clause.only_enforce_if(active)
        return lits

    bodies: list[_Box] = []
    zones: list[list[_Zone]] = []
    for item in spec.items:
        b = box(_up(item.w), _up(item.d), ROTATIONS, item.wall)
        own: list[_Zone] = []
        drops: dict[str, cp_model.IntVar] = {}
        if item.short_side_on_wall:  # um lado menor pode encostar na parede, e aí perde a zona (regra 4)
            drops = {side: m.new_bool_var("") for side in LATERAL}
            m.add_at_most_one(drops.values())
            for side, drop in drops.items():
                for lit, r in zip(b.rot, b.rotations):
                    flush(b, _angle(side, r), [drop, lit])
        for side, mm in _sized(item.zones):
            own.append(use_zone(item, b, side, mm, ~drops[side] if side in drops else None))
        if item.side_zone:  # um dos lados longos, à escolha (regra 4)
            right = m.new_bool_var("")
            for side, active in (("left", ~right), ("right", right)):
                own.append(use_zone(item, b, side, item.side_zone, active))
        bodies.append(b)
        zones.append(own)

    door = box(_up(spec.door_width), _up(spec.door_depth), ROTATIONS, wall=True)
    if door_walls is not None:
        chosen = []
        for wall, start, end in door_walls:
            lit = m.new_bool_var("")
            facing = ROTATIONS.index((WALL_ANGLE[wall] - SIDE_ANGLE["back"]) % 360)  # o giro com as costas nessa parede
            m.add_implication(lit, door.rot[facing])
            lo, hi = (door.x1, door.x2) if wall in ("bottom", "top") else (door.y1, door.y2)
            m.add(lo >= _up(start)).only_enforce_if(lit)
            m.add(hi <= _down(end)).only_enforce_if(lit)
            chosen.append(lit)
        m.add_bool_or(chosen)
    free = [box(_up(f.w), _up(f.d), (0, 90), wall=False) for f in spec.free_zones]

    m.add_no_overlap_2d([b.ix for b in bodies], [b.iy for b in bodies])
    # Simetria do cômodo: com a porta livre, girar o arranjo 180° mantém as regras e o alcance, então basta procurar
    # com o centro da zona da porta na metade esquerda. Espelhar em y troca a esquerda e a direita de cada móvel; só
    # mantém as regras se as zonas laterais de todo item forem iguais dos dois lados, e aí o centro também fica embaixo.
    if door_walls is None:
        m.add(door.x1 + door.x2 <= W)
        if all(dict(i.zones).get("left") == dict(i.zones).get("right") for i in spec.items):
            m.add(door.y1 + door.y2 <= D)
    # Itens iguais (as duas camas do duplo) são intercambiáveis: em ordem pelo centro.
    last: dict[ItemSpec, _Box] = {}
    for item, b in zip(spec.items, bodies):
        if item in last:
            a = last[item]
            m.add((a.x1 + a.x2) * (2 * D + 1) + a.y1 + a.y2 <= (b.x1 + b.x2) * (2 * D + 1) + b.y1 + b.y2)
        last[item] = b
    same_wall: dict[tuple[int, int], cp_model.IntVar] = {}
    for k, (item, b) in enumerate(zip(spec.items, bodies)):
        for j, own in enumerate(zones):
            if j == k:
                continue
            bed = spec.items[j]
            for side, z, active, clear in own:
                unless = []
                if item.nightstand and item.wall and bed.sleeps > 0 and bed.wall and side in LATERAL:  # regra 7
                    if (k, j) not in same_wall:
                        same_wall[k, j] = m.new_bool_var("")
                        for mine, theirs in zip(b.rot, bodies[j].rot):
                            m.add(mine == theirs).only_enforce_if(same_wall[k, j])
                    unless = [same_wall[k, j]]
                lits = apart(b, z, active, unless)
                if unless and clear is not None:  # a zona que serve de nó do alcance não abriga o criado-mudo
                    m.add_bool_or(lits).only_enforce_if(clear)
        apart(b, door)
        for f in free:
            apart(b, f)

    # Alcance (regra 6) como condição suficiente. Um nó grosso (os dois lados ≥ c, livre de corpos, dentro do cômodo)
    # com uma janela c × c alcançada tem todas alcançadas. A janela desliza de um nó grosso para outro que divida com
    # ele ao menos c num eixo e ao menos encoste no outro, sem sair da união dos dois; e alcança toda zona que um nó
    # grosso alcançado sobreponha com área. Nós: a zona da porta (a raiz), PASSAGES retângulos opcionais, livres de
    # corpos como as zonas, e as zonas grossas livres. Todo nó em uso, fora a raiz, entra por um nó de posto menor. Da
    # raiz basta sobrepor um nó com área: toda janela que toca a porta é ponto de partida, e um nó grosso que sobrepõe
    # a porta tem uma janela assim. Uma raiz fina (lado < c) não tem janela dentro, e por isso só tem essa aresta.
    thin_root = min(_up(spec.door_width), _up(spec.door_depth)) < c
    hubs: list[tuple[_Vars, cp_model.IntVar | None]] = [(door, None)]  # (retângulo, literal "em uso"); raiz sem literal
    for _ in range(PASSAGES):
        p, used = rect_vars(), m.new_bool_var("")
        m.add(p.x2 - p.x1 >= c).only_enforce_if(used)
        m.add(p.y2 - p.y1 >= c).only_enforce_if(used)
        for b in bodies:
            apart(b, p, used)
        hubs.append((p, used))
    hubs += [(z, clear) for own in zones for _, z, _, clear in own if clear is not None]
    rank = [m.new_int_var(0, len(hubs), "") for _ in hubs]

    def edge(u: int, target: _Vars, dx: int, dy: int) -> cp_model.IntVar:
        """Literal da aresta do nó u até `target`: u em uso e os intervalos sobrepostos em ≥ dx em x e ≥ dy em y."""
        e = m.new_bool_var("")
        v, used = hubs[u]
        for lo, hi, gap in ((v.x2, target.x1, dx), (target.x2, v.x1, dx), (v.y2, target.y1, dy), (target.y2, v.y1, dy)):
            m.add(lo >= hi + gap).only_enforce_if(e)
        if used is not None:
            m.add_implication(e, used)
        return e

    for t, (target, used) in enumerate(hubs):
        if used is None:
            continue
        ins = []
        for u, (_, source) in enumerate(hubs):
            if u == t:
                continue
            slide = () if source is None and thin_root else ((c, 0), (0, c))
            for dx, dy in slide + (((1, 1),) if source is None else ()):
                ins.append(edge(u, target, dx, dy))
                m.add(rank[u] < rank[t]).only_enforce_if(ins[-1])
        m.add_bool_or(ins).only_enforce_if(used)
    for own in zones:
        for _, z, active, clear in own:
            ins = [edge(u, z, 1, 1) for u, (v, source) in enumerate(hubs)
                   if v is not z and not (source is None and thin_root)]
            clause = m.add_bool_or(ins + ([] if clear is None else [clear]))
            if active is not None:
                clause.only_enforce_if(active)

    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.random_seed = 0
    solver.parameters.max_deterministic_time = SOLVE_BUDGET_S
    status = solver.solve(m)
    if status == cp_model.MODEL_INVALID:  # erro de programação
        raise RuntimeError(f"modelo CP-SAT inválido: {m.validate()}")
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):  # UNKNOWN (tempo esgotado) também dá None
        return None

    def rect(v: _Vars) -> Rect:
        x1, x2, y1, y2 = (solver.value(var) * UNIT for var in v.corners())
        return Rect(x=x1, y=y1, w=x2 - x1, h=y2 - y1)

    def rotation(b: _Box) -> int:
        return next(r for lit, r in zip(b.rot, b.rotations) if solver.boolean_value(lit))

    def on(active) -> bool:
        return active is None or solver.boolean_value(active)

    placed = [
        Placed(item.id, rect(b), rotation(b), tuple(rect(z) for _, z, active, _ in own if on(active)))
        for item, b, own in zip(spec.items, bodies, zones)
    ]
    placed.append(Placed(DOOR_ZONE, rect(door), rotation(door), ()))
    placed += [Placed(FREE_ZONE, rect(f), rotation(f), ()) for f in free]
    return tuple(placed)


def arrangement_errors(
    spec: RoomSpec, width: int, depth: int, placed: Sequence[Placed], door_walls: Sequence[Segment] | None = None
) -> list[str]:
    """Confere um arranjo contra as regras, sem o CP-SAT. Lista vazia = válido. Usa a grade de `fits`."""
    errors: list[str] = []
    shorter = min(width, depth)
    if spec.min_width is not None and shorter < spec.min_width:
        errors.append(f"o lado menor do cômodo ({shorter} mm) é menor que a largura mínima ({spec.min_width} mm)")
    expected = [i.id for i in spec.items] + [DOOR_ZONE] + [FREE_ZONE] * len(spec.free_zones)
    if [p.item for p in placed] != expected:
        return errors + [f"o arranjo traz {[p.item for p in placed]}, e não {expected}"]
    W, D = _down(width) * UNIT, _down(depth) * UNIT
    room = Rect(x=0, y=0, w=W, h=D)
    n = len(spec.items)

    def flush(r: Rect, angle: int) -> bool:
        coord, wall = _edge(r.x, r.x2, r.y, r.y2, angle, W, D)
        return coord == wall

    def strip(r: Rect, angle: int, mm: int) -> Rect:
        x1, x2, y1, y2 = _glue(r.x, r.x2, r.y, r.y2, angle, _up(mm) * UNIT)
        return Rect(x=x1, y=y1, w=x2 - x1, h=y2 - y1)

    def shape_ok(p: Placed, w: int, d: int, rotations: tuple[int, ...], label: str) -> bool:
        if p.rotation not in rotations:
            errors.append(f"{label}: giro {p.rotation} inválido")
            return False
        w, d = _up(w) * UNIT, _up(d) * UNIT
        size = (w, d) if p.rotation % 180 == 0 else (d, w)
        if (p.body.w, p.body.h) != size:
            errors.append(f"{label}: corpo de {p.body.w} × {p.body.h} mm, e não {size[0]} × {size[1]} mm")
            return False
        if not room.contains(p.body):
            errors.append(f"{label}: fora do cômodo")
        return True

    labeled: list[list[tuple[str, Rect]]] = []  # zonas de uso de cada item, com o lado
    for item, p in zip(spec.items, placed):
        own: list[tuple[str, Rect]] = []
        labeled.append(own)
        if not shape_ok(p, item.w, item.d, ROTATIONS, item.name):
            continue
        if item.wall and not flush(p.body, _angle("back", p.rotation)):
            errors.append(f"{item.name}: as costas não encostam numa parede")
        left = list(p.zones)

        def take(side: str, mm: int) -> bool:
            z = strip(p.body, _angle(side, p.rotation), mm)
            if z in left:
                left.remove(z)
                own.append((side, z))
                return True
            return False

        dropped = 0
        for side, mm in _sized(item.zones):
            if take(side, mm):
                continue
            if item.short_side_on_wall and side in LATERAL and flush(p.body, _angle(side, p.rotation)):
                dropped += 1
            else:
                errors.append(f"{item.name}: falta a zona de uso do lado {side}")
        if dropped > 1:
            errors.append(f"{item.name}: só um lado menor pode encostar na parede sem zona")
        if item.side_zone and sum(take(side, item.side_zone) for side in LATERAL) != 1:
            errors.append(f"{item.name}: precisa de zona de uso em um, e só um, dos lados longos")
        if left:
            errors.append(f"{item.name}: zona de uso que nenhuma regra pede")
        if any(not room.contains(z) for _, z in own):
            errors.append(f"{item.name}: zona de uso fora do cômodo")

    for a in range(n):
        for b in range(a + 1, n):
            if placed[a].body.overlaps_interior(placed[b].body):
                errors.append(f"{spec.items[a].name} e {spec.items[b].name} se sobrepõem")

    def same_wall(k: int, j: int) -> bool:  # costas de k e cabeceira de j na mesma parede
        back = _angle("back", placed[k].rotation)
        same = back == _angle("back", placed[j].rotation)
        return same and flush(placed[k].body, back) and flush(placed[j].body, back)

    for k, item in enumerate(spec.items):
        body = placed[k].body
        for j, own in enumerate(labeled):
            if j == k:
                continue
            bed = spec.items[j]
            for side, z in own:
                nightstand = item.nightstand and bed.sleeps > 0 and side in LATERAL and same_wall(k, j)  # regra 7
                if body.overlaps_interior(z) and not nightstand:
                    errors.append(f"{item.name} invade a zona de uso de {bed.name}")

    door = placed[n]
    if shape_ok(door, spec.door_width, spec.door_depth, ROTATIONS, "zona da porta"):
        back = _angle("back", door.rotation)
        if not flush(door.body, back):
            errors.append("zona da porta: não encosta numa parede")
        elif door_walls is not None:
            wall = next(w for w, a in WALL_ANGLE.items() if a == back)
            lo, hi = (door.body.x, door.body.x2) if wall in ("bottom", "top") else (door.body.y, door.body.y2)
            if not any(w == wall and start <= lo and hi <= end for w, start, end in door_walls):
                errors.append(f"zona da porta: fora dos trechos de parede permitidos ({wall}, {lo}–{hi} mm)")

    for f, p in zip(spec.free_zones, placed[n + 1:]):
        shape_ok(p, f.w, f.d, (0, 90), "área livre")
    for z in placed[n:]:
        label = "zona da porta" if z.item == DOOR_ZONE else "área livre"
        for item, p in zip(spec.items, placed):
            if p.body.overlaps_interior(z.body):
                errors.append(f"{item.name} invade a {label}")
    return errors


@dataclass(frozen=True)
class Staircase:
    """Escada de um conjunto (design 7.3): de cada largura útil (mm) na grade `grid·k − wall_ext` à menor profundidade
    útil (mm) em que ele cabe. A tabela vai da largura mais estreita que cabe dentro da proporção máxima até a primeira
    largura com a menor profundidade de todas; `depth` resolve as larguras fora dela."""

    min_depth: dict[int, int]

    def depth(self, width: int) -> int | None:
        """A menor profundidade útil para `width` (mm): a da maior largura da tabela que não passa dela, porque o que
        cabe numa largura cabe numa maior. Além da tabela, a menor profundidade de todas; abaixo dela, None."""
        fitting = [w for w in self.min_depth if w <= width]
        return self.min_depth[max(fitting)] if fitting else None

    @property
    def min_side(self) -> int | None:
        """O menor lado de um retângulo em que o conjunto cabe dentro da proporção (a escada é simétrica)."""
        return min(self.min_depth, default=None)

    @property
    def min_rect(self) -> tuple[int, int] | None:
        """(w, d) de menor área, com w ≤ d, dentro da proporção máxima; no empate, o menor w."""
        rects = [(w, d) for w, d in self.min_depth.items() if w <= d]
        return min(rects, key=lambda r: (r[0] * r[1], r[0]), default=None)

    @property
    def minimum(self) -> tuple[int, int] | None:
        """(lado mínimo em mm, área do `min_rect` em mm²): o que o gerador exige do cômodo (design 7.5)."""
        if self.min_side is None or self.min_rect is None:
            return None
        w, d = self.min_rect
        return self.min_side, w * d


@lru_cache(maxsize=None)
def staircase(spec: RoomSpec, grid: int, wall_ext: int, max_aspect: float) -> Staircase:
    """A escada do conjunto: do cache em disco ou, se falta, calculada e gravada nele. `max_aspect` é a proporção máxima
    do gerador (`cpsat.MAX_ASPECT`); a validação não importa o gerador."""
    key = json.dumps([asdict(spec), grid, wall_ext, max_aspect, MIN_PASSAGE_MM, ortools.__version__, _SOURCE_HASH])
    path = CACHE_DIR / f"staircase-{hashlib.sha256(key.encode()).hexdigest()[:24]}.json"
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("cache fora do formato")
        return Staircase({int(w): int(d) for w, d in raw.items()})
    except (OSError, ValueError, TypeError):  # falta, ilegível ou fora do formato: recalcula e regrava
        pass
    stair = _walk(spec, grid, wall_ext, max_aspect)
    # Nome próprio por processo, na mesma pasta: duas execuções simultâneas não disputam o temporário, e o `replace`
    # não deixa arquivo pela metade.
    partial = path.with_name(f"{path.stem}.{os.getpid()}.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        partial.write_text(json.dumps(stair.min_depth), encoding="utf-8")
        partial.replace(path)
    except OSError:  # sem permissão, disco cheio ou arquivo em uso: a escada vale sem cache
        with suppress(OSError):
            partial.unlink(missing_ok=True)
    return stair


def _walk(spec: RoomSpec, grid: int, wall_ext: int, max_aspect: float) -> Staircase:
    """Varredura em escada na metade largura ≤ profundidade, em índices k ≤ j da grade, sempre subindo até o primeiro
    "cabe":
    1. o menor quadrado k × k que cabe;
    2. para cada k menor, j sobe a partir do mínimo de k + 1. Depois de um "não cabe", uma sonda no teto de k; se ela
       também não cabe, nenhuma largura menor cabe, e a varredura para.
    O teto de k é a proporção máxima, com o arredondamento do gerador (`10·j ≤ round(10·max_aspect)·k`), e
    STAIR_MAX_SIDE_MM: mais fundo, o gerador não usa. A largura mais estreita é o lado mínimo universal do gerador (uma
    porta entre as paredes). O resto sai por simetria (o arranjo gira com o cômodo). Um None falso do oráculo
    conservador propaga-se às larguras menores (a varredura nunca desce) e, num quadrado, desloca o próprio quadrado:
    sempre para o lado conservador, o mínimo só sobe."""

    def side(k: int) -> int:
        return grid * k - wall_ext

    def index(mm: int) -> int:  # o menor k com side(k) >= mm
        return -(-(mm + wall_ext) // grid)

    def ok(k: int, j: int) -> bool:
        return fits(spec, side(k), side(j)) is not None

    top, ratio = STAIR_MAX_SIDE_MM // grid, round(max_aspect * 10)

    def cap(k: int) -> int:
        return min(top, ratio * k // 10)

    narrowest = index(MIN_PASSAGE_MM)
    # O quadrado comporta o maior lado de todo corpo, da zona da porta e de toda área livre, e a largura mínima.
    boxes = [(i.w, i.d) for i in spec.items] + [(f.w, f.d) for f in spec.free_zones]
    largest = max([spec.min_width or 0, spec.door_width, spec.door_depth] + [max(b) for b in boxes])
    square = max(narrowest, index(largest))
    while square <= top and not ok(square, square):
        square += 1
    if square > top:
        return Staircase({})
    half = {square: square}  # largura k -> menor profundidade j >= k
    j = square
    for k in range(square - 1, narrowest - 1, -1):
        if j > cap(k):
            break
        if not ok(k, j):
            if j == cap(k) or not ok(k, cap(k)):  # a sonda: nem no teto cabe
                break
            j += 1
            while j < cap(k) and not ok(k, j):  # no teto, cabe
                j += 1
        half[k] = j
    # Largura k: por simetria, a menor largura i da metade que cabe com a profundidade k; abaixo do quadrado não há
    # nenhuma, e vale a da própria metade. Na largura half[narrow], a profundidade chega à menor de todas, narrow.
    narrow = min(half)
    depth = {}
    for k in range(narrow, half[narrow] + 1):
        mirrored = [i for i, h in half.items() if h <= k]
        depth[side(k)] = side(min(mirrored) if mirrored else half[k])
    return Staircase(depth)


def furniture_minimums(
    specs: Mapping[str, RoomSpec], wall_ext: int, max_aspect: float, grid: int = 100
) -> dict[str, tuple[int, int]]:
    """O `Staircase.minimum` (lado mínimo em mm, área mínima em mm²) de cada cômodo com escada não vazia, para a
    checagem, o relatório e as mensagens."""
    found = {room: staircase(spec, grid, wall_ext, max_aspect).minimum for room, spec in specs.items()}
    return {room: minimum for room, minimum in found.items() if minimum is not None}


ROOM_SIDE = {lot: side for side, lot in SIDE_ON_LOT.items()}  # lado do lote -> parede local (front -> bottom)


def door_walls(plan: Plan, room_id: str, catalog: Catalog, defaults: SiteDefaults) -> list[Segment]:
    """Onde pode ficar a porta do cômodo (design 7.4), em mm locais do retângulo útil (o eixo y do plano e o local
    apontam para o fundo: basta transladar). Contam as paredes internas de pelo menos MIN_PASSAGE_MM com um vizinho de
    onde se entra nele, pela regra do `check_access`, e, num atravessável, as paredes externas dos lados por onde se
    entra da rua (`entrances`): a frente inteira e, nas laterais, só os trechos de `side_entrance_stretches` (DEC-0169).
    Dois retângulos dividem no máximo um trecho de parede, então o comprimento da parede é o da passagem entre eles."""
    room = next(r for r in plan.rooms if r.id == room_id)
    types = {r.id: catalog.get(r.type) for r in plan.rooms}
    found: list[Segment] = []  # em mm absolutos
    for w in derive_walls(plan):
        if w.kind != "int" or room_id not in w.room_ids or abs(w.x2 - w.x1) + abs(w.y2 - w.y1) < MIN_PASSAGE_MM:
            continue
        other = next(i for i in w.room_ids if i != room_id)
        if enters(types[other], types[room_id]):
            if w.x1 == w.x2:
                found.append(("left" if w.x1 == room.rect.x else "right", w.y1, w.y2))
            else:
                found.append(("bottom" if w.y1 == room.rect.y else "top", w.x1, w.x2))
    if types[room_id].passage == "traversable":  # a frente inteira; nas laterais, só os trechos que dão entrada
        stretches = {"front": exterior_stretches(room, plan)["front"], **side_entrance_stretches(room, plan)}
        found += [(ROOM_SIDE[lot], lo, hi) for lot in entrances(room, plan, defaults) for lo, hi in stretches[lot]]
    x1, y1, x2, y2 = useful_bounds(room, plan)
    segments = []
    for wall, lo, hi in found:
        a, b = (x1, x2) if wall in ("bottom", "top") else (y1, y2)
        if max(lo, a) < min(hi, b):
            segments.append((wall, max(lo, a) - a, min(hi, b) - a))
    return segments


def _hundredths(value: int, unit: int) -> str:
    """`value` em centésimos de `unit`, com duas casas e vírgula; meio centésimo arredonda para cima (o `:.2f`
    arredonda para o par)."""
    n = (value + unit // 2) // unit
    return f"{n // 100},{n % 100:02d}"


def meters(mm: int) -> str:
    """Metros com duas casas e vírgula; meio centímetro arredonda para cima."""
    return _hundredths(mm, 10)


def square_meters(mm2: int) -> str:
    """Metros quadrados com duas casas e vírgula; meio centésimo de m² arredonda para cima."""
    return _hundredths(mm2, 10_000)


def minimum_text(minimum: tuple[int, int]) -> str:
    """O mínimo de `furniture_minimums`, na mensagem e no relatório: "lado mín. 2,40 m · área mín. 6,96 m²"."""
    side, area = minimum
    return f"lado mín. {meters(side)} m · área mín. {square_meters(area)} m²"


def check_furniture(
    plan: Plan,
    specs: Mapping[str, RoomSpec],
    catalog: Catalog,
    defaults: SiteDefaults,
    minimums: Mapping[str, tuple[int, int]],
) -> tuple[Plan, list[Issue]]:
    """Checagem exata (design 7.4): cada cômodo de `specs`, na ordem da planta, arranjado no retângulo útil real com a
    porta em `door_walls`. Devolve o plano com `furniture` (mm absolutos) e um `furniture_no_fit` por cômodo que não
    cabe, com o mínimo de `minimums` (lado e área mínimos, de `furniture_minimums`; sem ele, a mensagem não traz o
    mínimo). Sem parede de porta, a mensagem dá esse motivo no lugar das medidas. Um retângulo útil vazio ou invertido
    não cabe."""
    furniture: list[PlacedItem] = []
    issues: list[Issue] = []
    for room in plan.rooms:
        if (spec := specs.get(room.id)) is None:
            continue
        x1, y1, x2, y2 = useful_bounds(room, plan)
        w, d = max(x2 - x1, 0), max(y2 - y1, 0)
        walls = door_walls(plan, room.id, catalog, defaults)
        placed = fits(spec, w, d, walls) if w and d and walls else None
        if placed is None:
            minimum = minimums.get(room.id)
            if w and d and not walls:  # as medidas não são o motivo: o cômodo pode ser maior que o mínimo
                text = f"{room.id}: o mobiliário não cabe porque o cômodo não tem parede de porta válida"
            else:
                text = f"{room.id}: o mobiliário não cabe em {meters(w)} × {meters(d)} m úteis"
                if minimum:
                    text += f" ({minimum_text(minimum)})"
            issues.append(Issue(code="furniture_no_fit", message=text, room_ids=(room.id,),
                                recommended=minimum[1] / 1e6 if minimum else None, actual=w * d / 1e6))
            continue

        def absolute(r: Rect) -> Rect:
            return r.model_copy(update={"x": r.x + x1, "y": r.y + y1})

        furniture += [  # os itens vêm primeiro; a zona da porta e as áreas livres ficam de fora
            PlacedItem(room_id=room.id, item=p.item, rect=absolute(p.body), rotation=cast(Rotation, p.rotation),
                       zones=tuple(absolute(z) for z in p.zones))
            for p in placed[:len(spec.items)]
        ]
    return plan.model_copy(update={"furniture": tuple(furniture)}), issues
