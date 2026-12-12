"""Exportação da planta para DXF (mm, layers do MVP)."""

from collections.abc import Mapping
from pathlib import Path
from types import MappingProxyType

from ezdxf import units
from ezdxf.enums import MTextEntityAlignment, TextEntityAlignment
from ezdxf.filemanagement import new as new_drawing

from pygridplan.model.catalog import Catalog
from pygridplan.export.svg import CATEGORY_STYLE
from pygridplan.model.plan import PlacedItem, Plan
from pygridplan.model.site_defaults import SiteDefaults, load_site_defaults
from pygridplan.model.walls import Wall, derive_walls, useful_area_mm2, useful_bounds, useful_dims_mm
from pygridplan.validation.furniture import square_meters

LAYERS = (
    "A-TERRENO", "A-MURO", "A-EIXOS", "A-PAREDES-EXT", "A-PAREDES-INT", "A-PORTAS", "A-JANELAS",
    "A-MOBILIARIO", "A-MOBILIARIO-FOLGAS", "A-COTAS", "A-TEXTOS", "A-AREAS", "A-AVISOS",
)
LAYER_COLORS = {"A-MURO": 8, "A-EIXOS": 1, "A-PAREDES-INT": 8, "A-AREAS": 9}  # ACI: vermelho, cinza, cinza claro; demais 7
AXIS_LINETYPE = "CENTER"
LTSCALE = 50  # traço-ponto legível em desenho em mm
DIM_OFFSET_MM = 1000
DIM_STYLE = {"dimtxt": 250, "dimasz": 200, "dimexe": 100, "dimexo": 100}
BYLAYER = 256
CLEARANCE_COLOR = 8
CLEARANCE_LINETYPE = "DASHED"
ITEM_TEXT_HEIGHT_MM = 100
NOTE_OFFSET_MM = 300  # a nota fica abaixo do rótulo do cômodo (altura 200)


def _box(x1: float, y1: float, x2: float, y2: float) -> list[tuple[float, float]]:
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def _end_extension(w: Wall, x: int, y: int, walls: list[Wall]) -> float:
    """Meia espessura da parede perpendicular mais grossa que passa pela ponta (x, y):
    estender a faixa até ali fecha quinas e encontros em T."""
    horizontal = w.y1 == w.y2
    halves = [
        o.thickness_mm / 2
        for o in walls
        if (o.y1 == o.y2) != horizontal
        and (o.x1 == x and o.y1 <= y <= o.y2 if horizontal else o.y1 == y and o.x1 <= x <= o.x2)
    ]
    return max(halves, default=0)


def _wall_band(w: Wall, walls: list[Wall]) -> list[tuple[float, float]]:
    """Faixa de largura `thickness_mm` centrada no eixo, estendida nas pontas."""
    h = w.thickness_mm / 2
    a = _end_extension(w, w.x1, w.y1, walls)
    b = _end_extension(w, w.x2, w.y2, walls)
    if w.y1 == w.y2:
        return _box(w.x1 - a, w.y1 - h, w.x2 + b, w.y1 + h)
    return _box(w.x1 - h, w.y1 - a, w.x1 + h, w.y2 + b)


def _block_size(placed: PlacedItem) -> tuple[int, int]:
    """(largura ao longo do fundo, profundidade) do móvel sem giro."""
    r = placed.rect
    return (r.w, r.h) if placed.rotation % 180 == 0 else (r.h, r.w)


def _insert_point(placed: PlacedItem) -> tuple[int, int]:
    """Ponto de inserção do bloco (canto 0,0), tal que o contorno girado coincide com `rect`."""
    r = placed.rect
    return {0: (r.x, r.y), 90: (r.x2, r.y), 180: (r.x2, r.y2), 270: (r.x, r.y2)}[placed.rotation]


