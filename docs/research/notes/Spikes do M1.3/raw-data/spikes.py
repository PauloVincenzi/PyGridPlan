"""Spikes S1, S2, S3 e S6 do M1.3: famílias de forma no gerador da main (2eae499), sem mudar src/.

Código descartável. Remenda em memória o texto de cpsat._phase em três pontos:
1. malha por eixo (P colunas x Q faixas) no lugar de MAX_LINES nos dois;
2. depois dos recortes, as restrições da família (design do M1.3, 7.1): proporção 1,15 para largo e comprido;
   L com um recorte num canto, U com um recorte no meio do fundo; todo recorte com lados >= 1,50 m e área
   >= 10 % da caixa;
3. a face voltada para um desses recortes conta como janela. O solver de hoje não a conta (DEC-0166), mas a nota
   (walls.window_sides) conta, porque o recorte tem >= 1,50 m. Sem isso, o L e o U só perdem fachada.
Tentativas por família (design 7.2): todas as janelas com teto 1,5 e 2,0; depois só as obrigatórias.
Nada de espelho, nem de K alternativas: cada família gera uma planta.

Uso: PYTHONPATH=<src> python spikes.py PEDIDOS SAÍDA pedido configuração [lotes] [semente]
Imprime uma linha JSON e grava a planta em SAÍDA/<pedido>/<configuração>-b<lotes>-s<semente>.json.
"""
import inspect
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

from metrics import measure
from pygridplan.generators import cpsat
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import save_plan
from pygridplan.model.request import load_request
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.scoring.score import score_plan
from pygridplan.validation.access import check_access
from pygridplan.validation.checks import validate_geometry

CONFIGS = {  # malha (colunas, faixas), recortes, proporção, posição do recorte
    "largo-6x6": dict(grid=(6, 6), voids=0, ratio="wide"),
    "comprido-6x6": dict(grid=(6, 6), voids=0, ratio="long"),
    "comprido-4x8": dict(grid=(4, 8), voids=0, ratio="long"),
    "L-fixo-6x6": dict(grid=(6, 6), voids=1, place="back-right"),  # canto dado pela implantação
    "L-canto-6x6": dict(grid=(6, 6), voids=1, place="corner"),  # o solver escolhe o canto
    "livre2-6x6": dict(grid=(6, 6), voids=2, place="edge"),  # até 2 recortes de borda, como a reserva de hoje
    "U-8x8": dict(grid=(8, 8), voids=1, place="back-middle"),
    "U-raso-8x8": dict(grid=(8, 8), voids=1, place="back-middle", shallow=True),  # pátio não mais fundo que largo
}
MIN_VOID_MM, MIN_VOID_SHARE, RATIO = 1500, 0.10, 1.15  # design do M1.3, 7.1 [X]
CONFIG: dict = {}


