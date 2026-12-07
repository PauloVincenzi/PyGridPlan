"""Estatística da trilha D5: áreas praticadas por cômodo, por recorte.

Lê raw-data/*.csv (menos os *-summary.csv), aplica as exclusões abaixo e grava
estatistica.csv e estatistica.md ao lado deste script. Só biblioteca padrão.

Uso: python -I estatistica.py [source_id ...]

Com source_ids, roda uma variante sem essas fontes e só imprime a tabela do
recorte "baixo · desde 2009" (não grava arquivos): teste de sensibilidade.

Regras (DEC da trilha D5; ver o relatório "Áreas por cômodo"):
- unidade de análise: o valor de um cômodo; cômodos repetidos na mesma planta
  (dois banheiros, dois quartos de solteiro) contam cada um;
- `room_type == "outro"` fica fora (rótulos mistos, como cozinha/lavanderia);
- exclusões: registros de conjunto (`-conjunto`), extremos citados só no texto
  de Reis e Lay (escolhidos pelos autores, enviesam as caudas) e a cópia
  "superior" das casas sobrepostas (planta igual à do térreo);
- padrão baixo dividido em "desde 2009" (ano >= 2009 ou faixa do MCMV
  declarada; é a era do MCMV, mas inclui um CDHU de 2011) e "antes de 2009";
- percentis pelo método linear (tipo 7 de Hyndman e Fan) só com n >= 10;
- intervalo de 95 % do P10 e da mediana por bootstrap por unidade (reamostra
  plantas, não cômodos), 2000 réplicas, semente fixa por recorte × tipo
  (SEED|recorte|tipo); só com >= 10 plantas.
"""

import csv
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
RAW = HERE / "raw-data"
MIN_N = 10
REPS = 2000
SEED = 20261206


def excluded(r):
    if r["room_type"] == "outro":
        return "outro"
    if r["unit_id"].endswith("-conjunto"):
        return "conjunto"
    if r["source_id"] == "reis-lay-2002" and "Mobiliário das peças" in r["locator"]:
        return "extremo do texto"
    if "sobreposta-superior" in r["unit_id"]:
        return "cópia da sobreposta"
    return None


def period(r):
    year = int(r["year"]) if r["year"].strip().isdigit() else None
    if re.search(r"faixa-?\d", r["unit_id"].lower()) or (year is not None and year >= 2009):
        return "desde 2009"
    if year is not None:
        return "antes de 2009"
    return "sem ano"


def strata(r):
    """Recortes a que o registro pertence (um registro entra em vários)."""
    src, h, s = r["source_id"], r["housing"], r["standard"]
    out = []
    if s == "baixo":
        p = period(r)
        out += [f"baixo · {h} · {p}", f"baixo · {p}", "baixo · todos"]
    elif src == "oliveira-2014-ufc":
        out.append("apartamento · mercado · praia (Aquiraz-CE)")
    elif h == "apartamento":
        out.append("apartamento · mercado · urbano")
    elif src == "construindocasas-projetopronto":
        out += [f"casa · catálogo · {s}", "casa · catálogo · todos"]
    else:
        out.append(f"{h} · {src} (ponto isolado)")
    return out


