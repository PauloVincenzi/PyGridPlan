import ezdxf
import pytest

from conftest import BASIC_HOUSE
from pygridplan.__main__ import main
from pygridplan.export.dxf import LAYERS, export_dxf
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import Plan, Site


@pytest.fixture
def doc(basic_house, tmp_path):
    path = tmp_path / "p.dxf"
    export_dxf(basic_house, path, load_catalog())
    return ezdxf.readfile(path)


def test_all_layers_exist(doc):
    assert all(name in doc.layers for name in LAYERS)


def test_units_are_mm(doc):
    assert doc.header["$INSUNITS"] == 4


def test_lot_outline(doc):
    lots = doc.modelspace().query("LWPOLYLINE[layer=='A-TERRENO']")
    assert len(lots) == 1
    assert lots[0].closed
    assert [(p[0], p[1]) for p in lots[0].get_points()] == [(0, 0), (10000, 0), (10000, 25000), (0, 25000)]


def _hatch_boxes(doc, layer):
    """Caixas (xmin, ymin, xmax, ymax) das hachuras de um layer."""
    boxes = []
    for h in doc.modelspace().query(f"HATCH[layer=='{layer}']"):
        xs, ys = zip(*[(v[0], v[1]) for v in h.paths.paths[0].vertices])
        boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return boxes


def _covered(boxes, x, y):
    return any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in boxes)


def test_walls_are_solid_hatches(doc):
    assert len(_hatch_boxes(doc, "A-PAREDES-EXT")) == 11
    assert len(_hatch_boxes(doc, "A-PAREDES-INT")) == 11
    assert len(doc.modelspace().query("LWPOLYLINE[layer=='A-PAREDES-EXT']")) == 0


def test_wall_corners_are_closed(doc):
    ext = _hatch_boxes(doc, "A-PAREDES-EXT")
    assert _covered(ext, 1530, 4030)  # quina externa frente-esquerda (eixo em 1600, 4100)
    assert _covered(ext, 8470, 14170)  # quina externa fundo-direita (eixo em 8400, 14100)
    walls = ext + _hatch_boxes(doc, "A-PAREDES-INT")
    assert _covered(walls, 5600, 8100)  # encontro em T sala/cozinha/circulação


def test_axes_layer_has_its_own_color(doc):
    assert len(doc.modelspace().query("LINE[layer=='A-EIXOS']")) == 22
    axis_color = doc.layers.get("A-EIXOS").color
    assert axis_color not in {doc.layers.get(n).color for n in ("A-PAREDES-EXT", "A-PAREDES-INT")}


def test_area_outline_is_useful_rectangle(doc):
    areas = [[(p[0], p[1]) for p in pl.get_points()] for pl in doc.modelspace().query("LWPOLYLINE[layer=='A-AREAS']")]
    assert [(1675, 4175), (5550, 4175), (5550, 8050), (1675, 8050)] in areas  # sala: 3875 x 3875


def test_room_texts(doc):
    texts = [t.dxf.text for t in doc.modelspace().query("TEXT[layer=='A-TEXTOS']")]
    assert len(texts) == 7
    assert "Sala de estar 15,02 m²" in texts


def test_lot_dimensions(doc):
    dims = doc.modelspace().query("DIMENSION[layer=='A-COTAS']")
    assert len(dims) == 2
    assert {round(d.get_measurement()) for d in dims} == {10000, 25000}


def test_empty_plan_exports_lot_only(tmp_path):
    path = tmp_path / "e.dxf"
    export_dxf(Plan(site=Site(width_mm=5000, depth_mm=5000)), path, load_catalog())
    msp = ezdxf.readfile(path).modelspace()
    for layer in ("A-PAREDES-EXT", "A-PAREDES-INT", "A-TEXTOS"):
        assert len(msp.query(f"*[layer=='{layer}']")) == 0


def test_cli_exports_file(tmp_path):
    out = tmp_path / "x" / "p.dxf"
    assert main(["export-dxf", str(BASIC_HOUSE), str(out)]) == 0
    assert out.exists()


def test_text_style_uses_truetype_font(doc):
    # fonte SHX padrão (txt) não tem "²" nem acentos
    assert doc.styles.get("Standard").dxf.font.lower().endswith(".ttf")


