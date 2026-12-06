"""S4 do M1.3: implantação (design 6.2) com casa, 2 blocos e 2 áreas; tempo até o ótimo por esquema.

Código descartável, só envelopes retangulares (largo ou comprido; o L e o U do design não estão aqui). Mede o tempo
até a melhor solução aparecer e até ela ser provada ótima, com um teto de segurança de 120 s por esquema.

Cenário (pedido de teste; as medidas de piscina, horta e oficina são entrada do usuário, não dado):
lote e recuos da casa grande (15 x 30 m; frente 5, fundo 3, laterais 1,5 m; norte no fundo); casa com 98 m² de
alvos; edícula de hóspedes (quarto 10 + banheiro 2,4 m²); oficina de 14 m²; piscina 3 x 6 m; horta 2,4 x 5 m;
quintal de pelo menos 40 m²; relação "oficina perto da piscina".

Restrições: casa nos recuos, com a frente no recuo frontal (âncora do design 6.2; a 1ª versão, sem a âncora, pôs os
anexos na frente da casa: s4-unanchored.jsonl); anexos com o recuo frontal e encostados em pelo menos uma divisa (fundo, lateral ou
canto, design 4.3), ou a >= 0,90 m dela; 0,90 m entre blocos; nada se sobrepõe; caminho reto ou em L, de 0,90 m,
da casa até cada anexo, sem cruzar blocos nem áreas (cruza o quintal); a edícula tem um lado com janela possível.
Objetivo (a previsão): casa no meio da faixa [1,0; 1,3] x alvos; relação; sol (3 m livres de blocos ao norte da
casa); lados da casa com 1,50 m livres de blocos; quintal maior; caminhos curtos.
Esquemas seguintes: diferem do anterior no encosto de algum anexo ou no lado da casa em que fica a piscina.

Uso: python siting.py [esquemas] [células por metro: 10 = 100 mm, 2 = 500 mm] [rep | padrao]
"rep" é a configuração reprodutível do gerador (lotes intercalados, sem LNS, sem limite de lotes); "padrao" é o
CP-SAT com 8 workers e LNS, que não é reprodutível. Na grade de 500 mm, as medidas sobem para o múltiplo seguinte.
Uma linha JSON por esquema e família.
"""
import json
import math
import sys
import time

from ortools.sat.python import cp_model

S = 10  # células por metro
W = D = PATH = 0
SB: dict[str, int] = {}
HOUSE, EDICULA, OFICINA = 98.04, 12.4, 14.0  # m² de alvos
WEIGHTS = dict(size=3.0, relation=3.0, sun=1.0, windows=3.0, outdoor=1.0, paths=1.0)  # [X]


def c(meters: float) -> int:
    """Medida em células, arredondada para cima."""
    return math.ceil(meters * S - 1e-9)


def set_grid(cells_per_meter: int) -> None:
    global S, W, D, PATH, SB
    S = cells_per_meter
    W, D, PATH = c(15), c(30), c(0.9)
    SB = dict(front=c(5), back=c(3), left=c(1.5), right=c(1.5))


class Box:
    def __init__(self, m: cp_model.CpModel, name: str, w: tuple[int, int], h: tuple[int, int]):
        self.x, self.y = m.new_int_var(0, W, f"x_{name}"), m.new_int_var(0, D, f"y_{name}")
        self.w, self.h = m.new_int_var(*w, f"w_{name}"), m.new_int_var(*h, f"h_{name}")
        self.x2, self.y2 = m.new_int_var(0, W, f"x2_{name}"), m.new_int_var(0, D, f"y2_{name}")  # o fim do intervalo
        self.ix = m.new_interval_var(self.x, self.w, self.x2, f"ix_{name}")
        self.iy = m.new_interval_var(self.y, self.h, self.y2, f"iy_{name}")
        self.area = m.new_int_var(0, W * D, f"a_{name}")
        m.add_multiplication_equality(self.area, [self.w, self.h])


def strip(m, box, side, depth, blockers):
    """Faixa livre de `depth` ao lado `side` de box, dentro do lote e sem blocos; devolve o booleano."""
    on = m.new_bool_var("")
    (x, w, x2), (y, h, y2) = {"left": ((box.x - depth, depth, box.x), (box.y, box.h, box.y2)),
                              "right": ((box.x2, depth, box.x2 + depth), (box.y, box.h, box.y2)),
                              "back": ((box.x, box.w, box.x2), (box.y2, depth, box.y2 + depth))}[side]
    m.add(x >= 0).only_enforce_if(on)
    m.add(x2 <= W).only_enforce_if(on)
    m.add(y2 <= D).only_enforce_if(on)
    ix, iy = m.new_optional_interval_var(x, w, x2, on, ""), m.new_optional_interval_var(y, h, y2, on, "")
    for b in blockers:
        m.add_no_overlap_2d([ix, b.ix], [iy, b.iy])
    return on


