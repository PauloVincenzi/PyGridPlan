"""Gerador CP-SAT da etapa 1: posição e tamanho dos cômodos (design 8 e 21).

Formulação por malha de linhas de parede (docs/plans/m1-1-calibration.md): cada cômodo ocupa um bloco de
células de uma malha cujas linhas têm posição variável, em múltiplos de GRID mm. Cômodos e recortes de
borda cobrem a malha exatamente, então a casa sai em bloco cheio e com paredes alinhadas por construção.
Resolve em duas fases: topologia (objetivo combinatório) e medidas (topologia fixa, objetivo exato).
"""

import math
from collections import Counter
from collections.abc import Mapping, Sequence
from itertools import product
from types import MappingProxyType
from typing import NamedTuple
from ortools.sat.python import cp_model
from pydantic import BaseModel, ConfigDict

from pygridplan.model.catalog import CIRCULATION_TYPE, Catalog, RoomType
from pygridplan.model.furniture import FurnitureData, RoomSpec, load_furniture, room_specs
from pygridplan.model.plan import Plan, Rect, Room, Site
from pygridplan.model.request import Request
from pygridplan.model.site_defaults import SiteDefaults, load_site_defaults
from pygridplan.scoring.diversity import Pattern, equivalents, interchangeable, mirror_plan, mirrored, relative_pattern
from pygridplan.scoring.score import WEIGHTS, Score, room_target_m2, score_plan
from pygridplan.validation.access import MIN_PASSAGE_MM, check_access, check_entry, entrance_hub, min_side_passage_mm
from pygridplan.validation.checks import Issue, check_recommendations, check_ventilation, validate_geometry
from pygridplan.validation.furniture import (
    STAIR_MAX_SIDE_MM, Staircase, check_furniture, furniture_minimums, staircase,
)
from pygridplan.validation.site import check_site

GRID = 100
# constantes de calibração (DEC-0089 a DEC-0091; medições em docs/plans/m1-1-calibration.md)
MAX_LINES = 6  # faixas da malha em cada eixo
MAX_TARGET_FACTOR = 1.5  # área aproximada (conservadora) <= 1,5 x alvo (ou x o menor cômodo possível, se o alvo for menor que ele)
# formas em ordem (design 22.3): retângulo cheio; retângulo com cômodos maiores; só então recortes de borda
# (casa em L, T ou degrau; vazio fechado é impossível). Cada uma só roda se a anterior for provada inviável.
SHAPE_ATTEMPTS = ((0, MAX_TARGET_FACTOR), (0, 2.0), (2, MAX_TARGET_FACTOR))  # (recortes, teto de área)
MIN_TARGET_FACTOR = 0.7  # e nunca abaixo de 0,7 x alvo: quem pediu 10 m² não recebe 4 m²
MAX_ASPECT = 2.5  # lado maior <= 2,5 x lado menor (menos circulação e áreas externas)
CORRIDOR_MAX_WIDTH_MM = 1500  # circulação é faixa: lado menor (no eixo) até 1,50 m
AREA_WINDOW = (0.8, 1.25)  # fase 1: prêmio por ficar perto do alvo (o piso e o teto duros vêm à parte)
VOID_FIXED, VOID_CELL = 0.6, 0.05  # fase 1: custo de existir um recorte e por célula dele (x peso da compacidade)
VOID_SCALE = 1.0  # fase 2: o vazio custa o peso inteiro da compacidade por área
LINE_PRICE = 0.02  # fase 1: por faixa de malha usada (menos linhas = paredes mais alinhadas)
UNTARGETED_PRICE = 2.0  # área de circulação e de cômodo sem alvo (x peso da área)
# fase 1: prêmio (meio peso cada) por a sobra do corredor ficar abaixo destas frações do necessário. Passa de 1, onde a
# nota já chegou a 0: mais sobra continua sendo pior
IDLE_STEPS = (0.1, 0.5, 1.0, 1.5)
ROW_WALK = 0.25  # fase 1: a entrada lateral perde isto do valor a cada faixa da malha entre a fachada e a porta
MIN_DIFF_FRACTION = 0.15  # alternativas diferem em >= 15 % dos pares de cômodos
# orçamento de busca em lotes sincronizados do CP-SAT, não em tempo (DEC-0123): a parada cai sempre no mesmo lote.
# O 1º lote de cada fase só carrega o modelo
DEFAULT_BATCHES = 9  # fase 1; pedidos pequenos param antes, ao provar o ótimo. Com 6, a casa grande parava longe dele
POLISH_BATCHES = 2  # fase 2


class _Cell:
    """Bloco de células [c1, c2) x [r1, r2) da malha; os cômodos têm também as coordenadas reais."""

    def __init__(self, m: cp_model.CpModel, name: str, X: list[cp_model.IntVar], Y: list[cp_model.IntVar],
                 xr: tuple[int, int], yr: tuple[int, int], present: cp_model.IntVar | None = None):
        P, Q = len(X) - 1, len(Y) - 1
        lo = 1 if present is None else 0
        self.c1, self.c2 = m.new_int_var(0, P, f"c1_{name}"), m.new_int_var(0, P, f"c2_{name}")
        self.r1, self.r2 = m.new_int_var(0, Q, f"r1_{name}"), m.new_int_var(0, Q, f"r2_{name}")
        cw, rh = m.new_int_var(lo, P, f"cw_{name}"), m.new_int_var(lo, Q, f"rh_{name}")
        m.add(self.c2 == self.c1 + cw)
        m.add(self.r2 == self.r1 + rh)
        self.cells = m.new_int_var(0, P * Q, f"n_{name}")
        m.add_multiplication_equality(self.cells, [cw, rh])
        if present is None:
            self.ic = m.new_interval_var(self.c1, cw, self.c2, f"ic_{name}")
            self.ir = m.new_interval_var(self.r1, rh, self.r2, f"ir_{name}")
            self.x, self.x2 = m.new_int_var(*xr, f"x_{name}"), m.new_int_var(*xr, f"x2_{name}")
            self.y, self.y2 = m.new_int_var(*yr, f"y_{name}"), m.new_int_var(*yr, f"y2_{name}")
            m.add_element(self.c1, X, self.x)
            m.add_element(self.c2, X, self.x2)
            m.add_element(self.r1, Y, self.y)
            m.add_element(self.r2, Y, self.y2)
        else:  # recorte opcional: ausente fica na origem, com tamanho zero
            self.ic = m.new_optional_interval_var(self.c1, cw, self.c2, present, f"ic_{name}")
            self.ir = m.new_optional_interval_var(self.r1, rh, self.r2, present, f"ir_{name}")
            m.add(cw >= 1).only_enforce_if(present)
            m.add(rh >= 1).only_enforce_if(present)
            for var in (self.c1, self.c2, self.r1, self.r2):
                m.add(var == 0).only_enforce_if(~present)


