"""Tabelas do README a partir dos dados brutos desta pasta (base, s1, s1-repeat, s2, s3, seeds, s4, s5, s6, orient .jsonl).

Uso: python summary.py [PASTA] — imprime as tabelas em markdown.
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from collections.abc import Callable
from pathlib import Path

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent


def rows(name: str) -> list[dict]:
    path = folder / f"{name}.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8-sig").splitlines()] if path.exists() else []


def distinct(rs: list[dict], stem: Callable[[dict], str]) -> list[dict]:
    """Plantas dos protótipos sem repetição: configurações que deram a mesma planta (mesmo arquivo) contam uma vez."""
    seen, out = set(), []
    for r in rs:
        digest = hashlib.md5((folder / "plans" / r["request"] / f"{stem(r)}.json").read_bytes()).hexdigest()
        if digest not in seen:
            seen.add(digest)
            out.append(r)
    return out


# nota depois da melhor orientação (orient.py): é a que o gerador entregaria
oriented = {(r["request"], r["config"], r["batches"], r["seed"]): r["score"] for r in rows("orient")}


def o(r: dict) -> float:
    return oriented.get((r["request"], r["config"], r["batches"], r["seed"]), r["score"])


def vent(v: dict) -> str:
    return f"{v['two_facades']}/{v['rooms']}"


print("## Linha de base (gerador de hoje, K = 4)\n")
print("| Pedido | Total (s) | 1ª alternativa (s) | Notas |\n|---|---|---|---|")
for r in rows("base"):
    first = sum(c["wall"] for c in r["calls"][:2])
    print(f"| {r['request']} | {r['total']} | {first:.1f} | {', '.join(str(a['score']) for a in r['alts'])} |")

# a 1ª execução do largo da casa grande pode ter corrido junto com a suíte de outra conversa: vale a repetição
repeat = {(r["request"], r["config"]): r for r in rows("s1-repeat")}


def spike_rows(spike: str) -> list[dict]:
    return [repeat.get((r["request"], r["config"]), r) if spike == "s1" else r for r in rows(spike)]


for spike in ("s1", "s2", "s3"):
    print(f"\n## {spike.upper()}\n")
    print("| Pedido | Configuração | Situação | Tentativa | Total (s) | Resoluções | Nota | Orientada | Sem compactness | Forma "
          "| Caixa (m) | Interiores | Sem janela | Prolongada 2 fach. | Sala e quartos 2 fach. | Inválida |")
    print("|" + "---|" * 16)
    for r in spike_rows(spike):
        solves = " ".join(f"{c['status'][:3]} {c['wall']}" for c in r["calls"])
        if r["status"] != "ok":
            print(f"| {r['request']} | {r['config']} | {r['status']} | | {r['total']} | {solves} |" + " |" * 10)
            continue
        level = "todas" if r["attempt"][0] else "obrig."
        box = " x ".join(f"{v / 1000:.2f}" for v in r["box_mm"])
        print(f"| {r['request']} | {r['config']} | ok | {level}, {r['attempt'][2]} | {r['total']} | {solves} | {r['score']} | {o(r)} "
              f"| {r['score_no_compactness']} | {r['form']} | {box} | {', '.join(r['interior']) or '—'} "
              f"| {', '.join(r['no_window']) or '—'} | {vent(r['prolonged'])} | {vent(r['required'])} | {', '.join(r['invalid']) or '—'} |")

print("\n## S5 — plantas salvas\n")
s5_all = rows("s5")
s5 = [r for r in s5_all if r["set"] != "plans"]  # plans: as plantas dos protótipos, só no quadro do mínimo
spike_plans = distinct([r for r in s5_all if r["set"] == "plans" and r["plan"].endswith("-b9-s0")], lambda r: r["plan"])
print("| Conjunto | Pedido | Formas | Com cômodo interior | Cômodos interiores | Sem janela possível | Prolongada 2 fach. | Sala e quartos 2 fach. |")
print("|---|---|---|---|---|---|---|---|")
groups = defaultdict(list)
for r in s5:
    groups[r["set"], r["request"]].append(r)
for (s, req), rs in groups.items():
    forms = ", ".join(f"{k} {v}" for k, v in Counter(r["form"] for r in rs).items())
    interior = [i for r in rs for i in r["interior"]]
    print(f"| {s} | {req} | {forms} | {sum(bool(r['interior']) for r in rs)}/{len(rs)} | {', '.join(interior) or '—'} "
          f"| {sum(len(r['no_window']) for r in rs)} | {sum(r['prolonged']['two_facades'] for r in rs)}/{sum(r['prolonged']['rooms'] for r in rs)} "
          f"| {sum(r['required']['two_facades'] for r in rs)}/{sum(r['required']['rooms'] for r in rs)} |")

print("\n## S5 — quem ocupa os 4 cantos da caixa (hipótese da DEC-0180), nos 4 pedidos dos dois conjuntos\n")
print("| Conjunto | Plantas | Sala e quartos | Banheiro e lavabo | Outros |\n|---|---|---|---|---|")
for s in dict.fromkeys(r["set"] for r in s5):
    rs = [r for r in s5 if r["set"] == s and r["request"] != "one-bedroom"]
    kinds = Counter("sala e quartos" if t in ("sala", "quarto", "quarto_solteiro") else
                    "banheiro e lavabo" if t in ("banheiro", "lavabo") else t for r in rs for t in r["corners"])
    others = ", ".join(f"{k} {v}" for k, v in kinds.most_common() if k not in ("sala e quartos", "banheiro e lavabo"))
    print(f"| {s} | {len(rs)} | {kinds['sala e quartos']} | {kinds['banheiro e lavabo']} | {others} |")

print("\n## Ventilação cruzada por forma (cômodos com janela possível em 2 fachadas)\n")
print("Protótipos: semente 0, plantas distintas (configurações que deram a mesma planta contam uma vez).\n")
print("| Origem | Forma | Plantas | Prolongada | Opostas | Sala e quartos | Opostas |\n|---|---|---|---|---|---|---|")
by_form = defaultdict(list)
for r in s5:
    by_form[r["set"], r["form"]].append(r)
spike_ok = [r for spike in ("s1", "s2", "s3") for r in spike_rows(spike) if r["status"] == "ok"]
for r in distinct(spike_ok, lambda r: f"{r['config']}-b{r['batches']}-s{r['seed']}"):
    by_form[f"spikes ({r['request']})", r["form"]].append(r)
for (origin, form), rs in sorted(by_form.items()):
    p = [sum(r[k][f] for r in rs) for k in ("prolonged", "required") for f in ("two_facades", "rooms", "opposite")]
    print(f"| {origin} | {form} | {len(rs)} | {p[0]}/{p[1]} ({p[0] / p[1]:.0%}) | {p[2]} | {p[3]}/{p[4]} ({p[3] / p[4]:.0%}) | {p[5]} |")

print("\n## Mínimo proposto para um aviso: sala e ao menos um quarto com janela possível em 2 fachadas\n")
print("Protótipos: semente 0, plantas distintas.\n")
print("| Origem | Grupo | Plantas que cumprem |\n|---|---|---|")
for (s, req), rs in groups.items():
    print(f"| {s} | {req} | {sum(r['min_cross'] for r in rs)}/{len(rs)} |")
by_spike_form = defaultdict(list)
for r in spike_plans:
    by_spike_form[r["request"], r["form"]].append(r)
for (req, form), rs in sorted(by_spike_form.items()):
    print(f"| protótipos, semente 0 | {req}, {form} | {sum(r['min_cross'] for r in rs)}/{len(rs)} |")

print("\n## S6 — sonda de 2 lotes contra o orçamento completo (9 lotes)\n")
full = {(r["request"], r["config"]): r for s in ("s1", "s2", "s3") for r in spike_rows(s)}
print("Notas orientadas, como o gerador entregaria.\n")
print("| Pedido | Configuração | Sonda: nota | Completo: nota | Sonda (s) | Completo (s) |\n|---|---|---|---|---|---|")
pairs = defaultdict(list)
for r in rows("s6"):
    f = full.get((r["request"], r["config"]))
    if f is None:
        continue
    probe, final = (o(x) if "score" in x else x["status"] for x in (r, f))
    print(f"| {r['request']} | {r['config']} | {probe} | {final} | {r['total']} | {f['total']} |")
    if "score" in r and "score" in f:
        pairs[r["request"]].append((o(r), o(f), r["config"]))


def ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2
        i = j + 1
    return out


print()
for req, ps in pairs.items():
    a, b = ranks([p[0] for p in ps]), ranks([p[1] for p in ps])
    n = len(ps)
    ma, mb = sum(a) / n, sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    var = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    best_probe, best_full = max(ps)[2], max(ps, key=lambda p: p[1])[2]
    gap = sum(abs(p[0] - p[1]) for p in ps) / n
    # limiar de 0,10 da seção 7.2: famílias que a sonda descartaria e o orçamento completo mantém
    top_probe, top_full = max(p[0] for p in ps), max(p[1] for p in ps)
    lost = [f"{c} ({top_probe - a:.3f} abaixo na sonda, {top_full - b:.3f} no completo)"
            for a, b, c in ps if top_probe - a > 0.10 >= top_full - b]
    print(f"- {req}: {n} pares; Spearman {cov / var if var else float('nan'):.2f}; diferença média {gap:.3f}; "
          f"melhor pela sonda {best_probe}, pelo completo {best_full}; "
          f"a sonda descartaria pelo limiar de 0,10: {', '.join(lost) or 'nenhuma'}")

print("\n## Ruído de semente (S1 e S2): sementes 0, 1 e 2, orçamento completo, notas orientadas\n")
print("| Pedido | Configuração | Notas (s0, s1, s2) | Média | Tempo médio (s) | Sem janela | Formas |\n|---|---|---|---|---|---|---|")
by_cfg = defaultdict(list)
for r in [r for s in ("s1", "s2") for r in spike_rows(s)] + rows("seeds"):
    if r["config"] in ("comprido-6x6", "comprido-4x8", "L-fixo-6x6", "livre2-6x6"):
        by_cfg[r["request"], r["config"]].append(r)
for (req, cfg), rs in sorted(by_cfg.items()):
    rs.sort(key=lambda r: r["seed"])
    ok = [r for r in rs if r["status"] == "ok"]
    mean = sum(o(r) for r in ok) / len(ok) if ok else float("nan")
    print(f"| {req} | {cfg} | {', '.join(str(o(r)) if 'score' in r else r['status'] for r in rs)} | {mean:.3f} "
          f"| {sum(r['total'] for r in rs) / len(rs):.1f} | {sum(len(r['no_window']) for r in ok)} "
          f"| {', '.join(sorted(set(r['form'] for r in ok)))} |")

print("\n## S4 — implantação (tempo até o ótimo por esquema)\n")
print("| Grade (mm) | Configuração | Família | Esquema | Situação | 1ª solução (s) | Melhor achada (s) | Prova (s) | Objetivo "
      "| Assinatura |")
print("|" + "---|" * 10)
for r in rows("s4"):
    print(f"| {r['grid_mm']} | {r['config']} | {r['family']} | {r['scheme']} | {r['status']} | {r.get('first')} "
          f"| {r.get('best_found')} | {r['wall']} | {r.get('objective')} | {', '.join(r.get('signature', []))} |")