def door(m, box):
    """Quadrado de PATH x PATH encostado por fora num lado do bloco: (x, y)."""
    x, y = m.new_int_var(0, W - PATH, ""), m.new_int_var(0, D - PATH, "")
    sides = [m.new_bool_var("") for _ in range(4)]
    m.add_exactly_one(sides)
    for on, fixed, along in ((sides[0], x == box.x - PATH, "y"), (sides[1], x == box.x2, "y"),
                             (sides[2], y == box.y - PATH, "x"), (sides[3], y == box.y2, "x")):
        m.add(fixed).only_enforce_if(on)
        lo, var, hi = (box.y, y, box.y2) if along == "y" else (box.x, x, box.x2)
        m.add(var >= lo).only_enforce_if(on)
        m.add(var + PATH <= hi).only_enforce_if(on)
    return x, y


def path(m, a, b, obstacles):
    """Caminho reto ou em L de a até b; devolve o comprimento (soma dos trechos)."""
    (sx, sy), (tx, ty) = door(m, a), door(m, b)
    lo_x, hi_x, lo_y, hi_y = (m.new_int_var(0, n, "") for n in (W, W, D, D))
    m.add_min_equality(lo_x, [sx, tx])
    m.add_max_equality(hi_x, [sx, tx])
    m.add_min_equality(lo_y, [sy, ty])
    m.add_max_equality(hi_y, [sy, ty])
    first = m.new_bool_var("")  # horizontal a partir da casa, depois vertical; senão o contrário
    legs = []
    span_x, span_y = m.new_int_var(PATH, W, ""), m.new_int_var(PATH, D, "")  # o intervalo impõe início + tamanho = fim
    for on, hy, vx in ((first, sy, tx), (~first, ty, sx)):
        legs.append((m.new_optional_interval_var(lo_x, span_x, hi_x + PATH, on, ""),
                     m.new_optional_interval_var(hy, PATH, hy + PATH, on, "")))
        legs.append((m.new_optional_interval_var(vx, PATH, vx + PATH, on, ""),
                     m.new_optional_interval_var(lo_y, span_y, hi_y + PATH, on, "")))
    for ix, iy in legs:
        m.add_no_overlap_2d([ix] + [o.ix for o in obstacles], [iy] + [o.iy for o in obstacles])
    return (hi_x - lo_x) + (hi_y - lo_y)