def _social_bath_pairs(types: Sequence[RoomType]) -> list[tuple[int, int]]:
    """Pares (banheiro, cômodo) que tornam um banheiro social (design 21.2, item 3): basta um deles existir.

    Banheiro da zona íntima abre para a circulação (ou, sem circulação, para um atravessável); o lavabo,
    da zona social, para qualquer atravessável. Abrir só para um quarto não conta.
    """
    trav = [j for j, t in enumerate(types) if t.passage == "traversable"]
    circ = [j for j in trav if types[j].id == CIRCULATION_TYPE]
    return [(i, j) for i, t in enumerate(types) if t.passage == "private" and t.wet
            for j in (circ if circ and t.zone == "intima" else trav)]


def solve_layout(request: Request, catalog: Catalog, *, seed: int = 0, batches: int = DEFAULT_BATCHES,
                 forbidden: Sequence[Pattern] = (), min_diff: int = 1, defaults: SiteDefaults | None = None,
                 furniture: FurnitureData | None = None) -> Plan | None:
    """A planta de uma resolução, ou None se não houver. Levanta `GenerationError` quando um conjunto de mobiliário não
    cabe em nenhum cômodo do lote (design 7.3, regra 4)."""
    return _solve(request, catalog, defaults or load_site_defaults(), seed=seed, batches=batches,
                  attempts=_attempts(request, catalog), forbidden=forbidden, min_diff=min_diff,
                  furnishing=_furnishing(request, furniture)).plan


class Furnishing(NamedTuple):
    """O mobiliário do pedido para o modelo (design 7.3): o conjunto de cada cômodo que tem um, as escadas que viram
    piso (as dos conjuntos que cabem no lote; em `enforce`, todos) e, nos cômodos com `[]`, o lado mínimo que o
    conjunto padrão deles exigiria (o teto da largura do catálogo, DEC-0191)."""
    specs: Mapping[str, RoomSpec] = MappingProxyType({})
    stairs: Mapping[str, Staircase] = MappingProxyType({})
    side_caps: Mapping[str, int] = MappingProxyType({})


def room_floor(kind: RoomType, furnished: bool, stair: Staircase | None,
               side_cap: int | None = None) -> tuple[int, int]:
    """(lado útil mínimo em mm, área útil mínima em mm²) que o modelo exige do cômodo, antes do lado mínimo universal
    (design 7.5, DEC-0139): com conjunto, o `Staircase.minimum` (o lado mínimo e a área do `min_rect` da escada), ou
    nada sem ela (em `warn`, o conjunto que não cabe no maior lote, opção B′). Sem conjunto (DEC-0191), só a largura do
    catálogo, limitada a `side_cap`, para nunca ser mais rígida que o mobiliário em `enforce`; a área do catálogo só
    avisa (`check_recommendations`)."""
    if not furnished:
        side = kind.min_width_mm or 0
        return (side if side_cap is None else min(side, side_cap)), 0
    return (stair.minimum if stair else None) or (0, 0)