def quantile(xs, q):
    xs = sorted(xs)
    pos = (len(xs) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def bootstrap(units, q, rng):
    """IC 95 % do quantil q reamostrando plantas (cada uma com seus valores)."""
    keys = list(units)
    est = []
    for _ in range(REPS):
        vals = [v for k in rng.choices(keys, k=len(keys)) for v in units[k]]
        est.append(quantile(vals, q))
    return quantile(est, 0.025), quantile(est, 0.975)


def main(skip=()):
    rows, dropped = [], defaultdict(int)
    for f in sorted(RAW.glob("*.csv")):
        if f.stem.endswith("summary"):
            continue
        with f.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                why = "variante" if r["source_id"] in skip else excluded(r)
                if why:
                    dropped[why] += 1
                else:
                    rows.append(r)

    groups = defaultdict(lambda: defaultdict(list))  # (recorte, tipo) -> unidade -> valores
    for r in rows:
        unit = f'{r["source_id"]}|{r["unit_id"]}'
        for st in strata(r):
            groups[(st, r["room_type"])][unit].append(float(r["area_m2"]))

    out = []
    for (st, rt), units in sorted(groups.items()):
        vals = [v for vs in units.values() for v in vs]
        n = len(vals)
        rec = {
            "recorte": st, "room_type": rt, "n": n, "plantas": len(units),
            "fontes": len({u.split("|")[0] for u in units}),
            "min": min(vals), "max": max(vals),
            "media": statistics.fmean(vals),
            "dp": statistics.stdev(vals) if n > 1 else None,
            "p10": None, "p10_ic_inf": None, "p10_ic_sup": None,
            "mediana": statistics.median(vals),
            "mediana_ic_inf": None, "mediana_ic_sup": None, "p90": None,
        }
        if n >= MIN_N:
            rec["p10"], rec["p90"] = quantile(vals, 0.10), quantile(vals, 0.90)
            if len(units) >= MIN_N:
                # um gerador por recorte × tipo: o IC não depende da ordem nem dos outros recortes
                rng = random.Random(f"{SEED}|{st}|{rt}")
                rec["p10_ic_inf"], rec["p10_ic_sup"] = bootstrap(units, 0.10, rng)
                rec["mediana_ic_inf"], rec["mediana_ic_sup"] = bootstrap(units, 0.50, rng)
        out.append(rec)

    if skip:
        print(f"variante sem {', '.join(skip)}: {len(rows)} registros")
        for rec in out:
            if rec["recorte"] == "baixo · desde 2009":
                print(rec["room_type"], rec["n"], rec["plantas"], rec["fontes"],
                      *(f"{rec[k]:.2f}" if rec[k] is not None else "—"
                        for k in ("min", "p10", "p10_ic_inf", "p10_ic_sup", "mediana",
                                  "mediana_ic_inf", "mediana_ic_sup", "p90", "max")))
        return

    fields = list(out[0])
    with (HERE / "estatistica.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for rec in out:
            w.writerow({k: (f"{v:.2f}" if isinstance(v, float) else ("" if v is None else v))
                        for k, v in rec.items()})

    def fmt(v):
        return "—" if v is None else f"{v:.2f}".replace(".", ",")

    def ic(a, b):
        return "—" if a is None else f"{fmt(a)}–{fmt(b)}"

    lines = [
        "# Estatística por recorte (gerada por estatistica.py; não editar à mão)",
        "",
        f"Registros usados: {len(rows)}. Excluídos: "
        + ", ".join(f"{k} {v}" for k, v in sorted(dropped.items())) + ".",
        f"Percentis só com n ≥ {MIN_N}; IC 95 % por bootstrap por planta ({REPS} réplicas, "
        f"semente {SEED}), só com ≥ {MIN_N} plantas. Áreas em m².",
        "",
    ]
    for st in sorted({rec["recorte"] for rec in out}):
        lines += [f"## {st}", "",
                  "| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | média | dp | P90 | máx |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for rec in (r for r in out if r["recorte"] == st):
            lines.append(
                f'| {rec["room_type"]} | {rec["n"]} | {rec["plantas"]} | {rec["fontes"]} | {fmt(rec["min"])} '
                f'| {fmt(rec["p10"])} | {ic(rec["p10_ic_inf"], rec["p10_ic_sup"])} | {fmt(rec["mediana"])} '
                f'| {ic(rec["mediana_ic_inf"], rec["mediana_ic_sup"])} | {fmt(rec["media"])} | {fmt(rec["dp"])} '
                f'| {fmt(rec["p90"])} | {fmt(rec["max"])} |')
        lines.append("")
    (HERE / "estatistica.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(rows)} registros, {len(out)} linhas; excluídos: {dict(dropped)}")


if __name__ == "__main__":
    main(tuple(sys.argv[1:]))
