"""Escada do oráculo (solteiro, passo 50) contra a força bruta (brute_spec.py): em (w, hmin - 50) a força bruta não pode
achar arranjo (senão é falso negativo do oráculo); em (w, hmin) deve achar (com passo 50 isso só prova onde as medidas
são múltiplas de 50). As chamadas da força bruta rodam em paralelo. O oráculo é o de src/.
Uso: PYTHONPATH=src python crosscheck.py perfil..."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pygridplan.validation.furniture as o
from pygridplan.model.furniture import load_furniture, set_spec
HERE = str(Path(__file__).with_name("brute_spec.py"))
def brute(args):
    prof, w, d = args
    out = subprocess.run([sys.executable, HERE, prof, str(w), str(d), "50", "any"], capture_output=True, text=True)
    return int(out.stdout.strip().splitlines()[-1])
for prof in sys.argv[1:]:
    s = set_spec("quarto_solteiro", prof, load_furniture())
    w, d, STEP, h = 1500, 3800, 50, {}
    while w <= 2600 and d >= 1500:
        if o.fits(s, w, d) is not None: d -= STEP
        else: h[w] = d + STEP; w += STEP
    pts = [(w, hm) for w, hm in h.items() if hm <= 3800]
    with ThreadPoolExecutor(10) as ex:
        below = list(ex.map(brute, [(prof, w, hm - STEP) for w, hm in pts]))
        at = list(ex.map(brute, [(prof, w, hm) for w, hm in pts]))
    bad = [p for p, b in zip(pts, below) if b]
    unproved = [p for p, a in zip(pts, at) if not a]
    print(f"{prof}: {len(h)} larguras; falsos negativos {bad}; fronteiras sem arranjo da força bruta {unproved}; escada {sorted(h.items())}", flush=True)
