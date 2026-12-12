"""SVG autocontido de uma planta (frente do terreno embaixo, como no DXF).

A vista é recortada na casa, e o lote inteiro aparece reduzido num quadro ao lado ou embaixo (pendência da DEC-0203).
Os rótulos dos cômodos procuram um lugar livre dentro do cômodo: sem cobrir outro rótulo nem um móvel.
"""

from collections.abc import Iterator, Mapping, Sequence
from html import escape
from types import MappingProxyType
from typing import NamedTuple

from pygridplan.model.catalog import Catalog
from pygridplan.model.plan import Plan
from pygridplan.model.site_defaults import SiteDefaults, load_site_defaults
from pygridplan.model.walls import useful_area_mm2, useful_bounds
from pygridplan.scoring.score import bounding_box
from pygridplan.validation.furniture import square_meters

# fonte única das 4 categorias de cor (design 20.1, item 7): (cor SVG, cor ACI do DXF, rótulo)
CATEGORY_STYLE = {
    "dry": ("#d97757", 30, "Interna seca"),
    "wet": ("#5fa8d3", 150, "Interna molhada"),
    "built": ("#8a8a80", 8, "Externa construída"),
    "green": ("#6fae7a", 3, "Externa verde"),
}
FENCE_FILL = "#5c5c55"
ITEM_FILL = "#ecebe6"  # móveis e zonas de uso: claros sobre o cômodo colorido
VIEW_MARGIN = (800, 0.08)  # margem da vista em volta da casa: o maior entre 800 mm e 8 % do maior lado dela
FONT_DIVISOR = 30  # fonte dos rótulos = maior lado da vista / 30
CHAR_EM, LINE_EM = 0.55, 1.2  # largura de um caractere (no máximo 0,52 medido na Segoe UI) e altura da linha, em em
LABEL_SCALES = (1.0, 0.8, 0.65, 0.5)  # tamanhos que o rótulo tenta, antes de girar
INSET_SIDE = 0.38  # lado maior da miniatura do lote, em frações do maior lado da vista
CARD_ASPECT = 300 / 420  # largura / altura do desenho no cartão do relatório (svg com 420 px de altura)

Box = tuple[float, float, float, float]  # (x1, y1, x2, y2) em mm, y para cima


class Label(NamedTuple):
    room_id: str
    lines: tuple[str, ...]
    x: float  # centro, em mm (y para cima)
    y: float
    font: float
    rotated: bool  # girado 90° (lê-se de baixo para cima)
    box: Box


def house_view(plan: Plan) -> Box:
    """O recorte da vista: a casa com uma margem; sem cômodos, o lote inteiro."""
    if not plan.rooms:
        return 0, 0, plan.site.width_mm, plan.site.depth_mm
    house = bounding_box(plan)
    m = max(VIEW_MARGIN[0], VIEW_MARGIN[1] * max(house.w, house.h))
    return house.x - m, house.y - m, house.x2 + m, house.y2 + m


