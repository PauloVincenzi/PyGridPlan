"""Pontos em que a referência k = 4 esgotou o orçamento: de novo com k = 4 e orçamento de 120 s.
Uso: PYTHONPATH=src python recheck.py prefixo_k2 prefixo_k4 (os mesmos prefixos do report.py)."""
import glob, json, sys, time
from ortools.sat.python import cp_model
import pygridplan.validation.furniture as o
from pygridplan.model.furniture import load_furniture, set_spec
P2, P4 = sys.argv[1], sys.argv[2]
o.PASSAGES, o.SOLVE_BUDGET_S = 4, 120.0
st = []
class R(cp_model.CpSolver):
    def solve(self, *a, **k):
        s = super().solve(*a, **k); st.append((self.status_name(s), round(self.deterministic_time, 2))); return s
o.cp_model.CpSolver = R
D = load_furniture()
for f in sorted(glob.glob(P4 + "_*.json")):
    k2 = json.load(open(f.replace(P4, P2, 1)))
    for key, v in json.load(open(f)).items():
        if v[0] != "orcamento": continue
        sid, prof, w, d = key.split("|"); s = set_spec(sid, prof, D)
        st.clear(); t = time.perf_counter(); r = o.fits(s, int(w), int(d))
        print(key, "k2", k2[key][0], "| k4 (120 s):", "cabe" if r else "None", st, f"{time.perf_counter()-t:.1f} s", flush=True)