def _plan_file(tmp_path, rooms):
    import json

    data = {"site": {"width_mm": 10000, "depth_mm": 10000}, "rooms": rooms}
    path = tmp_path / "plan.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_cli_rejects_invalid_plan(tmp_path, capsys):
    plan = _plan_file(tmp_path, [
        {"id": "a", "type": "sala", "rect": {"x": 1000, "y": 1000, "w": 3000, "h": 3000}},
        {"id": "b", "type": "sala", "rect": {"x": 2000, "y": 2000, "w": 3000, "h": 3000}},
    ])
    out = tmp_path / "o.dxf"
    assert main(["export-dxf", str(plan), str(out)]) == 1
    assert not out.exists()
    assert "ERRO" in capsys.readouterr().err


def test_cli_prints_warnings(tmp_path, capsys):
    plan = _plan_file(tmp_path, [{"id": "q", "type": "quarto", "rect": {"x": 1000, "y": 1000, "w": 2300, "h": 5000}}])
    out = tmp_path / "o.dxf"
    assert main(["export-dxf", str(plan), str(out)]) == 0
    assert out.exists()
    assert "AVISO" in capsys.readouterr().err


def test_dxf_has_fence_layer_with_four_bands(doc):
    assert len(doc.modelspace().query("HATCH[layer=='A-MURO']")) == 4


def _furnished_plan():
    from pygridplan.model.plan import PlacedItem, Rect, Room

    room = Room(id="q1", type="quarto", rect=Rect(x=1000, y=1000, w=4000, h=3000))
    items = (
        PlacedItem(room_id="q1", item="cama", rect=Rect(x=1100, y=1100, w=1400, h=1900), rotation=90,
                   zones=(Rect(x=1100, y=3000, w=1400, h=600),)),
        PlacedItem(room_id="q1", item="cama", rect=Rect(x=3000, y=1100, w=1900, h=1400), rotation=0, zones=()),
        PlacedItem(room_id="q1", item="armario", rect=Rect(x=3000, y=3000, w=1000, h=500), rotation=180, zones=()),
        PlacedItem(room_id="q1", item="criado", rect=Rect(x=1100, y=3500, w=500, h=400), rotation=270, zones=()),
    )
    return Plan(site=Site(width_mm=10000, depth_mm=10000), rooms=(room,), furniture=items)


def _export(plan, tmp_path, **kwargs):
    path = tmp_path / "f.dxf"
    export_dxf(plan, path, load_catalog(), **kwargs)
    return ezdxf.readfile(path)


def _inserted_box(doc, insert):
    """Caixa (xmin, ymin, xmax, ymax) do contorno do bloco depois de inserido (giro e ponto de inserção)."""
    from ezdxf.math import Matrix44

    outline = next(e for e in doc.blocks.get(insert.dxf.name) if e.dxftype() == "LWPOLYLINE")
    m = Matrix44.chain(Matrix44.z_rotate(insert.dxf.rotation * 3.141592653589793 / 180),
                       Matrix44.translate(*insert.dxf.insert))
    pts = [m.transform((p[0], p[1], 0)) for p in outline.get_points()]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return round(min(xs)), round(min(ys)), round(max(xs)), round(max(ys))


def test_dxf_furniture_blocks_on_mobiliario_layer(tmp_path):
    plan = _furnished_plan()
    doc = _export(plan, tmp_path, item_names={"cama": "Cama de casal"})
    inserts = list(doc.modelspace().query("INSERT[layer=='A-MOBILIARIO']"))
    assert len(inserts) == len(plan.furniture)
    assert sorted(i.dxf.name for i in inserts) == sorted(
        ["MOB-cama-1900x1400", "MOB-cama-1900x1400", "MOB-armario-1000x500", "MOB-criado-400x500"])
    assert len([b for b in doc.blocks if b.name.startswith("MOB-")]) == 3  # uma definição por nome
    for insert, placed in zip(inserts, plan.furniture):
        r = placed.rect
        assert insert.dxf.rotation == placed.rotation
        assert _inserted_box(doc, insert) == (r.x, r.y, r.x2, r.y2)
    assert sorted(t.dxf.text for t in doc.modelspace().query("TEXT[layer=='A-MOBILIARIO']")) == [
        "Cama de casal", "Cama de casal", "armario", "criado"]