def _overlaps(a: Box, b: Box) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _positions(bounds: Box, w: float, h: float, step: float) -> Iterator[tuple[float, float]]:
    """Centros de uma caixa w × h que cabe em `bounds`, numa grade de passo `step`, do centro para fora."""
    x1, y1, x2, y2 = bounds
    if x2 - x1 < w or y2 - y1 < h:
        return
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = int((x2 - x1 - w) / 2 // step), int((y2 - y1 - h) / 2 // step)
    offsets = sorted(((i, j) for i in range(-nx, nx + 1) for j in range(-ny, ny + 1)), key=lambda o: o[0] ** 2 + o[1] ** 2)
    for i, j in offsets:
        yield cx + i * step, cy + j * step


def _layouts(name: str, area: str) -> list[tuple[str, ...]]:
    """As formas do rótulo, da preferida à última: nome e área em duas linhas; tudo numa linha só; o nome quebrado em
    duas linhas (nomes longos, como "Área de serviço / lavanderia")."""
    words = name.split()
    layouts = [(name, area), (f"{name} {area}",)]
    if len(words) > 1:
        k = min(range(1, len(words)), key=lambda i: max(len(" ".join(words[:i])), len(" ".join(words[i:]))))
        layouts.append((" ".join(words[:k]), " ".join(words[k:]), area))
    return layouts


def _place(room_id: str, layouts: Sequence[tuple[str, ...]], bounds: Box, font: float,
           blocked: Sequence[Box]) -> Label | None:
    """O primeiro lugar livre em `bounds`: deitado antes de girado; na ordem de `layouts`; maior antes de menor."""
    for rotated in (False, True):
        for lines in layouts:
            for scale in LABEL_SCALES:
                f = font * scale
                w, h = max(len(t) for t in lines) * CHAR_EM * f, len(lines) * LINE_EM * f
                if rotated:
                    w, h = h, w
                for x, y in _positions(bounds, w, h, f / 2):
                    box = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
                    if not any(_overlaps(box, b) for b in blocked):
                        return Label(room_id, tuple(lines), x, y, f, rotated, box)
    return None


def place_labels(plan: Plan, catalog: Catalog, font: float) -> list[Label]:
    """Um rótulo por cômodo (nome e área útil), na ordem dos cômodos; os menores escolhem lugar primeiro. Recursos, em
    ordem, quando não há lugar livre: só a área (a cor e os móveis dizem o cômodo); cobrir um móvel; por último, o
    centro do cômodo."""
    bodies = [(p.rect.x, p.rect.y, p.rect.x2, p.rect.y2) for p in plan.furniture]
    placed: dict[str, Label] = {}
    for room in sorted(plan.rooms, key=lambda r: useful_area_mm2(r, plan)):
        name = catalog.get(room.type).name
        area = f"{square_meters(useful_area_mm2(room, plan))} m²"
        x1, y1, x2, y2 = useful_bounds(room, plan)
        bounds = (float(x1), float(y1), float(x2), float(y2))
        others = [lab.box for lab in placed.values()]
        tries = ((_layouts(name, area), bodies + others), ([(area,)], bodies + others),
                 (_layouts(name, area), others), ([(area,)], others))
        label = next((lab for layouts, blocked in tries if (lab := _place(room.id, layouts, bounds, font, blocked))),
                     None)
        if label is None:
            f = font * LABEL_SCALES[-1]
            x, y = (x1 + x2) / 2, (y1 + y2) / 2
            w, h = len(area) * CHAR_EM * f, LINE_EM * f
            label = Label(room.id, (area,), x, y, f, False, (x - w / 2, y - h / 2, x + w / 2, y + h / 2))
        placed[room.id] = label
    return [placed[r.id] for r in plan.rooms]


def _label_svg(label: Label, y: float) -> str:
    """O `<text>` do rótulo; `y` é o centro já no eixo do SVG."""
    f, x = label.font, label.x
    top = y - len(label.lines) * LINE_EM * f / 2
    spans = "".join(f'<tspan x="{x:g}" y="{top + f * (0.95 + LINE_EM * i):g}">{escape(t)}</tspan>'
                    for i, t in enumerate(label.lines))
    turn = f' transform="rotate(-90 {x:g} {y:g})"' if label.rotated else ""
    return (f'<text font-size="{f:g}" fill="#ecebe6" text-anchor="middle" font-family="system-ui, sans-serif"{turn}>'
            f'{spans}</text>')


def _lot(plan: Plan, fence: int, d: int) -> list[str]:
    w = plan.site.width_mm
    return [
        f'<rect x="0" y="0" width="{w}" height="{d}" fill="{FENCE_FILL}"/>',  # muro: faixa entre os dois retângulos
        f'<rect x="{fence}" y="{fence}" width="{w - 2 * fence}" height="{d - 2 * fence}" '
        f'fill="{CATEGORY_STYLE["green"][0]}" fill-opacity="0.25"/>',
    ]


def plan_to_svg(plan: Plan, catalog: Catalog, defaults: SiteDefaults | None = None,
                item_names: Mapping[str, str] = MappingProxyType({})) -> str:
    fence = (defaults or load_site_defaults()).fence_thickness_mm
    W, d = plan.site.width_mm, plan.site.depth_mm
    vx1, vy1, vx2, vy2 = house_view(plan)
    vw, vh = vx2 - vx1, vy2 - vy1
    font = max(vw, vh) / FONT_DIVISOR

    def y(v: float) -> float:  # inverte o eixo y: frente (y = 0) embaixo
        return d - v

    parts = _lot(plan, fence, d)
    # Ordem de desenho (conferência visual do M1.2): preenchimentos, folgas, móveis, paredes e rótulos. As folgas só
    # ajudam a leitura: finas, claras e por baixo de tudo o que não é piso.
    walls, rooms = [], []
    for room in plan.rooms:
        r, kind = room.rect, catalog.get(room.type)
        box = f'<rect x="{r.x}" y="{y(r.y2)}" width="{r.w}" height="{r.h}"'
        color = CATEGORY_STYLE[kind.category][0]
        parts.append(f'{box} fill="{color}" fill-opacity="0.55"/>')
        walls.append(f'{box} fill="none" stroke="#ecebe6" stroke-width="{font / 6:g}"/>')
        rooms.append(f'{box} fill="{color}"/>')
    for placed in plan.furniture:
        for z in placed.zones:  # zonas de uso (vão livre): traço fino, curto e translúcido, sem preenchimento
            parts.append(
                f'<rect x="{z.x}" y="{y(z.y2)}" width="{z.w}" height="{z.h}" fill="none" stroke="{ITEM_FILL}" '
                f'stroke-width="{font / 24:g}" stroke-opacity="0.4" stroke-dasharray="{font / 6:g} {font / 6:g}"/>'
            )
    for placed in plan.furniture:
        r = placed.rect
        parts.append(
            f'<rect x="{r.x}" y="{y(r.y2)}" width="{r.w}" height="{r.h}" fill="{ITEM_FILL}" fill-opacity="0.35" '
            f'stroke="{ITEM_FILL}" stroke-width="{font / 12:g}"><title>{escape(item_names.get(placed.item, placed.item))}'
            f'</title></rect>'
        )
    parts += walls + [_label_svg(lab, y(lab.y)) for lab in place_labels(plan, catalog, font)]

    # miniatura do lote, ao lado ou embaixo da vista: o lado que deixa o desenho maior no cartão
    scale = INSET_SIDE * max(vw, vh) / max(W, d)
    iw, ih, gap = W * scale, d * scale, font
    caption = f"lote {W / 1000:g} × {d / 1000:g} m".replace(".", ",")
    column, cap_h = max(iw, len(caption) * CHAR_EM * font * 0.8), 1.6 * font  # largura e altura do quadro com legenda
    right = (vw + gap + column, max(vh, ih + cap_h))
    below = (max(vw, column), vh + gap + ih + cap_h)
    tw, th = max((right, below), key=lambda s: min(CARD_ASPECT / s[0], 1 / s[1]))
    cx, iy = (vw + gap + column / 2, 0.0) if (tw, th) == right else (below[0] / 2, vh + gap)  # centro do quadro em x; topo
    ix = cx - iw / 2
    inset = (f'<g class="lot-inset" transform="translate({ix:g} {iy:g}) scale({scale:g})">'
             + "".join(_lot(plan, fence, d) + rooms)
             + f'<rect x="0" y="0" width="{W}" height="{d}" fill="none" stroke="#ecebe6" '
             f'stroke-width="{font / 8 / scale:g}"/></g>'
             f'<text x="{cx:g}" y="{iy + ih + 1.2 * font:g}" font-size="{0.8 * font:g}" fill="#ecebe6" '
             f'text-anchor="middle" font-family="system-ui, sans-serif">{caption}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {tw:g} {th:g}" preserveAspectRatio="xMidYMid meet">'
            f'<svg x="0" y="0" width="{vw:g}" height="{vh:g}" viewBox="{vx1:g} {y(vy2):g} {vw:g} {vh:g}">'
            + "".join(parts) + "</svg>" + inset + "</svg>")
