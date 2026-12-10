"""Rodada 1: (a) não-monótonos, (b) verificador, (c) k = 2 None e k = 4 cabe, (d) tempo por conjunto.
Uso: python report.py prefixo_k2 prefixo_k4 (lê <prefixo>_<conjunto>.json, gravados por sweep.py com 2 e com 4)."""
import json, statistics, sys
SETS = ["quarto_casal", "quarto_duplo", "quarto_solteiro", "sala_estar", "sala_jantar", "copa", "cozinha", "banheiro",
        "lavabo", "lavanderia"]
p2, p4 = sys.argv[1], sys.argv[2]
tot_nm, tot_bad, tot_gap, rows = 0, 0, [], []
for sid in SETS:
    a, b = json.load(open(f"{p2}_{sid}.json")), json.load(open(f"{p4}_{sid}.json"))
    groups = {}
    for key, v in a.items():
        _, prof, w, d = key.split("|"); groups.setdefault(prof, {})[int(w), int(d)] = v
    nm = [(prof, p) for prof, pts in groups.items() for p, v in pts.items()
          if v[0] != "cabe" and any(pts[q][0] == "cabe" for q in pts if q[0] <= p[0] and q[1] <= p[1])]
    bad = [(k, v[2]) for k, v in a.items() if v[0] == "cabe" and v[2]]
    gap = [k for k in a if a[k][0] != "cabe" and b[k][0] == "cabe"]
    extra = [k for k in a if a[k][0] == "cabe" and b[k][0] != "cabe"]
    kinds = [v[0] for v in a.values()]
    cnt = {k: kinds.count(k) for k in sorted(set(kinds))}
    t2 = [v[1] for v in a.values()]; t4 = [v[1] for v in b.values()]
    print(f"{sid}: {len(a)} pontos {cnt}; não-monótonos {len(nm)} {nm[:4]}; reprovados {len(bad)} {bad[:3]}; "
          f"k2 None e k4 cabe {len(gap)} {gap[:6]}; k2 cabe e k4 não {len(extra)} {extra[:4]}; "
          f"k2 média {statistics.mean(t2)*1000:.1f} ms máx {max(t2)*1000:.0f} ms; k4 média {statistics.mean(t4)*1000:.1f} ms máx {max(t4)*1000:.0f} ms; "
          f"orçamento k4: {sum(v[0] == 'orcamento' for v in b.values())}")
    tot_nm += len(nm); tot_bad += len(bad); tot_gap += gap
print(f"TOTAL não-monótonos {tot_nm}; reprovados {tot_bad}; k2 None e k4 cabe {len(tot_gap)} {tot_gap[:10]}")