def export_dxf(plan: Plan, path: Path, catalog: Catalog, defaults: SiteDefaults | None = None,
               item_names: Mapping[str, str] = MappingProxyType({}), notes: Mapping[str, str] = MappingProxyType({})) -> None:
    doc = new_drawing("R2010", setup=["linetypes"])
    doc.units = units.MM
    doc.header["$LTSCALE"] = LTSCALE
    doc.styles.get("Standard").dxf.font = "arial.ttf"  # SHX padrão (txt) não tem "²" nem acentos
    for name in LAYERS:
        doc.layers.add(name, color=LAYER_COLORS.get(name, 7))
    doc.layers.get("A-EIXOS").dxf.linetype = AXIS_LINETYPE
    clearances = doc.layers.get("A-MOBILIARIO-FOLGAS")
    clearances.color, clearances.dxf.linetype, clearances.dxf.plot = CLEARANCE_COLOR, CLEARANCE_LINETYPE, 0
    msp = doc.modelspace()
    width, depth = plan.site.width_mm, plan.site.depth_mm

    msp.add_lwpolyline(_box(0, 0, width, depth), close=True, dxfattribs={"layer": "A-TERRENO"})
    t = (defaults or load_site_defaults()).fence_thickness_mm  # muro por dentro da divisa, em 4 faixas
    for band in (_box(0, 0, width, t), _box(0, depth - t, width, depth),
                 _box(0, t, t, depth - t), _box(width - t, t, width, depth - t)):
        msp.add_hatch(color=BYLAYER, dxfattribs={"layer": "A-MURO"}).paths.add_polyline_path(band, is_closed=True)
    walls = derive_walls(plan)
    for w in walls:
        layer = "A-PAREDES-EXT" if w.kind == "ext" else "A-PAREDES-INT"
        hatch = msp.add_hatch(color=BYLAYER, dxfattribs={"layer": layer})
        hatch.paths.add_polyline_path(_wall_band(w, walls), is_closed=True)
        msp.add_line((w.x1, w.y1), (w.x2, w.y2), dxfattribs={"layer": "A-EIXOS"})
    for room in plan.rooms:
        r = room.rect
        msp.add_lwpolyline(_box(*useful_bounds(room, plan)), close=True,
                           dxfattribs={"layer": "A-AREAS", "color": CATEGORY_STYLE[catalog.get(room.type).category][1]})
        area = square_meters(useful_area_mm2(room, plan))
        text = msp.add_text(f"{catalog.get(room.type).name} {area} m²", height=200,
                            dxfattribs={"layer": "A-TEXTOS"})
        text.set_placement((r.x + r.w / 2, r.y + r.h / 2), align=TextEntityAlignment.MIDDLE_CENTER)
        if room.id in notes:  # em várias linhas, na largura útil do cômodo
            note = msp.add_mtext(notes[room.id], dxfattribs={"layer": "A-AVISOS", "char_height": 200,
                                                              "width": useful_dims_mm(room, plan)[0]})
            note.set_location((r.x + r.w / 2, r.y + r.h / 2 - NOTE_OFFSET_MM),
                              attachment_point=MTextEntityAlignment.TOP_CENTER)

    for placed in plan.furniture:
        for z in placed.zones:
            msp.add_lwpolyline(_box(z.x, z.y, z.x2, z.y2), close=True, dxfattribs={"layer": "A-MOBILIARIO-FOLGAS"})
        w, d = _block_size(placed)
        name = f"MOB-{placed.item}-{w}x{d}"
        if name not in doc.blocks:
            doc.blocks.new(name).add_lwpolyline(_box(0, 0, w, d), close=True, dxfattribs={"layer": "A-MOBILIARIO"})
        msp.add_blockref(name, _insert_point(placed),
                         dxfattribs={"layer": "A-MOBILIARIO", "rotation": placed.rotation})
        # o nome fica fora do bloco, para não girar com ele (de cabeça para baixo a 180°): deitado, ou de pé no móvel
        # mais alto que largo
        r = placed.rect
        label = msp.add_text(item_names.get(placed.item, placed.item), height=ITEM_TEXT_HEIGHT_MM,
                             dxfattribs={"layer": "A-MOBILIARIO", "rotation": 0 if r.w >= r.h else 90})
        label.set_placement((r.x + r.w / 2, r.y + r.h / 2), align=TextEntityAlignment.MIDDLE_CENTER)

    cotas = {"layer": "A-COTAS"}
    msp.add_linear_dim(base=(0, -DIM_OFFSET_MM), p1=(0, 0), p2=(width, 0), angle=0,
                       override=DIM_STYLE, dxfattribs=cotas).render()
    msp.add_linear_dim(base=(-DIM_OFFSET_MM, 0), p1=(0, 0), p2=(0, depth), angle=90,
                       override=DIM_STYLE, dxfattribs=cotas).render()
    doc.saveas(path)
