"""Página HTML autocontida para comparar as alternativas geradas."""

from collections.abc import Mapping
from html import escape
from pathlib import Path
from types import MappingProxyType

from pygridplan.export.svg import CATEGORY_STYLE, plan_to_svg
from pygridplan.generators.cpsat import Alternative
from pygridplan.model.catalog import Catalog
from pygridplan.model.plan import Plan
from pygridplan.model.walls import useful_dims_mm
from pygridplan.validation.furniture import meters, square_meters

LABELS = {
    "relations": "Relações", "area_fit": "Áreas", "compactness": "Compacidade",
    "circulation": "Circulação", "solar": "Sol (norte)", "wet_grouping": "Áreas molhadas",
    "alignment": "Alinhamento", "zoning": "Zoneamento", "ventilation": "Janelas", "entry": "Entrada", "social_bath": "Banheiro social",
}
STYLE = """
body{margin:0;background:#121211;color:#ecebe6;font:14px/1.5 system-ui,sans-serif;padding:24px}
h1{font-size:20px;margin:0 0 16px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.alt{background:#1c1c1a;border:1px solid #2f2f2a;border-radius:8px;padding:12px}
.alt h2{font-size:16px;margin:0 0 8px}.alt h3{font-size:13px;margin:10px 0 4px}.alt h2 b{color:#d97757}svg{width:100%;height:420px;background:#121211}
table{width:100%;border-collapse:collapse;margin-top:8px;font-size:13px}td{padding:2px 4px;border-top:1px solid #2f2f2a}
.legend span{margin-right:16px}.legend i{display:inline-block;width:12px;height:12px;margin-right:6px;border-radius:2px;vertical-align:-1px}
td.v{text-align:right;font-family:ui-monospace,monospace}.warn{color:#d98a7a;font-size:12px}
"""


def _fmt(v: float) -> str:
    return f"{v:.2f}".replace(".", ",")


def _size(w: int, d: int) -> str:
    return f"{meters(w)} × {meters(d)} m"


def _minimum(side: int, area: int) -> str:
    """A célula compacta do mínimo: "2,45 m · 8,35 m²" (o cabeçalho diz que é o lado e a área). O espaço antes da
    unidade é inseparável: no cartão estreito, a célula quebra só no "·"."""
    return f"{meters(side)}\u00a0m · {square_meters(area)}\u00a0m²"


def _furniture_table(alt: Alternative, minimums: Mapping[str, tuple[int, int]]) -> str:
    plan: Plan = alt.plan
    placed = {p.room_id for p in plan.furniture}
    no_fit = {rid for w in alt.warnings if w.code == "furniture_no_fit" for rid in w.room_ids}
    rows = ""
    for room in plan.rooms:
        if room.id not in minimums and room.id not in no_fit:  # sem mínimo: o conjunto não cabe em cômodo nenhum
            continue
        status = "cabe" if room.id in placed else "não cabe" if room.id in no_fit else "—"
        least = _minimum(*minimums[room.id]) if room.id in minimums else "—"
        rows += (f"<tr><td>{escape(room.id)}</td><td>{status}</td><td class='v'>{least}</td>"
                 f"<td class='v'>{_size(*useful_dims_mm(room, plan))}</td></tr>")
    if not rows:
        return ""
    return ("<h3>Mobiliário</h3><table class='furniture'><tr><th align='left'>Cômodo</th><th align='left'>Mobiliário</th><th align='right'>Mínimo (lado · área)</th><th align='right'>Útil</th></tr>"
            f"{rows}</table>")


def write_report(alternatives: list[Alternative], catalog: Catalog, path: Path, furniture_label: str = "",
                 minimums: Mapping[str, tuple[int, int]] = MappingProxyType({}),
                 item_names: Mapping[str, str] = MappingProxyType({})) -> None:
    cards = []
    for n, alt in enumerate(alternatives, 1):
        rows = "".join(
            f"<tr><td>{LABELS.get(c.name, c.name)}</td><td class='v'>{_fmt(c.value)}</td>"
            f"<td class='v'>peso {_fmt(c.weight)}</td></tr>"
            for c in alt.score.criteria
        )
        warns = "".join(f"<div class='warn'>⚠ {escape(w.message)}</div>" for w in alt.warnings)
        furniture = _furniture_table(alt, minimums) if minimums else ""
        cards.append(
            f"<section class='alt'><h2>Alternativa {n} — nota <b>{_fmt(alt.score.total)}</b></h2>"
            f"{plan_to_svg(alt.plan, catalog, item_names=item_names)}<table>{rows}</table>{furniture}{warns}</section>"
        )
    legend = "".join(f"<span><i style='background:{c}'></i>{label}</span>" for c, _, label in CATEGORY_STYLE.values())
    profile = f"<p>Perfil de mobiliário: {escape(furniture_label)}</p>" if furniture_label else ""
    html = (
        "<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        f"<title>PyGridPlan — alternativas</title><style>{STYLE}</style></head><body>"
        f"<h1>PyGridPlan — {len(alternatives)} alternativas</h1>{profile}<p class='legend'>{legend}</p>"
        f"<div class='grid'>{''.join(cards)}</div></body></html>"
    )
    Path(path).write_text(html, encoding="utf-8")
