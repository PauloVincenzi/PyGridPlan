"""Folha com as plantas dos spikes S1 a S3 (orçamento completo) e os esquemas do S4, para conferência visual.

Uso: PYTHONPATH=<src>;<esta pasta> python sheet.py plans plantas.html s1.jsonl s2.jsonl s3.jsonl s4.jsonl
"""
import json
import sys
from html import escape
from pathlib import Path

from pygridplan.export.svg import plan_to_svg
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import load_plan

COLORS = dict(house="#d97757", edicula="#d97757", oficina="#8a8a80", piscina="#5fa8d3", horta="#6fae7a", quintal="#6fae7a")


def siting_svg(rects: dict) -> str:
    """Esquema do S4 (lote de 15 x 30 m, frente embaixo), em metros."""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 17 32"><rect x="0" y="0" width="15" height="30" '
             'fill="none" stroke="#ecebe6" stroke-width="0.08"/>']
    for name, (x, y, w, h) in rects.items():
        opacity = 0.25 if name == "quintal" else 0.7
        parts.append(f'<rect x="{x}" y="{30 - y - h}" width="{w}" height="{h}" fill="{COLORS[name]}" '
                     f'fill-opacity="{opacity}" stroke="#ecebe6" stroke-width="0.05"/>'
                     f'<text x="{x + w / 2}" y="{30 - y - h / 2}" font-size="0.7" fill="#ecebe6" '
                     f'text-anchor="middle">{name}</text>')
    return "".join(parts) + "</svg>"


plans, out = Path(sys.argv[1]), Path(sys.argv[2])
catalog = load_catalog()
cards = []
for row in (json.loads(line) for f in sys.argv[3:] for line in Path(f).read_text(encoding="utf-8").splitlines()):
    if "family" in row:  # esquema do S4
        if row.get("config") == "rep" and row.get("grid_mm") == 100 and "rects_m" in row:
            caption = f"S4 · {row['family']} · esquema {row['scheme']} · {', '.join(row['signature'])}"
            cards.append(f"<figure><div>{siting_svg(row['rects_m'])}</div><figcaption>{escape(caption)}</figcaption></figure>")
        continue
    if row["status"] != "ok":
        continue
    path = plans / row["request"] / f"{row['config']}-b{row['batches']}-s{row['seed']}.json"
    v, r = row["prolonged"], row["required"]
    caption = (f"{row['request']} · {row['config']} · {row['form']} · nota {row['score']} · "
               f"prolongada 2 fach. {v['two_facades']}/{v['rooms']} · sala e quartos {r['two_facades']}/{r['rooms']}")
    cards.append(f"<figure><div>{plan_to_svg(load_plan(path), catalog)}</div><figcaption>{escape(caption)}</figcaption></figure>")
out.write_text("<!DOCTYPE html><meta charset='utf-8'><title>Spikes do M1.3 — plantas</title><style>"
               "body{font-family:system-ui;background:#1f1e1d;color:#ecebe6;display:grid;"
               "grid-template-columns:repeat(4,1fr);gap:12px;margin:12px}figure{margin:0}"
               "div{height:420px}svg{width:100%;height:100%}figcaption{font-size:12px}</style>"
               + "".join(cards), encoding="utf-8")
