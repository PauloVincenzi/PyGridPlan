"""S5 do M1.3: forma, cômodos sem fachada e ventilação cruzada nas plantas salvas (sem solver).

Uso: PYTHONPATH=<src>;<esta pasta> python s5.py PASTA [PASTA ...]
Cada PASTA tem uma subpasta por pedido com as plantas em .json (out/calibration-2, tests/fixtures/plans/s08-calibration,
plans/ desta pasta). Imprime uma linha JSON por planta.
"""
import json
import sys
from pathlib import Path

from metrics import measure
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import load_plan
from pygridplan.model.site_defaults import load_site_defaults

catalog, defaults = load_catalog(), load_site_defaults()
for root in map(Path, sys.argv[1:]):
    for request in sorted(p for p in root.iterdir() if p.is_dir()):
        for path in sorted(request.glob("*.json")):
            row = dict(set=root.name, request=request.name, plan=path.stem)
            print(json.dumps(row | measure(load_plan(path), catalog, defaults), ensure_ascii=False))