def family(env: dict) -> None:
    """Restrições da família; dá ao recorte as coordenadas (o _Cell opcional não as tem)."""
    m, X, Y, p, q, voids = env["m"], env["X"], env["Y"], env["p"], env["q"], env["voids"]
    GRID, ext = cpsat.GRID, env["ext"]
    bw, bh = env["bx2"] - X[0], env["by2"] - Y[0]
    w, h = GRID * bw + ext, GRID * bh + ext  # medidas externas, em mm
    if CONFIG.get("ratio") == "wide":
        m.add(100 * w >= round(100 * RATIO) * h)
    elif CONFIG.get("ratio") == "long":
        m.add(100 * h >= round(100 * RATIO) * w)
    if not voids:
        return
    box = m.new_int_var(0, 10**6, "box")
    m.add_multiplication_equality(box, [bw, bh])
    side = -(-MIN_VOID_MM // GRID)

    def at(var, value):
        b = m.new_bool_var("")
        m.add(var == value).only_enforce_if(b)
        return b

    for present, c in voids:
        c.x, c.x2, c.y, c.y2 = (m.new_int_var(0, 10**4, "") for _ in range(4))
        for idx, coord, lines in ((c.c1, c.x, X), (c.c2, c.x2, X), (c.r1, c.y, Y), (c.r2, c.y2, Y)):
            m.add_element(idx, lines, coord)
        vw, vh = m.new_int_var(0, 10**4, ""), m.new_int_var(0, 10**4, "")
        m.add(vw == c.x2 - c.x)
        m.add(vh == c.y2 - c.y)
        area = m.new_int_var(0, 10**8, "")
        m.add_multiplication_equality(area, [vw, vh])
        for cond in (vw >= side, vh >= side, round(1 / MIN_VOID_SHARE) * area >= box):
            m.add(cond).only_enforce_if(present)
        if CONFIG.get("shallow"):  # sem o aviso deep_recess do design (7.1): fundo <= largura
            m.add(vh <= vw).only_enforce_if(present)
    present, c = voids[0]
    m.add(present == 1)  # a família exige o recorte
    place = CONFIG["place"]
    if place == "back-right":
        m.add(c.c2 == p)
        m.add(c.r2 == q)
    elif place == "corner":
        m.add_bool_or([at(c.c1, 0), at(c.c2, p)])
        m.add_bool_or([at(c.r1, 0), at(c.r2, q)])
    elif place == "back-middle":
        m.add(c.r2 == q)
        m.add(c.r1 >= 1)
        m.add(c.c1 >= 1)
        m.add(c.c2 <= p - 1)


def void_windows(env: dict, i: int) -> list:
    """Janela pela face do cômodo i encostada num recorte presente (que tem lados >= 1,50 m)."""
    m, room = env["m"], env["cells"][i]
    found = []
    for present, c in env["voids"]:
        b = m.new_bool_var("")
        m.add_implication(b, present)
        m.add_implication(b, env["touch"](room, c))
        found.append(b)
    return found


def _patch() -> None:
    src = inspect.getsource(cpsat._phase)
    edits = [
        ("P, Q = max(1, min(MAX_LINES, n, W // gap)), max(1, min(MAX_LINES, n, H // gap))",
         "P, Q = max(1, min(SPIKE_GRID[0], n, W // gap)), max(1, min(SPIKE_GRID[1], n, H // gap))"),
        ("    every = cells + [c for _, c in voids]\n",
         "    spike_family(locals())\n    every = cells + [c for _, c in voids]\n"),
        ("sides = [on_side(i, \"front\")] + [window_on(i, side) for side in legal]",
         "sides = [on_side(i, \"front\")] + [window_on(i, side) for side in legal] + spike_void_windows(locals(), i)"),
    ]
    for old, new in edits:
        if src.count(old) != 1:  # o gerador mudou: o remendo não se aplica
            raise RuntimeError(f"remendo não aplicável: {old!r}")
        src = src.replace(old, new)
    setattr(cpsat, "spike_family", family)
    setattr(cpsat, "spike_void_windows", void_windows)
    exec(compile(src, cpsat.__file__, "exec"), cpsat.__dict__)


calls: list[dict] = []
_solve = cp_model.CpSolver.solve


def recording(self, *args, **kwargs):
    t0 = time.perf_counter()
    status = _solve(self, *args, **kwargs)
    calls.append(dict(status=self.status_name(status), wall=round(time.perf_counter() - t0, 2)))
    return status


def main() -> None:
    folder, out, name, label = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    batches = int(sys.argv[5]) if len(sys.argv) > 5 else cpsat.DEFAULT_BATCHES
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    CONFIG.update(CONFIGS[label])
    setattr(cpsat, "SPIKE_GRID", CONFIG["grid"])
    _patch()
    cp_model.CpSolver.solve = recording
    catalog, defaults = load_catalog(), load_site_defaults()
    request = load_request(folder / f"{name}.json")
    v = CONFIG["voids"]
    attempts = tuple(cpsat.Attempt(level, v, cap) for level in (True, False) for cap in (1.5, 2.0))
    start, cpu = time.perf_counter(), time.process_time()
    found = cpsat._solve(request, catalog, defaults, seed=seed, batches=batches, attempts=attempts)
    row: dict = dict(request=name, config=label, batches=batches, seed=seed, status=found.status,
               total=round(time.perf_counter() - start, 1), cpu=round(time.process_time() - cpu, 1), calls=calls)
    if found.plan is not None:
        plan = found.plan
        score = score_plan(plan, request, catalog, defaults)
        crit = {c.name: round(c.value, 3) for c in score.criteria}
        weights = {c.name: c.weight for c in score.criteria}
        rest = sum(weights.values()) - weights["compactness"]
        row.update(attempt=list(found.attempts[0]), unproven=found.unproven, score=round(score.total, 4),
                   score_no_compactness=round(sum(crit[k] * weights[k] for k in crit if k != "compactness") / rest, 4),
                   criteria=crit,
                   invalid=[i.code for i in validate_geometry(plan) + check_access(plan, catalog, defaults)],
                   **measure(plan, catalog, defaults))
        path = out / name / f"{label}-b{batches}-s{seed}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        save_plan(plan, path)
    print(json.dumps(row, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
