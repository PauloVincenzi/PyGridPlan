"""Nota de cada planta dos spikes depois da melhor orientação (planta ou espelho, como o gerador faz, DEC-0168).

Sem solver: só cpsat._best_orientation e a nota. O espelho dá ao L de canto fixo (fundo à direita) a planta do outro
canto, mas não escolhe o canto: num lote assimétrico, o solver já escolheu a planta pela orientação fixa (README, S2).
Uso: PYTHONPATH=<src> python orient.py PEDIDOS PLANTAS s1.jsonl [...]
Imprime uma linha JSON por planta: pedido, configuração, lotes, semente, nota orientada e se espelhou.
"""
import json
import sys
from pathlib import Path

from pygridplan.generators.cpsat import _best_orientation
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import load_plan
from pygridplan.model.request import load_request
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.scoring.score import score_plan

requests, plans = Path(sys.argv[1]), Path(sys.argv[2])
catalog, defaults = load_catalog(), load_site_defaults()
for row in (json.loads(line) for f in sys.argv[3:] for line in Path(f).read_text(encoding="utf-8").splitlines()):
    if row["status"] != "ok":
        continue
    request = load_request(requests / f"{row['request']}.json")
    plan = load_plan(plans / row["request"] / f"{row['config']}-b{row['batches']}-s{row['seed']}.json")
    best = _best_orientation(plan, request, catalog, defaults)
    print(json.dumps(dict(request=row["request"], config=row["config"], batches=row["batches"], seed=row["seed"],
                          score=round(score_plan(best, request, catalog, defaults).total, 4), mirrored=best != plan)))
