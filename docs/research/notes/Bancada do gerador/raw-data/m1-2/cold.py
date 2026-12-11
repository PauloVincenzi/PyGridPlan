"""Custo do primeiro uso (frio) no branch: o pré-cálculo das escadas de cada pedido, na ordem da bancada, com uma pasta
de cache só (PYGRIDPLAN_CACHE_DIR, que deve começar vazia). Deixa o cache quente para a bancada.

Uso: PYTHONPATH=<src do branch> PYGRIDPLAN_CACHE_DIR=<pasta vazia> python cold.py PASTA_DOS_PEDIDOS
"""
import json
import sys
import time
from pathlib import Path

from pygridplan.generators import cpsat
from pygridplan.model.request import load_request
from pygridplan.validation import furniture

ALL = ("one-bedroom", "small-lot", "basic-program", "three-bedroom", "large-house")
assert not list(furniture.CACHE_DIR.glob("*.json")), f"o cache precisa começar vazio: {furniture.CACHE_DIR}"
for name in ALL:
    request = load_request(Path(sys.argv[1]) / f"{name}.json")
    t0 = time.perf_counter()
    furnishing = cpsat._furnishing(request, None)
    print(json.dumps(dict(request=name, sets=len(set(furnishing.specs.values())), cold=round(time.perf_counter() - t0, 2),
                          files=len(list(furniture.CACHE_DIR.glob("*.json"))))), flush=True)