def model(family: str):
    m = cp_model.CpModel()
    m2 = S * S  # células por m²
    gap = c(0.9)  # entre blocos e do anexo solto à divisa [X]
    lo, hi = math.ceil(HOUSE * m2), math.floor(1.3 * HOUSE * m2)
    house = Box(m, "casa", (c(4), W - SB["left"] - SB["right"]), (c(4), D - SB["front"] - SB["back"]))
    m.add(house.area >= lo)
    m.add(house.area <= hi)
    m.add(house.x >= SB["left"])
    m.add(house.x2 <= W - SB["right"])
    m.add(house.y == SB["front"])  # âncora na frente (design 6.2); a largura (esquerda, centro, direita) é livre
    m.add(house.y2 <= D - SB["back"])
    if family == "largo":
        m.add(100 * house.w >= 115 * house.h)
    else:
        m.add(100 * house.h >= 115 * house.w)
    signature = []
    annexes = []
    for name, target in (("edicula", EDICULA), ("oficina", OFICINA)):
        box = Box(m, name, (c(2.6), c(8)), (c(2.6), c(8)))
        m.add(box.area >= math.ceil(target * m2))
        m.add(box.area <= math.floor(1.3 * target * m2))
        m.add(10 * box.w <= 25 * box.h)
        m.add(10 * box.h <= 25 * box.w)
        m.add(box.y >= SB["front"])
        attached = []
        for side, on_line, away in (("left", box.x == 0, box.x >= gap), ("right", box.x2 == W, box.x2 <= W - gap),
                                    ("back", box.y2 == D, box.y2 <= D - gap)):
            b = m.new_bool_var(f"{name}_{side}")
            m.add(on_line).only_enforce_if(b)
            m.add(away).only_enforce_if(~b)
            attached.append(b)
        m.add_bool_or(attached)
        signature += attached
        annexes.append(box)
    edicula, oficina = annexes
    areas = []
    for name, (a, b) in (("piscina", (c(3), c(6))), ("horta", (c(2.4), c(5)))):
        turn = m.new_bool_var(f"giro_{name}")
        box = Box(m, name, (a, b), (a, b))
        m.add(box.w == a + (b - a) * turn)
        m.add(box.h == b - (b - a) * turn)
        m.add(box.y >= SB["front"])
        areas.append(box)
    pool, garden = areas
    yard = Box(m, "quintal", (c(3), W), (c(3), D))
    m.add(yard.area >= math.ceil(40 * m2))
    m.add(yard.y >= SB["front"])
    blocks = [house, edicula, oficina]
    every = blocks + areas + [yard]
    m.add_no_overlap_2d([b.ix for b in every], [b.iy for b in every])
    for i, a in enumerate(blocks):
        for b in blocks[i + 1:]:
            apart = []
            for cond in (a.x2 + gap <= b.x, b.x2 + gap <= a.x, a.y2 + gap <= b.y, b.y2 + gap <= a.y):
                apart.append(m.new_bool_var(""))
                m.add(cond).only_enforce_if(apart[-1])
            m.add_bool_or(apart)
    for side, yes, no in (("left", pool.x2 <= house.x, pool.x2 >= house.x + 1),
                          ("right", pool.x >= house.x2, pool.x + 1 <= house.x2),
                          ("back", pool.y >= house.y2, pool.y + 1 <= house.y2)):
        b = m.new_bool_var(f"piscina_{side}")  # reificado nos dois sentidos: o esquema seguinte muda a geometria
        m.add(yes).only_enforce_if(b)
        m.add(no).only_enforce_if(~b)
        signature.append(b)
    # a edícula tem quarto: um lado com janela possível (não encostado, 1,50 m livres de blocos)
    m.add_bool_or([strip(m, edicula, s, c(1.5), [house, oficina]) for s in ("left", "right", "back")])
    windows = [strip(m, house, s, c(1.5), annexes) for s in ("left", "right", "back")]
    sun = strip(m, house, "back", c(3), annexes)
    lengths = [path(m, house, a, blocks + areas) for a in annexes]
    reach = c(10)  # 1 - distância / 10 m, cortado em 0 (design 7.3)
    dist = m.new_int_var(0, W + D, "")
    dx, dy = m.new_int_var(0, W, ""), m.new_int_var(0, D, "")
    m.add_max_equality(dx, [0, oficina.x - pool.x2, pool.x - oficina.x2])
    m.add_max_equality(dy, [0, oficina.y - pool.y2, pool.y - oficina.y2])
    m.add(dist == dx + dy)
    near = m.new_int_var(0, reach, "")
    m.add_max_equality(near, [0, reach - dist])
    dev = m.new_int_var(0, hi, "")
    m.add_abs_equality(dev, house.area - round(1.15 * HOUSE * m2))
    m.maximize(-WEIGHTS["size"] / (0.15 * HOUSE * m2) * dev + WEIGHTS["relation"] / reach * near
               + WEIGHTS["sun"] * sun + WEIGHTS["windows"] / 3 * sum(windows)
               + WEIGHTS["outdoor"] / (W * D) * yard.area - WEIGHTS["paths"] / (W + D) * sum(lengths))
    return m, signature, dict(house=house, edicula=edicula, oficina=oficina, piscina=pool, horta=garden, quintal=yard)


class Clock(cp_model.CpSolverSolutionCallback):
    """Instante de cada solução melhor."""

    def __init__(self, t0: float):
        super().__init__()
        self.t0, self.found = t0, []

    def on_solution_callback(self) -> None:
        self.found.append((round(time.perf_counter() - self.t0, 3), self.objective_value))


def main() -> None:
    schemes = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    set_grid(int(sys.argv[2]) if len(sys.argv) > 2 else 10)
    config = sys.argv[3] if len(sys.argv) > 3 else "rep"
    for family in ("largo", "comprido"):
        m, signature, boxes = model(family)
        for k in range(schemes):
            solver = cp_model.CpSolver()
            solver.parameters.random_seed = k
            solver.parameters.num_workers = 8
            if config == "rep":
                solver.parameters.interleave_search = True
                solver.parameters.use_lns = False
                solver.parameters.share_binary_clauses = False
            solver.parameters.max_time_in_seconds = 120  # teto de segurança; a medida é o tempo até o ótimo
            t0 = time.perf_counter()
            clock = Clock(t0)
            status = solver.solve(m, clock)
            row: dict = dict(grid_mm=1000 // S, config=config, family=family, scheme=k + 1,
                             status=solver.status_name(status), wall=round(time.perf_counter() - t0, 3),
                             vars=len(m.proto.variables), constraints=len(m.proto.constraints))
            if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                best = solver.objective_value
                row["objective"], row["bound"] = round(best, 4), round(solver.best_objective_bound, 4)
                row["first"] = clock.found[0][0]
                row["best_found"] = next(t for t, v in clock.found if v >= best - 1e-9)
                row["rects_m"] = {n: [solver.value(v) / S for v in (b.x, b.y, b.w, b.h)] for n, b in boxes.items()}
                row["signature"] = [lit.name for lit in signature if solver.value(lit)]
                m.add_bool_or([~lit if solver.value(lit) else lit for lit in signature])
            print(json.dumps(row, ensure_ascii=False), flush=True)
            if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                break


if __name__ == "__main__":
    main()