def test_dxf_furniture_labels_stay_readable(tmp_path):
    # menor do M1.2: o nome dentro do bloco girava com ele e ficava de cabeça para baixo a 180°. Fora do bloco, fica no
    # centro do móvel, deitado (0°) ou, no móvel mais alto que largo, de pé (90°, lido de baixo para cima)
    plan = _furnished_plan()
    doc = _export(plan, tmp_path)
    assert not [e for b in doc.blocks if b.name.startswith("MOB-") for e in b if e.dxftype() == "TEXT"]
    labels = list(doc.modelspace().query("TEXT[layer=='A-MOBILIARIO']"))
    assert len(labels) == len(plan.furniture)
    for label, placed in zip(labels, plan.furniture):
        r = placed.rect
        assert label.dxf.text == placed.item
        assert label.dxf.rotation == (0 if r.w >= r.h else 90)
        assert (label.dxf.align_point.x, label.dxf.align_point.y) == (r.x + r.w / 2, r.y + r.h / 2)


def test_dxf_clearances_on_non_plot_layer(tmp_path):
    doc = _export(_furnished_plan(), tmp_path)
    layer = doc.layers.get("A-MOBILIARIO-FOLGAS")
    assert layer.dxf.plot == 0
    assert layer.color == 8
    zones = doc.modelspace().query("LWPOLYLINE[layer=='A-MOBILIARIO-FOLGAS']")
    assert len(zones) == 1
    assert zones[0].closed
    assert [(p[0], p[1]) for p in zones[0].get_points()] == [(1100, 3000), (2500, 3000), (2500, 3600), (1100, 3600)]


def test_dxf_without_furniture_has_no_blocks(doc):
    assert not [b for b in doc.blocks if b.name.startswith("MOB-")]
    assert len(doc.modelspace().query("INSERT")) == 0
    for layer in ("A-AVISOS", "A-MOBILIARIO-FOLGAS"):
        assert len(doc.modelspace().query(f"*[layer=='{layer}']")) == 0


def test_dxf_furniture_warning_note_on_avisos_layer(tmp_path):
    plan = _furnished_plan()
    note = "mobiliário não cabe (perfil Ergonômico)"
    doc = _export(plan, tmp_path, notes={"q1": note})
    notes = doc.modelspace().query("MTEXT[layer=='A-AVISOS']")
    assert [t.text for t in notes] == [note]
    label = doc.modelspace().query("TEXT[layer=='A-TEXTOS']")[0]
    assert notes[0].dxf.insert.y < label.dxf.align_point.y  # abaixo do rótulo do cômodo
    assert notes[0].dxf.char_height == label.dxf.height
    # menor do M1.2: a nota numa linha só passava da largura do cômodo; agora quebra na largura útil dele
    from pygridplan.model.walls import useful_dims_mm

    assert notes[0].dxf.width == useful_dims_mm(plan.rooms[0], plan)[0]


def test_cli_export_dxf_of_a_saved_plan_uses_furniture_names(tmp_path):
    from pygridplan.model.plan import PlacedItem, Rect, Room, save_plan

    room = Room(id="q1", type="quarto", rect=Rect(x=1000, y=1000, w=4000, h=3000))
    item = PlacedItem(room_id="q1", item="cama_casal", rect=Rect(x=1100, y=1100, w=1600, h=2000), rotation=0, zones=())
    plan = Plan(site=Site(width_mm=10000, depth_mm=10000), rooms=(room,), furniture=(item,))
    save_plan(plan, tmp_path / "alt-1.json")
    assert main(["export-dxf", str(tmp_path / "alt-1.json"), str(tmp_path / "alt-1.dxf")]) == 0
    doc = ezdxf.readfile(tmp_path / "alt-1.dxf")
    assert [t.dxf.text for t in doc.modelspace().query("TEXT[layer=='A-MOBILIARIO']")] == ["Cama de casal"]


def test_dxf_room_area_rounds_half_up(tmp_path):
    # revisão: o mesmo formatador do relatório (1,505 m² vira "1,51", e não "1,50" do float)
    from pygridplan.model.plan import Rect, Room

    plan = Plan(site=Site(width_mm=10000, depth_mm=10000),
                rooms=(Room(id="c", type="circulacao", rect=Rect(x=1000, y=1000, w=1150, h=1655)),))  # útil 1000 × 1505
    doc = _export(plan, tmp_path)
    assert [t.dxf.text for t in doc.modelspace().query("TEXT[layer=='A-TEXTOS']")] == ["Circulação 1,51 m²"]
