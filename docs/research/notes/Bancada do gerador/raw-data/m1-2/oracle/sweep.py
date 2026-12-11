"""Rodada 1: um conjunto × 4 perfis na grade de 100 mm (w ≤ d), com a faixa do grupo do conjunto. Grava por ponto
(desfecho, tempo de parede de `fits`, erros do verificador); o verificador roda fora do tempo medido.
O oráculo é o de src/ (`pygridplan.validation.furniture`), com PASSAGES trocado em tempo de execução.
Uso: PYTHONPATH=src python sweep.py PASSAGES conjunto saída.json"""
import json, sys, time
from ortools.sat.python import cp_model
import pygridplan.validation.furniture as o
from pygridplan.model.furniture import load_furniture, set_spec

k, set_id, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
o.PASSAGES = k
RANGES = {  # (w mínimo, w máximo, d máximo), em mm
    "quarto_casal": (1500, 3100, 4100), "quarto_duplo": (1500, 3100, 4100), "quarto_solteiro": (1500, 3100, 4100),
    "sala_estar": (1500, 4000, 5000), "sala_jantar": (1500, 4000, 5000), "copa": (1500, 4000, 5000),
    "cozinha": (1500, 4000, 5000), "banheiro": (800, 2600, 4000), "lavabo": (800, 2600, 4000),
    "lavanderia": (800, 2600, 4000),
}
last = []
class Recording(cp_model.CpSolver):
    def solve(self, *a, **kw):
        st = super().solve(*a, **kw); last.append(st); return st
o.cp_model.CpSolver = Recording
DATA = load_furniture()
w0, w1, dmax = RANGES[set_id]
res = {}
for prof in ("nbr", "mcmv", "ergonomico", "folgado"):
    s = set_spec(set_id, prof, DATA)
    for w in range(w0, w1 + 1, 100):
        for d in range(w, dmax + 1, 100):
            last.clear(); t = time.perf_counter()
            r = o.fits(s, w, d)
            dt = time.perf_counter() - t
            bad = []
            if r is not None:
                kind = "cabe"
                bad = o.arrangement_errors(s, w, d, r)
                if not o.reachable(w, d, r, r[len(s.items)].body, s.circulation): bad.append("sem alcance")
            elif not last: kind = "largura"
            elif last[-1] == cp_model.INFEASIBLE: kind = "inviavel"
            elif last[-1] == cp_model.UNKNOWN: kind = "orcamento"
            else: kind = "outro"
            res[f"{set_id}|{prof}|{w}|{d}"] = (kind, round(dt, 4), bad)
json.dump(res, open(out, "w"), indent=0)
print(set_id, "ok", flush=True)