def _comma(value: float, digits: int = 2) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def _furnishing(request: Request, furniture: FurnitureData | None) -> Furnishing:
    """Os conjuntos do pedido e as escadas, calculadas uma vez antes de resolver (design 7.3). Só ganha escada, e com
    ela o piso, o conjunto que cabe em algum cômodo do maior lote que o gerador tenta (com os lados pedidos ou, sem
    eles, encostado em todos). O que não cabe para tudo com `GenerationError`, com o cômodo e os itens, em `enforce`;
    em `warn` (opção B′), fica sem escada e sem piso de mobiliário, e a checagem exata o avisa."""
    specs = room_specs(request, furniture or load_furniture())
    site = request.site
    ext = Plan(site=site).wall_ext_mm
    widest = site.model_copy(update={"attached_sides": site.attached_sides or frozenset(ATTACH_SEQUENCE[-1])})
    (x1, x2), (y1, y2) = _bounds(widest)
    W, H = x2 - x1, y2 - y1
    stairs = {}
    for rid, spec in specs.items():
        stair = staircase(spec, GRID, ext, MAX_ASPECT)
        cells = [((w + ext) // GRID, (d + ext) // GRID) for w, d in stair.min_depth.items()]
        if any((a <= W and b <= H) or (a <= H and b <= W) for a, b in cells):
            stairs[rid] = stair
        elif request.furniture_rule == "enforce":
            counts = Counter(i.name for i in spec.items)
            names = ", ".join(name if n == 1 else f"{n} × {name}" for name, n in counts.items())
            where = ("deste lote" if cells else
                     f"com lado até {_comma(STAIR_MAX_SIDE_MM / 1000)} m e proporção até {_comma(MAX_ASPECT, 1)} : 1")
            raise GenerationError(f"O mobiliário de {rid} ({names}) não cabe em nenhum cômodo {where}: reveja o "
                                  "conjunto, a personalização ou o perfil, ou use furniture_rule \"warn\".")
    return Furnishing(specs, stairs, _side_caps(request, furniture or load_furniture(), ext))


def _side_caps(request: Request, data: FurnitureData, ext: int) -> dict[str, int]:
    """Cômodo com `[]` e conjunto padrão: o lado mínimo da escada desse conjunto, o que `enforce` exigiria dele."""
    bare = {r.id for r in request.rooms if r.furniture == ()}
    if not bare:
        return {}
    rooms = tuple(r.model_copy(update={"furniture": None}) if r.id in bare else r for r in request.rooms)
    specs = room_specs(request.model_copy(update={"rooms": rooms}), data)
    sides = {rid: staircase(specs[rid], GRID, ext, MAX_ASPECT).min_side for rid in bare & specs.keys()}
    return {rid: side for rid, side in sides.items() if side is not None}


def _bounds(site: Site) -> tuple[tuple[int, int], tuple[int, int]]:
    """Faixas da malha (em GRID mm) onde cabe a casa, em x e em y: o lote menos os recuos dos lados não encostados e
    meia parede externa."""
    e, sb, att = Plan(site=site).wall_ext_mm // 2, site.setbacks, site.attached_sides
    return ((math.ceil(((0 if "left" in att else sb.left) + e) / GRID),
             (site.width_mm - (0 if "right" in att else sb.right) - e) // GRID),
            (math.ceil((sb.front + e) / GRID), (site.depth_mm - (0 if "back" in att else sb.back) - e) // GRID))


class Attempt(NamedTuple):
    all_windows: bool  # True: toda janela é restrição; False: só a obrigatória, a preferida vira critério
    voids: int  # número máximo de recortes
    cap: float  # teto de área, como múltiplo do alvo


def _attempts(request: Request, catalog: Catalog) -> tuple[Attempt, ...]:
    """Tentativas em ordem (design 22.2 e 22.3): todas as formas com todas as janelas e só depois, se provado
    impossível, as mesmas formas sem exigir as preferidas. `window_rule` escolhe um nível só."""
    levels = {"strict": (True,), "relaxed": (False,), "default": (True, False)}[request.window_rule]
    if request.window_rule == "default" and all(catalog.get(r.type).window_need != "preferred" for r in request.rooms):
        levels = (False,)  # sem janela preferida, os dois níveis são o mesmo modelo
    return tuple(Attempt(level, *shape) for level in levels for shape in SHAPE_ATTEMPTS)


def _window_is_mandatory(kind: RoomType, request: Request, all_windows: bool) -> bool:
    return kind.window_need is not None and (
        all_windows or (kind.window_need == "required" and request.window_rule != "relaxed"))


class _Found(NamedTuple):
    plan: Plan | None
    status: str  # "ok", "infeasible" (provado que não cabe) ou "timeout" (orçamento esgotado)
    attempts: tuple[Attempt, ...] = ()  # as que ainda valem para a próxima alternativa, no mesmo nível de janelas
    unproven: bool = False  # as janelas foram relaxadas sem prova de que não cabem


def _solve(request: Request, catalog: Catalog, defaults: SiteDefaults, *, seed: int, batches: int,
           attempts: Sequence[Attempt], forbidden: Sequence[Pattern] = (), min_diff: int = 1,
           furnishing: Furnishing) -> _Found:
    """Primeira tentativa que dá planta. Uma tentativa só passa à seguinte se for provada inviável; se o orçamento
    esgotar no nível com todas as janelas, a busca segue no nível relaxado, sem prova."""
    status, exhausted = "infeasible", None
    for k, attempt in enumerate(attempts):
        if attempt.all_windows == exhausted:  # o orçamento já esgotou neste nível
            continue
        plan, status, topology = _phase(request, catalog, defaults, seed, batches, forbidden, min_diff, None, attempt,
                                        furnishing)
        if plan is not None:
            polished = _phase(request, catalog, defaults, seed, POLISH_BATCHES, forbidden, min_diff, topology, attempt,
                              furnishing)[0]
            same_level = tuple(a for a in attempts[k:] if a.all_windows == attempt.all_windows)
            return _Found(polished or plan, "ok", same_level, exhausted is not None)
        if status != "infeasible":
            exhausted = attempt.all_windows
    return _Found(None, status)


def _phase(request: Request, catalog: Catalog, defaults: SiteDefaults, seed: int, batches: int,
           forbidden: Sequence[Pattern], min_diff: int, topology: list[int] | None,
           attempt: Attempt, furnishing: Furnishing) -> tuple[Plan | None, str, list[int]]:
    """Uma fase do gerador; devolve (planta, situação, índices da malha).

    Sem `topology` (fase 1): escolhe quem fica onde, com objetivo combinatório (janelas de área, relações,
    recortes). Com `topology` (fase 2): os índices ficam fixos e só as linhas se movem, com o objetivo exato.
    `furnishing` dá o piso de cada cômodo com conjunto (`room_floor` e a escada).
    """
    if batches < 1:  # no CP-SAT, 0 lote = sem limite: a busca só pararia ao provar o ótimo
        raise ValueError(f"batches precisa ser pelo menos 1 (recebeu {batches})")
    topo_phase = topology is None
    site = request.site
    ext = Plan(site=site).wall_ext_mm
    e, att = ext // 2, site.attached_sides
    xr, yr = _bounds(site)
    if xr[1] <= xr[0] or yr[1] <= yr[0]:
        return None, "infeasible", []
    W, H = xr[1] - xr[0], yr[1] - yr[0]

    m = cp_model.CpModel()
    reqs = request.rooms
    types = [catalog.get(r.type) for r in reqs]
    n = len(reqs)
    # linhas de parede distam >= uma passagem: em toda parede comum cabe uma porta, e não há frestas nem
    # paredes quase alinhadas
    gap = math.ceil(max(ext, MIN_PASSAGE_MM) / GRID)
    # lado mínimo universal: cabe uma porta entre as paredes (despensa, depósito, tipos sem mínimo)
    side_min = math.ceil((MIN_PASSAGE_MM + ext) / GRID)
    P, Q = max(1, min(MAX_LINES, n, W // gap)), max(1, min(MAX_LINES, n, H // gap))

    # malha: linhas X[0..P] e Y[0..Q]; só as p (q) primeiras faixas são usadas, as demais ficam em posição canônica
    X = [m.new_int_var(xr[0], xr[1] + P * gap, f"X{k}") for k in range(P + 1)]
    Y = [m.new_int_var(yr[0], yr[1] + Q * gap, f"Y{k}") for k in range(Q + 1)]
    p, q = m.new_int_var(1, P, "p"), m.new_int_var(1, Q, "q")
    for lines, count in ((X, p), (Y, q)):
        for k in range(1, len(lines)):
            used = m.new_bool_var("")
            m.add(count >= k).only_enforce_if(used)
            m.add(count < k).only_enforce_if(~used)
            m.add(lines[k] - lines[k - 1] >= gap).only_enforce_if(used)
            m.add(lines[k] - lines[k - 1] == gap).only_enforce_if(~used)
    bx1, by1 = X[0], Y[0]
    bx2, by2 = m.new_int_var(*xr, "bx2"), m.new_int_var(*yr, "by2")
    m.add_element(p, X, bx2)
    m.add_element(q, Y, by2)

    # implantação previsível (design 20.1, item 4): frente no recuo frontal; centralizada na largura,
    # ou encostada no lado pedido
    m.add(by1 == yr[0])
    if "left" in att and "right" not in att:
        m.add(bx1 == xr[0])
    elif "right" in att and "left" not in att:
        m.add(bx2 == xr[1])
    else:  # nenhuma ou as duas laterais encostadas: centralizada na largura
        m.add((bx1 - xr[0]) - (xr[1] - bx2) <= 1)
        m.add((xr[1] - bx2) - (bx1 - xr[0]) <= 1)

    targets = {k: t for k, r in enumerate(reqs) if (t := room_target_m2(r, catalog))}
    total_target_mm2 = sum(targets.values()) * 1e6 or 1e6
    cells = [_Cell(m, r.id, X, Y, xr, yr) for r in reqs]
    w, h, area, rect_area = [], [], [], []
    limits: dict[int, tuple[int, float]] = {}
    narrow_x: dict[int, cp_model.IntVar] = {}  # circulação estreita em x (corre em y); senão, corre em x
    for k, (c, t) in enumerate(zip(cells, types)):
        m.add(c.c2 <= p)
        m.add(c.r2 <= q)
        stair = furnishing.stairs.get(reqs[k].id)
        floor_side, floor_area = room_floor(t, reqs[k].id in furnishing.specs, stair,
                                            furnishing.side_caps.get(reqs[k].id))
        min_side = max(math.ceil((floor_side + ext) / GRID), side_min)
        max_w, max_h = max(W, min_side), max(H, min_side)
        if k in targets:
            # trava: nunca muito acima do alvo, mas sempre com folga sobre o mínimo do próprio cômodo
            side = max(floor_side, side_min * GRID - ext)
            smallest = max(floor_area, side * side)
            cap = round(attempt.cap * max(targets[k] * 1e6, smallest))
            limits[k] = (cap, smallest)
            longest = int((cap / (min_side * GRID - ext) + ext) // GRID)  # lado máximo que respeita a trava
            max_w, max_h = max(min(max_w, longest), min_side), max(min(max_h, longest), min_side)
        wk, hk = m.new_int_var(min_side, max_w, ""), m.new_int_var(min_side, max_h, "")
        m.add(wk == c.x2 - c.x)
        m.add(hk == c.y2 - c.y)
        if stair is not None:  # escada (design 7.3): hk >= a menor profundidade da largura wk; inviável: acima do domínio
            over = max_h + 1
            depths = [stair.depth(GRID * i - ext) for i in range(max_w + 1)]
            least = m.new_int_var(0, over, "")
            m.add_element(wk, [over if d is None else min(math.ceil((d + ext) / GRID), over) for d in depths], least)
            m.add(hk >= least)
        if t.id == CIRCULATION_TYPE:  # circulação é faixa estreita, não cômodo de enchimento
            narrow = narrow_x[k] = m.new_bool_var("")
            m.add(wk <= CORRIDOR_MAX_WIDTH_MM // GRID).only_enforce_if(narrow)
            m.add(hk <= CORRIDOR_MAX_WIDTH_MM // GRID).only_enforce_if(~narrow)
        elif not t.exterior:
            m.add(10 * wk <= round(MAX_ASPECT * 10) * hk)
            m.add(10 * hk <= round(MAX_ASPECT * 10) * wk)
        ra = m.new_int_var(min_side * min_side, max_w * max_h, "")
        m.add_multiplication_equality(ra, [wk, hk])
        # área útil aproximada (conservadora: meia parede externa em todos os lados), em mm²
        a = GRID * GRID * ra - GRID * ext * (wk + hk) + ext * ext
        if floor_area:
            m.add(a >= floor_area)
        if k in limits:
            m.add(a <= limits[k][0])
            m.add(a >= min(round(MIN_TARGET_FACTOR * targets[k] * 1e6), limits[k][0]))
        w.append(wk)
        h.append(hk)
        area.append(a)
        rect_area.append(ra)

    voids = []
    for v in range(attempt.voids):
        present = m.new_bool_var(f"void{v}")
        c = _Cell(m, f"void{v}", X, Y, xr, yr, present)
        m.add(c.c2 <= p)
        m.add(c.r2 <= q)
        edge = [m.new_bool_var("") for _ in range(4)]  # recorte só na borda: nunca um vazio fechado
        m.add(c.c1 == 0).only_enforce_if(edge[0])
        m.add(c.c2 == p).only_enforce_if(edge[1])
        m.add(c.r1 == 0).only_enforce_if(edge[2])
        m.add(c.r2 == q).only_enforce_if(edge[3])
        m.add_bool_or(edge).only_enforce_if(present)
        voids.append((present, c))
    for (first, _), (second, _) in zip(voids, voids[1:]):
        m.add_implication(second, first)  # simetria: o segundo recorte só existe se o primeiro existir

    every = cells + [c for _, c in voids]
    m.add_no_overlap_2d([c.ic for c in every], [c.ir for c in every])
    pq = m.new_int_var(1, P * Q, "pq")
    m.add_multiplication_equality(pq, [p, q])
    m.add(sum(c.cells for c in every) == pq)  # cômodos + recortes cobrem a malha exatamente

    def at(var: cp_model.IntVar, value: cp_model.IntVar | int) -> cp_model.IntVar:
        """Booleano que implica var == value."""
        b = m.new_bool_var("")
        m.add(var == value).only_enforce_if(b)
        return b

    side_cache: dict[tuple[int, str], cp_model.IntVar] = {}

    def on_side(i: int, side: str) -> cp_model.IntVar:
        if (i, side) not in side_cache:
            c = cells[i]
            var, value = {"front": (c.r1, 0), "back": (c.r2, q), "left": (c.c1, 0), "right": (c.c2, p)}[side]
            side_cache[(i, side)] = at(var, value)
        return side_cache[(i, side)]

    # a malha é a caixa envolvente dos cômodos (a frente vem da entrada); cada linha interna usada é face
    # de algum bloco, senão a mesma planta teria várias representações
    for side in ("left", "right", "back"):
        m.add_bool_or([on_side(i, side) for i in range(n)])
    for k in range(1, P):
        m.add_bool_or([at(c.c1, k) for c in every] + [at(p, kk) for kk in range(1, k + 1)])
    for k in range(1, Q):
        m.add_bool_or([at(c.r1, k) for c in every] + [at(q, kk) for kk in range(1, k + 1)])

    def touch(ci: _Cell, cj: _Cell) -> cp_model.IntVar:
        """Booleano que implica parede comum: como as linhas distam >= uma passagem, qualquer trecho comum serve."""
        subs = []
        for same, (a1, a2, b1, b2) in (
            ((ci.c2, cj.c1), (ci.r1, ci.r2, cj.r1, cj.r2)), ((cj.c2, ci.c1), (ci.r1, ci.r2, cj.r1, cj.r2)),
            ((ci.r2, cj.r1), (ci.c1, ci.c2, cj.c1, cj.c2)), ((cj.r2, ci.r1), (ci.c1, ci.c2, cj.c1, cj.c2)),
        ):
            s = m.new_bool_var("")
            m.add(same[0] == same[1]).only_enforce_if(s)
            m.add(a1 < b2).only_enforce_if(s)
            m.add(b1 < a2).only_enforce_if(s)
            subs.append(s)
        v = m.new_bool_var("")
        m.add_bool_or(subs).only_enforce_if(v)
        return v

    adj_cache: dict[tuple[int, int], cp_model.IntVar] = {}

    def adj(i: int, j: int) -> cp_model.IntVar:
        key = (min(i, j), max(i, j))
        if key not in adj_cache:
            adj_cache[key] = touch(cells[key[0]], cells[key[1]])
        return adj_cache[key]

    # folga da parede externa até a divisa, por lado
    clearance = {"left": GRID * bx1 - e, "right": site.width_mm - GRID * bx2 - e, "back": site.depth_mm - GRID * by2 - e}

    # entrada principal (DEC-0148), como validation.access.entrances: um cômodo e um lado. Nunca pela circulação
    # nem por cômodo de serviço que não dá acesso (lavanderia), se houver outro; quanto ela vale entra no objetivo
    trav = [i for i in range(n) if types[i].passage == "traversable"]
    circ = [i for i in trav if types[i].id == CIRCULATION_TYPE]
    entry = ([i for i in trav if i not in circ and (types[i].access_hub or types[i].zone != "servico")]
             or [i for i in trav if i not in circ] or trav)
    gates: dict[tuple[int, str], cp_model.IntVar] = {}
    walk = m.new_int_var(0, H, "walk")  # da fachada até a porta da lateral: em faixas da malha (fase 1) ou medido
    for side in ("front", *(s for s in ("left", "right") if s not in att)):
        for i in entry:
            gate = gates[i, side] = m.new_bool_var("")
            m.add_implication(gate, on_side(i, side))
            if side != "front":
                m.add(clearance[side] >= min_side_passage_mm(defaults)).only_enforce_if(gate)
                m.add(2 * cells[i].y <= by1 + by2).only_enforce_if(gate)
                m.add(walk >= (cells[i].r1 if topo_phase else cells[i].y - by1)).only_enforce_if(gate)
    m.add_exactly_one(gates.values())

    # acesso local (condição necessária; a global é checada depois por check_access). A circulação tem função
    # (design 21.2): ela liga pelo menos dois cômodos, e os privativos da zona íntima abrem para ela (ou para a
    # própria suíte), não para a sala ou a cozinha
    for i in range(n):
        if types[i].passage == "traversable":
            m.add_bool_or([adj(i, j) for j in trav if j != i] + [g for (k, _), g in gates.items() if k == i])
        else:
            suite = [j for j in range(n) if j != i and types[i].id in types[j].suite_access]
            access = circ if circ and types[i].zone == "intima" else trav
            m.add_bool_or([adj(i, j) for j in dict.fromkeys(access + suite)])
    if n >= 3:
        for c in circ:
            m.add(sum(adj(c, j) for j in range(n) if j != c) >= 2)
    # janela (design 22.2): restrição ou critério, conforme o nível da tentativa e o rigor do pedido
    window_soft: list[cp_model.IntVar] = []
    needing = [i for i in range(n) if types[i].window_need]
    # só conta o lado onde a lei permite janela (walls.window_sides): a rua, ou longe o bastante da divisa
    legal: dict[str, cp_model.IntVar] = {}
    for side, distance in clearance.items():
        legal[side] = m.new_bool_var(f"legal_{side}")
        m.add(distance >= defaults.window_min_distance_mm).only_enforce_if(legal[side])

    def window_on(i: int, side: str) -> cp_model.IntVar:
        v = m.new_bool_var("")
        m.add_implication(v, on_side(i, side))
        m.add_implication(v, legal[side])
        return v

    for i in needing:
        # a face voltada para um recorte não conta: a nota só a aceita sem parede a menos de 1,50 m (walls.window_sides)
        sides = [on_side(i, "front")] + [window_on(i, side) for side in legal]
        if _window_is_mandatory(types[i], request, attempt.all_windows):
            m.add_bool_or(sides)
        else:
            has = m.new_bool_var("")
            m.add_bool_or(sides).only_enforce_if(has)
            window_soft.append(has)
    # caminhos (DEC-0148): termos que só aproximam a nota (scoring.routes)
    terms = []
    bedrooms = [i for i in range(n) if types[i].passage == "private" and types[i].stay == "prolonged"]
    hub = max((entrance_hub(t) for t in types), default=0.0)
    social = [i for i in range(n) if hub and entrance_hub(types[i]) == hub]
    social_baths = _social_bath_pairs(types)
    bath = {pair: m.new_bool_var("") for pair in social_baths}
    for pair, chosen in bath.items():
        m.add_implication(chosen, adj(*pair))
    if bath:
        m.add_exactly_one(bath.values())
    if topo_phase and bath and circ and social and bedrooms:
        # banheiro social, como routes.social_bath_value: quartos por cuja porta a visita é obrigada a passar. Só
        # depende dos índices da malha (a fase 2 não o muda)
        passed = [m.new_bool_var("") for _ in bedrooms]
        routes = []
        for i in dict.fromkeys(i for i, _ in bath):
            for s in social:  # o banheiro abre direto para a área social: não passa por ninguém
                routes.append(m.new_bool_var(""))
                m.add_implication(routes[-1], adj(i, s))
        for (i, c), s, along_y, forward in product(bath, social, (True, False), (True, False, None)):
            if c not in circ:
                continue
            route = m.new_bool_var("")  # da área social s ao banheiro i pelo corredor c, num sentido do eixo dele
            routes.append(route)
            m.add_implication(route, bath[i, c])
            m.add_implication(route, adj(s, c))
            m.add_implication(route, narrow_x[c] if along_y else ~narrow_x[c])
            first, last = ("r1", "r2") if along_y else ("c1", "c2")
            lo, hi = ({k: getattr(cells[k], side) for k in (i, s, *bedrooms)} for side in (first, last))
            if forward is None:  # um em frente ao outro
                m.add(lo[i] < hi[s]).only_enforce_if(route)
                m.add(lo[s] < hi[i]).only_enforce_if(route)
            for bed, by_door in zip(bedrooms, passed):
                if forward is None:
                    continue
                # sem passar pela porta: o quarto fica (ao menos em parte) atrás da chegada ou além do banheiro
                behind, beyond = m.new_bool_var(""), m.new_bool_var("")
                m.add_bool_or([by_door, behind, beyond]).only_enforce_if(route)
                if forward:
                    m.add(lo[bed] < hi[s]).only_enforce_if(behind)
                    m.add(hi[bed] > lo[i]).only_enforce_if(beyond)
                else:
                    m.add(hi[bed] > lo[s]).only_enforce_if(behind)
                    m.add(lo[bed] < hi[i]).only_enforce_if(beyond)
            if forward:
                m.add(hi[s] <= lo[i]).only_enforce_if(route)
            elif forward is False:
                m.add(hi[i] <= lo[s]).only_enforce_if(route)
        nowhere = m.new_bool_var("")  # nenhum caminho social: vale o mesmo que passar por todos
        m.add_exactly_one([*routes, nowhere])
        terms.append(-WEIGHTS["social_bath"] / len(bedrooms) * sum(passed))
        terms.append(-WEIGHTS["social_bath"] * nowhere)
    # cada ponta do corredor se justifica pela porta de quem depende dele; o que passa dela é sobra
    door = math.ceil(MIN_PASSAGE_MM / GRID)
    suite_only = {t for kind in types for t in kind.suite_access}
    dependents = social + [i for i in range(n) if types[i].passage == "private" and types[i].zone == "intima"
                           and (types[i].wet or types[i].id not in suite_only)]
    usual = door * max(2, math.ceil((len(bedrooms) + 2) / 2))  # portas dos dois lados: quartos, um banheiro e a sala
    for c in circ:
        ends = []
        for first in (True, False):  # começo e fim do corredor
            idle = m.new_int_var(0, max(W, H), "")
            ends.append(idle)
            nobody = m.new_bool_var("")  # nenhuma porta: a ponta leva o corredor inteiro
            by = {k: m.new_bool_var("") for k in dependents}
            m.add_exactly_one([nobody, *by.values()])
            for along_y in (True, False):
                axis = narrow_x[c] if along_y else ~narrow_x[c]
                (lo, hi) = (cells[c].y, cells[c].y2) if along_y else (cells[c].x, cells[c].x2)
                m.add(idle >= hi - lo).only_enforce_if([nobody, axis])
                for k, chosen in by.items():
                    (a, b) = (cells[k].y, cells[k].y2) if along_y else (cells[k].x, cells[k].x2)
                    m.add(idle >= (b - lo if first else hi - a) - door).only_enforce_if([chosen, axis])
            for k, chosen in by.items():
                m.add_implication(chosen, adj(c, k))
        weight = WEIGHTS["circulation"] / len(circ)
        if topo_phase:  # em degraus, como a janela de área: em milímetros, a busca se perde em microajustes
            for limit in IDLE_STEPS:
                short = m.new_bool_var("")
                m.add(sum(ends) <= round(limit * usual)).only_enforce_if(short)
                terms.append(weight / 2 * short)
        else:
            terms.append(-weight / usual * sum(ends))

    # conectividade global dos atravessáveis (fluxo a partir da entrada): sem isso o solver cria "ilhas" e
    # check_access rejeita a planta
    if len(trav) > 1:
        big = len(trav) - 1
        flow: dict[tuple[int, int], cp_model.IntVar] = {}
        for i in trav:
            for j in trav:
                if i != j:
                    f = m.new_int_var(0, big, "")
                    m.add(f == 0).only_enforce_if(~adj(i, j))
                    flow[(i, j)] = f
        for i in trav:
            inflow = sum(flow[(j, i)] for j in trav if j != i)
            outflow = sum(flow[(i, j)] for j in trav if j != i)
            m.add(inflow - outflow == 1 - len(trav) * sum(g for (k, _), g in gates.items() if k == i))

    ids = [r.id for r in reqs]
    # simetria: cômodos intercambiáveis entram numa ordem fixa na malha (as trocas dão a mesma planta, DEC-0147)
    for group in interchangeable(request, furnishing.specs):
        ranks = [(Q + 1) * cells[ids.index(rid)].c1 + cells[ids.index(rid)].r1 for rid in group]
        for before, after in zip(ranks, ranks[1:]):
            m.add(before < after)

    # diversidade: diferir dos padrões proibidos em pelo menos min_diff pares
    rel: dict[tuple[int, int], list[cp_model.IntVar]] = {}
    for i in range(n if forbidden else 0):
        for j in range(i + 1, n):
            ci, cj = cells[i], cells[j]
            for lo, hi in ((ci.c2, cj.c1), (cj.c2, ci.c1), (ci.r2, cj.r1), (cj.r2, ci.r1)):
                b = m.new_bool_var("")
                m.add(lo <= hi).only_enforce_if(b)
                m.add(lo > hi).only_enforce_if(~b)
                rel.setdefault((i, j), []).append(b)
    differs: dict[tuple[int, int, tuple[bool, ...]], cp_model.IntVar] = {}  # o mesmo literal serve a todos os padrões
    for pattern in forbidden:
        diffs = []
        for (i, j), lits in rel.items():
            old = pattern.get((ids[i], ids[j]))
            if old is None:
                continue
            if (i, j, old) not in differs:
                # difere de verdade só se nenhuma relação que valia continua valendo (diagonal não conta)
                d = differs[i, j, old] = m.new_bool_var("")
                for lit, was in zip(lits, old):
                    if was:
                        m.add_implication(d, ~lit)
            diffs.append(differs[i, j, old])
        m.add(sum(diffs) >= min_diff)

    # objetivo (pesos de scoring.WEIGHTS)
    span = (site.width_mm + site.depth_mm) / GRID
    if request.relations:
        total_int = sum(r.intensity for r in request.relations)
        index = {rid: k for k, rid in enumerate(ids)}
        for r in request.relations:
            i, j = index[r.a], index[r.b]
            coef = WEIGHTS["relations"] * r.intensity / total_int
            if r.kind == "near":
                terms.append(coef * adj(i, j))
            else:
                dx, dy = m.new_int_var(0, 4 * int(span), ""), m.new_int_var(0, 4 * int(span), "")
                m.add_abs_equality(dx, cells[i].x + cells[i].x2 - cells[j].x - cells[j].x2)
                m.add_abs_equality(dy, cells[i].y + cells[i].y2 - cells[j].y - cells[j].y2)
                terms.append(coef / (2 * span) * (dx + dy))
    for k, t in targets.items():
        cap, smallest = limits[k]
        if topo_phase:  # o desvio de área (um produto) fica para a fase 2; aqui, estar dentro das janelas
            lo_f, hi_f = AREA_WINDOW
            hi = min(cap, round(max(hi_f * t * 1e6, 1.25 * smallest)))
            inside = m.new_bool_var("")
            m.add(area[k] >= min(round(lo_f * t * 1e6), hi)).only_enforce_if(inside)
            m.add(area[k] <= hi).only_enforce_if(inside)
            # metade do peso da área (calibrado na bancada; uma segunda janela, folgada, era inerte com o piso duro)
            terms.append(WEIGHTS["area_fit"] / len(targets) / 2 * inside)
        else:
            dev = m.new_int_var(0, 10**10, "")
            m.add_abs_equality(dev, area[k] - round(t * 1e6))
            # maior entre o relativo (protege cômodos pequenos) e o absoluto (protege os grandes)
            coef = max(1 / (len(targets) * t * 1e6), 1 / total_target_mm2)
            terms.append(-WEIGHTS["area_fit"] * coef * dev)
    # bloco cheio (design 20.1, item 1): recortes custam caro
    if topo_phase:
        for present, c in voids:
            terms.append(-WEIGHTS["compactness"] * (VOID_FIXED * present + VOID_CELL * c.cells))
        terms.append(-LINE_PRICE * (p + q))
    else:
        bw, bh = m.new_int_var(0, W, ""), m.new_int_var(0, H, "")
        m.add(bw == bx2 - bx1)
        m.add(bh == by2 - by1)
        box_area = m.new_int_var(0, W * H, "")
        m.add_multiplication_equality(box_area, [bw, bh])
        terms.append(-WEIGHTS["compactness"] * VOID_SCALE / (total_target_mm2 / GRID**2) * (box_area - sum(rect_area)))
    # cômodos iguais (mesmo tipo e mesmo alvo) com as mesmas medidas (design 20.1, item 3)
    twins = [(i, j) for i in range(n) for j in range(i + 1, n)
             if types[i].id == types[j].id and targets.get(i) == targets.get(j)]
    for i, j in twins:
        same = m.new_bool_var("")
        m.add(w[i] == w[j]).only_enforce_if(same)
        m.add(h[i] == h[j]).only_enforce_if(same)
        terms.append(WEIGHTS["alignment"] / len(twins) * same)
    # circulação e cômodos sem área-alvo: área custa, senão incham para encher o bloco
    price = UNTARGETED_PRICE * WEIGHTS["area_fit"] / total_target_mm2
    for k in range(n):
        if k not in targets:
            terms.append(-price * area[k])
    if window_soft:
        terms.append(WEIGHTS["ventilation"] / len(needing) * sum(window_soft))
    # zoneamento (design 22.1), o mesmo da nota (scoring.zoning_value): por onde se chega à circulação e aos
    # cômodos de uso concentrado; sala vale 1, cozinha 0,5 (`access_hub` do catálogo)
    items = circ + [i for i in range(n) if types[i].concentrated_use]
    if items and any(types[j].access_hub for j in range(n)):
        credits = []
        for it in items:
            hub = {j: 1.0 if j in circ and it not in circ else (types[j].access_hub or 0.0) for j in range(n) if j != it}
            for level in (1.0, 0.5):  # crédito = 0,5 por nível atingido: 1,0 com vizinho de nível 1, 0,5 com 0,5
                hosts = [j for j, v in hub.items() if v >= level]
                if hosts:
                    reached = m.new_bool_var("")
                    m.add_bool_or([adj(it, j) for j in hosts]).only_enforce_if(reached)
                    credits.append(0.5 * reached)
        if credits:
            terms.append(WEIGHTS["zoning"] / len(items) * sum(credits))
    # entrada: o `access_hub` de onde se entra, menos a distância da fachada (fundo estimado pela casa quadrada)
    terms += [WEIGHTS["entry"] * entrance_hub(types[i]) * gate for (i, _), gate in gates.items()]
    terms.append(-WEIGHTS["entry"] * (ROW_WALK if topo_phase else GRID / math.sqrt(total_target_mm2)) * walk)
    sunny = [k for k in range(n) if types[k].sun]
    if site.north and sunny:
        terms += [WEIGHTS["solar"] / len(sunny) * on_side(k, site.north) for k in sunny]
    wet = [k for k in range(n) if types[k].wet]
    wet_pairs = [(a, b) for x, a in enumerate(wet) for b in wet[x + 1:]]
    terms += [WEIGHTS["wet_grouping"] / len(wet_pairs) * adj(a, b) for a, b in wet_pairs]
    m.maximize(sum(terms))

    index_vars = [p, q] + [v for c in every for v in (c.c1, c.c2, c.r1, c.r2)]
    for var, value in zip(index_vars, topology or ()):
        m.add(var == value)

    solver = cp_model.CpSolver()
    solver.parameters.random_seed = seed
    solver.parameters.num_workers = 8
    # reprodutível (mesma semente = mesma planta, DEC-0123): oito estratégias de busca completa rodam lado a lado,
    # em lotes sincronizados, e vale a melhor. No OR-Tools 9.15, quando a busca não prova o ótimo, a planta mudava
    # entre execuções: a busca por vizinhança (LNS) não é determinística nem numa thread só, a troca de cláusulas
    # binárias entre as estratégias entra fora dos lotes, e com o LNS o total de tempo determinístico oscila.
    # O limite de lotes só vale com interleave_search e num_workers > 1 (com 1 worker o CP-SAT o ignora)
    solver.parameters.interleave_search = True
    solver.parameters.use_lns = False
    solver.parameters.share_binary_clauses = False
    solver.parameters.max_num_deterministic_batches = batches
    status = solver.solve(m)
    if status == cp_model.MODEL_INVALID:  # erro de programação, não "sem tempo"
        raise RuntimeError(f"modelo CP-SAT inválido: {m.validate()}")
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, "infeasible" if status == cp_model.INFEASIBLE else "timeout", []
    rooms = tuple(
        Room(id=r.id, type=r.type, rect=Rect(x=solver.value(c.x) * GRID, y=solver.value(c.y) * GRID,
                                             w=solver.value(wk) * GRID, h=solver.value(hk) * GRID))
        for r, c, wk, hk in zip(reqs, cells, w, h)
    )
    return Plan(site=site, rooms=rooms), "ok", [solver.value(v) for v in index_vars]


class GenerationError(Exception):
    """O pedido não gera nenhuma planta válida."""


class Alternative(BaseModel):
    model_config = ConfigDict(frozen=True)

    plan: Plan
    score: Score
    warnings: tuple[Issue, ...]


def _without_window(plan: Plan, catalog: Catalog, defaults: SiteDefaults) -> set[str]:
    return {issue.room_ids[0] for issue in check_ventilation(plan, catalog, defaults) if issue.code == "no_exterior_wall"}


def _best_orientation(plan: Plan, request: Request, catalog: Catalog, defaults: SiteDefaults) -> Plan:
    """A planta ou o espelho dela, o que tiver a maior nota (DEC-0147): com um lado encostado ou o norte na lateral,
    as duas orientações não valem o mesmo. O espelho não pode perder janela nem acesso."""
    flipped = mirror_plan(plan)
    if score_plan(flipped, request, catalog, defaults).total <= score_plan(plan, request, catalog, defaults).total:
        return plan
    lost = _without_window(flipped, catalog, defaults) - _without_window(plan, catalog, defaults)
    return plan if lost or check_access(flipped, catalog, defaults) else flipped


ATTACH_SEQUENCE = (("left",), ("left", "right"), ("left", "right", "back"))  # design 20.1, item 5
SIDE_PT = {"left": "esquerda", "right": "direita", "back": "do fundo"}


def _attach_if_needed(request: Request, catalog: Catalog, defaults: SiteDefaults, seed: int, batches: int,
                      min_diff: int, furnishing: Furnishing) -> tuple[Request, _Found, Issue | None]:
    """Primeira resolução; sem lados encostados no pedido e sem solução, tenta encostar nas divisas.

    Não se encosta para ganhar janela: cada implantação esgota os dois níveis de janela antes da seguinte.
    """
    attempts = _attempts(request, catalog)
    found = _solve(request, catalog, defaults, seed=seed, batches=batches, attempts=attempts, min_diff=min_diff,
                   furnishing=furnishing)
    out_of_budget = GenerationError("A busca esgotou o orçamento sem achar nenhuma planta: aumente --batches "
                                    "(isso não significa que o programa não cabe no terreno).")
    if found.status == "timeout":
        raise out_of_budget
    if found.plan is not None or request.site.attached_sides:
        return request, found, None
    timed_out = False
    for sides in ATTACH_SEQUENCE:
        attached = request.model_copy(update={"site": request.site.model_copy(update={"attached_sides": frozenset(sides)})})
        found = _solve(attached, catalog, defaults, seed=seed, batches=batches, attempts=attempts, min_diff=min_diff,
                       furnishing=furnishing)
        if found.plan is not None:
            names = " e ".join(SIDE_PT[s] for s in sides)
            note = Issue(code="attached", message=f"casa encostada na divisa {names}: o programa, com as áreas "
                                                  "pedidas, não coube com os afastamentos")
            return attached, found, note
        timed_out = timed_out or found.status == "timeout"
    if timed_out:
        raise out_of_budget
    return request, found, None


FEWER_CODE = "fewer_alternatives"  # aviso da rodada, igual em todas as plantas
# por que a geração parou antes de K plantas (DEC-0138)
STOP_REASONS = {
    "timeout": "a busca esgotou o orçamento antes de achar outra planta; pode haver mais, aumente --batches",
    "infeasible": "não há mais plantas diferentes o bastante das já encontradas, com esta implantação",
    "attempts": "o limite de tentativas acabou antes de achar outra planta válida",
    "windows": "não há mais plantas diferentes o bastante das já encontradas, com esta implantação e com janela em "
               "todos os cômodos que a pedem (window_rule \"relaxed\" aceita outras)",
}
# a planta saiu sem alguma janela preferida (design 22.2)
RELAXED_NOTES = {
    False: Issue(code="windows_relaxed", message="janela em todos os cômodos que a pedem: provado impossível com este "
                                                 "programa, este lote e as formas que o gerador tenta"),
    True: Issue(code="windows_unproven", message="a busca com janela em todos os cômodos esgotou o orçamento: não foi "
                                                 "provado que é impossível; aumente --batches"),
}


def generate_alternatives(request: Request, catalog: Catalog, *, k: int = 4, seed: int = 0,
                          batches: int = DEFAULT_BATCHES, max_attempts: int = 20,
                          defaults: SiteDefaults | None = None,
                          furniture: FurnitureData | None = None) -> list[Alternative]:
    """K plantas válidas e diferentes entre si; soluções rejeitadas são proibidas e o solver roda de novo.

    Com menos de K, todas levam o aviso `FEWER_CODE` com o motivo. Cada planta traz o arranjo do mobiliário
    (`plan.furniture`); em `enforce`, a que não comporta algum conjunto é rejeitada.
    """
    if not any(catalog.get(r.type).passage == "traversable" for r in request.rooms):
        raise GenerationError("O programa precisa de ao menos um cômodo atravessável (ex.: sala) para a entrada.")
    pairs = math.comb(len(request.rooms), 2)
    min_diff = max(1, math.ceil(MIN_DIFF_FRACTION * pairs))
    defaults = defaults or load_site_defaults()
    groups = interchangeable(request)
    furnishing = _furnishing(request, furniture)
    minimums = furniture_minimums(furnishing.specs, Plan(site=request.site).wall_ext_mm, MAX_ASPECT, GRID)
    target_notes = _target_notes(request, minimums)
    seen: list[Pattern] = []
    accepted: list[Alternative] = []
    request, found, attach_note = _attach_if_needed(request, catalog, defaults, seed, batches, min_diff, furnishing)
    if found.plan is None:
        raise GenerationError(_no_fit_message(request, catalog, defaults, furnishing))
    attempts, unproven = found.attempts, found.unproven
    all_windows = attempts[0].all_windows
    mandatory = {r.id for r in request.rooms if _window_is_mandatory(catalog.get(r.type), request, all_windows)}
    stop = "attempts"
    # a planta espelhada não é uma alternativa de verdade (design 22.4), nem com um lado encostado
    for attempt in range(max_attempts):
        if len(accepted) == k:
            break
        if attempt > 0:
            # nem a planta, nem o espelho dela, nem as duas com cômodos iguais trocados de lugar (DEC-0147)
            forbidden = [p for s in seen + [mirrored(s) for s in seen] for p in equivalents(s, groups)]
            # os padrões proibidos só acrescentam restrições: a forma já provada inviável continua inviável (DEC-0126).
            # O nível de janelas é o da 1ª planta: as seguintes não abrem mão de janela que cabe no lote (DEC-0146)
            found = _solve(request, catalog, defaults, seed=seed + attempt, batches=batches, attempts=attempts,
                           forbidden=forbidden, min_diff=min_diff, furnishing=furnishing)
            if found.plan is None:
                stop = found.status
                if stop == "infeasible" and all_windows and request.window_rule == "default":
                    stop = "windows"
                break
            attempts = found.attempts
        assert found.plan is not None
        plan = _best_orientation(found.plan, request, catalog, defaults)
        seen.append(relative_pattern(plan))
        missing = _without_window(plan, catalog, defaults)
        if validate_geometry(plan) or check_access(plan, catalog, defaults) or missing & mandatory:
            continue
        # a checagem exata (design 7.4) vem por último: depois dela, nada muda os cômodos, ou o arranjo ficaria velho
        plan, no_fit = check_furniture(plan, furnishing.specs, catalog, defaults, minimums)
        if no_fit and request.furniture_rule == "enforce":
            continue
        notes = ((attach_note,) if attach_note else ()) + target_notes + tuple(check_recommendations(plan, catalog))
        notes += tuple(no_fit)
        if missing and request.window_rule == "default":
            notes += (RELAXED_NOTES[unproven],)
        notes += tuple(check_entry(plan, catalog, defaults)) + tuple(check_ventilation(plan, catalog, defaults))
        accepted.append(Alternative(plan=plan, score=score_plan(plan, request, catalog, defaults),
                                    warnings=notes + tuple(check_site(plan, defaults))))
    if not accepted:
        raise GenerationError(f"Nenhuma das {len(seen)} soluções encontradas gerou uma planta válida (acesso, "
                              f"geometria, janela ou mobiliário): {STOP_REASONS[stop]}.")
    if len(accepted) < k:
        short = Issue(code=FEWER_CODE, message=f"{len(accepted)} de {k} alternativas: {STOP_REASONS[stop]}")
        accepted = [alt.model_copy(update={"warnings": (*alt.warnings, short)}) for alt in accepted]
    return accepted


def _target_notes(request: Request, minimums: Mapping[str, tuple[int, int]]) -> tuple[Issue, ...]:
    """`target_below_furniture` (design 7.5): só para o alvo pedido, menor que a área do `min_rect` da escada."""
    notes = []
    for r in request.rooms:
        if r.target_area_m2 and r.id in minimums:
            least = minimums[r.id][1] / 1e6
            if r.target_area_m2 < least:
                target = f"{r.target_area_m2:g}".replace(".", ",")
                message = f"{r.id}: alvo de {target} m² menor que o mínimo para o mobiliário, {_comma(least, 1)} m²"
                notes.append(Issue(code="target_below_furniture", message=message, room_ids=(r.id,),
                                   recommended=least, actual=r.target_area_m2))
    return tuple(notes)


def _no_fit_message(request: Request, catalog: Catalog, defaults: SiteDefaults, furnishing: Furnishing) -> str:
    site, sb = request.site, request.site.setbacks
    buildable = (site.width_mm - sb.left - sb.right) * (site.depth_mm - sb.front - sb.back) / 1e6
    needed = 0.0  # o gerador exige de cada cômodo o maior entre o seu piso (`room_floor`) e 0,7 x a área-alvo
    for r in request.rooms:
        target = room_target_m2(r, catalog)
        floor = room_floor(catalog.get(r.type), r.id in furnishing.specs, furnishing.stairs.get(r.id))[1] / 1e6
        needed += max(floor, MIN_TARGET_FACTOR * target if target else 0)
    distance = f"{defaults.window_min_distance_mm / 1000:.2f} m".replace(".", ",")
    windows = "" if request.window_rule == "relaxed" else (f" Janelas só contam a {distance} da divisa ou na rua: "
                                                           "window_rule \"relaxed\" deixa de exigi-las.")
    return (f"Nenhuma planta coube no terreno: os mínimos e as áreas pedidas somam ≈ {needed:.1f} m² de área útil "
            f"(cada cômodo com pelo menos {MIN_TARGET_FACTOR:.0%} do alvo), a área edificável (terreno menos "
            f"recuos) é ≈ {buildable:.1f} m², e as larguras mínimas e passagens também precisam caber. "
            f"Tente menos cômodos, áreas menores, recuos menores ou mais lotes de busca (--batches).{windows}")
