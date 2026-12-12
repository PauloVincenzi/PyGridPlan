import json

import pytest

from pygridplan.__main__ import main
from pygridplan.export.report import write_report
from pygridplan.export.svg import plan_to_svg
from pygridplan.generators.cpsat import Alternative
from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import PlacedItem, Rect, load_plan
from pygridplan.model.walls import useful_dims_mm
from pygridplan.validation.checks import Issue
from pygridplan.validation.furniture import meters, square_meters
from pygridplan.model.request import Request, RoomRequest
from pygridplan.scoring.score import score_plan
from test_request import BASIC_PROGRAM


def _alternative(plan):
    req = Request(site=plan.site, rooms=tuple(RoomRequest(id=r.id, type=r.type) for r in plan.rooms))
    return Alternative(plan=plan, score=score_plan(plan, req, load_catalog()), warnings=())


NS = "{http://www.w3.org/2000/svg}"


def _view(svg: str):
    """A vista da planta (o `<svg>` interno, recortado na casa) e a miniatura do lote, do SVG de `plan_to_svg`."""
    import xml.etree.ElementTree as ET

    root = ET.fromstring(svg)
    [view] = [e for e in root if e.tag == f"{NS}svg"]
    [inset] = [e for e in root if e.get("class") == "lot-inset"]
    return root, view, inset


def _numbers(text: str) -> list[float]:
    return [float(v) for v in text.split()]


def test_svg_has_two_rects_per_room_plus_lot(basic_house):
    svg = plan_to_svg(basic_house, load_catalog())
    assert svg.startswith("<svg")
    _, view, _ = _view(svg)
    assert len(view.findall(f"{NS}rect")) == 2 * len(basic_house.rooms) + 2  # preenchimento e parede; muro + verde
    assert "Sala de estar" in svg


def test_svg_zooms_on_the_house_and_keeps_the_lot_in_an_inset(basic_house):
    # pendência da DEC-0203: a casa ocupa a maior parte do desenho; o lote continua visível, reduzido num quadro
    from pygridplan.scoring.score import bounding_box

    root, view, inset = _view(plan_to_svg(basic_house, load_catalog()))
    _, _, total_w, total_h = _numbers(root.get("viewBox", ""))
    vx, vy, vw, vh = _numbers(view.get("viewBox", ""))
    house, site = bounding_box(basic_house), basic_house.site
    assert vw < site.width_mm or vh < site.depth_mm  # a vista é um recorte, não o lote inteiro
    assert vx <= house.x and vx + vw >= house.x2  # e mostra a casa inteira
    assert vy <= site.depth_mm - house.y2 and vy + vh >= site.depth_mm - house.y  # (y invertido: frente embaixo)
    assert house.w * house.h / (total_w * total_h) > 0.35  # antes: 6,8 × 10 m num desenho de 11 × 26 m (24 %)
    lot = inset.find(f"{NS}rect")
    assert lot is not None and (lot.get("width"), lot.get("height")) == (str(site.width_mm), str(site.depth_mm))
    assert len(inset.findall(f"{NS}rect")) >= 2 + len(basic_house.rooms)  # muro, verde e a casa, cômodo a cômodo


def _overlap(a, b) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def assert_labels_are_clear(plan, catalog, font):
    """Nenhum rótulo cobre outro rótulo nem um móvel, e cada um fica dentro do seu cômodo (pendência da DEC-0203)."""
    from pygridplan.export.svg import place_labels
    from pygridplan.model.walls import useful_bounds

    labels = place_labels(plan, catalog, font)
    assert [lab.room_id for lab in labels] == [r.id for r in plan.rooms]
    bodies = [(p.rect.x, p.rect.y, p.rect.x2, p.rect.y2) for p in plan.furniture]
    rooms = {r.id: useful_bounds(r, plan) for r in plan.rooms}
    for i, lab in enumerate(labels):
        x1, y1, x2, y2 = rooms[lab.room_id]
        assert x1 <= lab.box[0] and lab.box[2] <= x2 and y1 <= lab.box[1] and lab.box[3] <= y2, lab
        assert not [b for b in bodies if _overlap(lab.box, b)], lab
        assert not [o for o in labels[i + 1:] if _overlap(lab.box, o.box)], lab


def test_labels_move_off_the_furniture(basic_house):
    bed = PlacedItem(room_id="quarto1", item="cama_casal", rect=Rect(x=2100, y=10600, w=1600, h=2000), rotation=0,
                     zones=())  # bem no centro do quarto, onde o rótulo ficava
    plan = basic_house.model_copy(update={"furniture": (bed,)})
    assert_labels_are_clear(plan, load_catalog(), 300)


def test_label_of_a_narrow_room_shrinks_or_turns_to_fit(basic_house):
    from pygridplan.export.svg import place_labels
    from pygridplan.model.plan import Room

    rooms = [r if r.id != "closet" else Room(id="closet", type="circulacao", rect=Rect(x=4200, y=11600, w=1000, h=2500))
             for r in basic_house.rooms]
    plan = basic_house.model_copy(update={"rooms": tuple(rooms)})
    assert_labels_are_clear(plan, load_catalog(), 300)
    label = next(lab for lab in place_labels(plan, load_catalog(), 300) if lab.room_id == "closet")
    assert label.rotated or label.font < 300  # "Circulação" a 300 mm não cabe deitado em 1 m


def test_report_has_one_svg_per_alternative(basic_house, tmp_path):
    path = tmp_path / "report.html"
    write_report([_alternative(basic_house), _alternative(basic_house)], load_catalog(), path)
    html = path.read_text(encoding="utf-8")
    assert html.count("<svg xmlns") == 2  # um desenho por alternativa (cada um com a vista num <svg> interno)
    assert "Compacidade" in html


@pytest.mark.slow
def test_cli_generate_writes_files(tmp_path, capsys):
    out = tmp_path / "m1"
    assert main(["generate", str(BASIC_PROGRAM), str(out), "--k", "2"]) == 0
    for name in ("alt-1.json", "alt-1.dxf", "alt-2.json", "alt-2.dxf", "report.html"):
        assert (out / name).exists(), name
    assert len(load_plan(out / "alt-1.json").rooms) == 8
    assert "alt-1" in capsys.readouterr().out


@pytest.mark.slow
def test_cli_generate_reports_error(tmp_path, capsys):
    request = {"site": {"width_mm": 5000, "depth_mm": 5000},
               "rooms": [{"id": "s", "type": "sala"}, {"id": "q1", "type": "quarto"}, {"id": "q2", "type": "quarto"}]}
    path = tmp_path / "big.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    assert main(["generate", str(path), str(tmp_path / "o")]) == 1
    assert "caber" in capsys.readouterr().err


@pytest.mark.slow
def test_cli_generate_says_why_there_are_fewer_plans(tmp_path, capsys):
    request = {"site": {"width_mm": 10000, "depth_mm": 25000},
               "rooms": [{"id": "s", "type": "sala"}, {"id": "c", "type": "cozinha"}]}
    path = tmp_path / "small.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    assert main(["generate", str(path), str(tmp_path / "o"), "--k", "6"]) == 0
    assert "3 de 6" in capsys.readouterr().err
    assert "3 de 6" in (tmp_path / "o" / "report.html").read_text(encoding="utf-8")


@pytest.mark.slow
def test_cli_survives_windows_cp1252_console(tmp_path):
    import os
    import subprocess
    import sys

    # o stdout é estrito no Windows (cp1252); a saída de sucesso não pode quebrar com caracteres fora dele
    request = {"site": {"width_mm": 10000, "depth_mm": 25000}, "rooms": [{"id": "s", "type": "sala"}]}
    path = tmp_path / "one.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    env = {**os.environ, "PYTHONIOENCODING": "cp1252"}
    run = subprocess.run([sys.executable, "-m", "pygridplan", "generate", str(path), str(tmp_path / "o"),
                          "--k", "1"], capture_output=True, env=env)
    assert b"Traceback" not in run.stderr
    assert run.returncode == 0


def test_cli_invalid_request_shows_message_not_traceback(tmp_path, capsys):
    request = {"site": {"width_mm": 10000, "depth_mm": 25000}, "rooms": [{"id": "s", "type": "sala"}],
               "relations": [{"a": "s", "b": "x", "kind": "near", "intensity": 3}]}
    path = tmp_path / "bad.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    assert main(["generate", str(path), str(tmp_path / "o")]) == 1
    err = capsys.readouterr().err
    assert "ERRO" in err and "inexistente" in err


def test_cli_rejects_k_zero(tmp_path):
    import pytest

    with pytest.raises(SystemExit):
        main(["generate", str(BASIC_PROGRAM), str(tmp_path / "o"), "--k", "0"])


def test_svg_paints_lot_green_and_draws_fence(basic_house):
    from pygridplan.export.svg import CATEGORY_STYLE

    svg = plan_to_svg(basic_house, load_catalog())
    assert CATEGORY_STYLE["green"][0] in svg
    assert CATEGORY_STYLE["wet"][0] in svg  # banheiro


def test_report_has_category_legend(basic_house, tmp_path):
    path = tmp_path / "report.html"
    write_report([_alternative(basic_house)], load_catalog(), path)
    html = path.read_text(encoding="utf-8")
    assert all(label in html for label in ("Interna seca", "Interna molhada", "Externa construída", "Externa verde"))
    assert "Alinhamento" in html


def _furnished(plan):
    item = PlacedItem(room_id="quarto1", item="cama_casal", rect=Rect(x=1700, y=9200, w=1600, h=2000), rotation=0,
                      zones=(Rect(x=1700, y=11200, w=1600, h=600),))
    return plan.model_copy(update={"furniture": (item,)})


def test_report_shows_profile_and_furniture_table(basic_house, tmp_path):
    plan = _furnished(basic_house)
    no_fit = Issue(code="furniture_no_fit", message="quarto2: o mobiliário não cabe", room_ids=("quarto2",))
    alt = _alternative(plan).model_copy(update={"warnings": (no_fit,)})
    minimums = {"quarto1": (2480, 7_550_000), "quarto2": (3000, 9_600_000)}  # (lado mínimo, área mínima)
    path = tmp_path / "report.html"
    write_report([alt], load_catalog(), path, furniture_label="Médio, impor", minimums=minimums)
    html = path.read_text(encoding="utf-8")
    assert "Perfil de mobiliário: Médio, impor" in html
    # célula compacta (aprovada na S14): o cabeçalho diz o que é cada número; no cartão estreito, a célula só quebra no
    # "·" (espaço inseparável entre o número e a unidade)
    assert "<th align='right'>Mínimo (lado · área)</th>" in html
    assert "<td>quarto1</td><td>cabe</td><td class='v'>2,48\u00a0m · 7,55\u00a0m²</td>" in html
    assert "<td>quarto2</td><td>não cabe</td><td class='v'>3,00\u00a0m · 9,60\u00a0m²</td>" in html
    w, d = useful_dims_mm(next(r for r in plan.rooms if r.id == "quarto1"), plan)
    assert f"{meters(w)} × {meters(d)} m" in html
    assert "<h3>Mobiliário</h3>" in html


def test_meters_round_half_up():
    assert [meters(mm) for mm in (2625, 2600, 2624, 100_125, 5)] == ["2,63", "2,60", "2,62", "100,13", "0,01"]


def test_square_meters_round_half_up():
    values = (7_545_000, 7_544_999, 6_960_000, 100_125_000, 5_000, 4_999)
    assert [square_meters(mm2) for mm2 in values] == ["7,55", "7,54", "6,96", "100,13", "0,01", "0,00"]


def test_svg_draws_furniture_with_titles(basic_house):
    plan = _furnished(basic_house)
    svg = plan_to_svg(plan, load_catalog(), item_names={"cama_casal": "Cama de casal"})
    _, view, _ = _view(svg)
    assert len(view.findall(f"{NS}rect")) == 2 * len(plan.rooms) + 2 + 1 + 1  # preenchimento e parede; corpo e zona
    assert "<title>Cama de casal</title>" in svg
    assert svg.count("stroke-dasharray") == 1
    assert "<title>cama_casal</title>" in plan_to_svg(plan, load_catalog())


def test_svg_draws_clearances_faintly_under_furniture_walls_and_labels(basic_house):
    # diretriz do responsável (conferência visual do M1.2): a folga só ajuda a leitura, nunca atrapalha
    ns = NS
    _, view, _ = _view(plan_to_svg(_furnished(basic_house), load_catalog()))
    kids = list(view)

    def where(test):
        return [i for i, e in enumerate(kids) if test(e)]

    zones = where(lambda e: e.get("stroke-dasharray") is not None)
    bodies = where(lambda e: e.find(f"{ns}title") is not None)
    walls = where(lambda e: e.tag == f"{ns}rect" and e.get("fill") == "none" and e.get("stroke-dasharray") is None)
    texts = where(lambda e: e.tag == f"{ns}text")
    assert len(zones) == len(bodies) == 1 and len(walls) == len(texts) == len(basic_house.rooms)
    assert max(zones) < min(bodies)  # folgas antes dos móveis
    assert max(bodies) < min(walls)  # móveis antes das paredes
    assert max(bodies) < min(texts) and max(walls) < min(texts)  # rótulos por último
    zone, body = kids[zones[0]], kids[bodies[0]]
    assert float(zone.get("stroke-opacity", "1")) < 1
    assert float(zone.get("stroke-width", "0")) < float(body.get("stroke-width", "0"))


def test_report_without_furniture_is_unchanged(basic_house, tmp_path):
    path = tmp_path / "report.html"
    write_report([_alternative(basic_house)], load_catalog(), path)
    html = path.read_text(encoding="utf-8")
    assert "Perfil de mobiliário" not in html
    assert "cabe" not in html
    assert "<title>" not in html.replace("<title>PyGridPlan — alternativas</title>", "")


def _cli_error(tmp_path, capsys, room, **extra):
    request = {"site": {"width_mm": 10000, "depth_mm": 25000}, "rooms": [{"id": "s", "type": "sala"}, {"id": "q", "type": "quarto", **room}],
               **extra}
    path = tmp_path / "bad.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    assert main(["generate", str(path), str(tmp_path / "o")]) == 1
    return capsys.readouterr().err


@pytest.mark.parametrize(
    "room, extra, missing",
    [
        ({"furniture": "quarto_dupo"}, {}, "quarto_dupo"),
        ({"furniture": ["item_y"]}, {}, "item_y"),
        ({}, {"furniture_overrides": {"clearances": {"folga_x": 100}}}, "folga_x"),
        ({}, {"furniture_overrides": {"clearances": {"circulacao": 0}}}, "circulação"),
    ],
)
def test_cli_generate_reports_invalid_furniture_without_traceback(tmp_path, capsys, room, extra, missing):
    err = _cli_error(tmp_path, capsys, room, **extra)
    assert err.startswith("ERRO: ") and missing in err
    assert "Traceback" not in err


@pytest.mark.slow
@pytest.mark.parametrize("name", ["basic-program", "one-bedroom", "small-lot", "three-bedroom", "large-house"])
def test_benchmark_labels_are_clear(name):
    from conftest import bench_alternatives
    from pygridplan.export.svg import FONT_DIVISOR, house_view

    _, alts = bench_alternatives(name)
    for alt in alts:
        x1, y1, x2, y2 = house_view(alt.plan)
        assert_labels_are_clear(alt.plan, load_catalog(), max(x2 - x1, y2 - y1) / FONT_DIVISOR)


def test_mapping_defaults_are_read_only():
    # menor do M1.2: nenhum padrão `{}` compartilhado entre chamadas
    import inspect

    from pygridplan.export.dxf import export_dxf
    from pygridplan.generators.cpsat import Furnishing

    for fn in (write_report, plan_to_svg, export_dxf):
        for p in inspect.signature(fn).parameters.values():
            assert not isinstance(p.default, dict), (fn.__name__, p.name)
    assert not [v for v in Furnishing() if isinstance(v, dict)]


@pytest.mark.slow
def test_cli_generate_writes_the_warn_note_in_the_dxf(tmp_path):
    # menor do M1.2: a nota do `warn` de ponta a ponta, do pedido ao DXF e ao relatório
    import ezdxf

    from pygridplan.validation.furniture import STAIR_MAX_SIDE_MM

    request = json.loads((BASIC_PROGRAM.parent / "one-bedroom.json").read_text(encoding="utf-8"))
    request |= {"furniture_rule": "warn",
                "furniture_overrides": {"items": {"guarda_roupa_casal": {"w": STAIR_MAX_SIDE_MM + 1000, "d": 600}}}}
    path = tmp_path / "warn.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    assert main(["generate", str(path), str(tmp_path / "o"), "--k", "1"]) == 0
    notes = ezdxf.readfile(tmp_path / "o" / "alt-1.dxf").modelspace().query("MTEXT[layer=='A-AVISOS']")
    assert [n.text for n in notes] == ["mobiliário não cabe (perfil Ergonômico)"]
    html = (tmp_path / "o" / "report.html").read_text(encoding="utf-8")
    assert "<td>quarto</td><td>não cabe</td><td class='v'>—</td>" in html  # sem escada: não cabe em cômodo nenhum


def test_furniture_table_lists_a_set_that_fits_no_room_even_without_minimums(basic_house, tmp_path):
    # revisão: sem nenhum mínimo (todas as escadas vazias, em `warn`), a tabela sumia em vez de dizer "não cabe"
    no_fit = Issue(code="furniture_no_fit", message="quarto1: o mobiliário não cabe", room_ids=("quarto1",))
    alt = _alternative(basic_house).model_copy(update={"warnings": (no_fit,)})
    path = tmp_path / "report.html"
    write_report([alt], load_catalog(), path, furniture_label="Ergonômico · só avisar")
    assert "<td>quarto1</td><td>não cabe</td><td class='v'>—</td>" in path.read_text(encoding="utf-8")


def test_label_area_rounds_half_up():
    # revisão: a área do rótulo usa o formatador único (1,505 m² vira "1,51", como na tabela e nas mensagens)
    from pygridplan.export.svg import place_labels
    from pygridplan.model.plan import Plan, Room, Site

    plan = Plan(site=Site(width_mm=10000, depth_mm=10000),
                rooms=(Room(id="c", type="circulacao", rect=Rect(x=1000, y=1000, w=1150, h=1655)),))  # útil 1000 × 1505
    assert place_labels(plan, load_catalog(), 100)[0].lines[-1].endswith("1,51 m²")


def test_svg_of_a_plan_without_rooms_shows_the_lot():
    # revisão: sem cômodos não há casa para recortar; a vista é o lote inteiro
    from pygridplan.model.plan import Plan, Site

    _, view, _ = _view(plan_to_svg(Plan(site=Site(width_mm=10000, depth_mm=25000)), load_catalog()))
    vx, vy, vw, vh = _numbers(view.get("viewBox", ""))
    assert vw >= 10000 and vh >= 25000


def test_report_css_does_not_size_the_inner_svg(basic_house, tmp_path):
    # revisão: o seletor `svg` também pegava o <svg> interno da vista (em SVG 2, o CSS pode valer sobre os atributos)
    path = tmp_path / "report.html"
    write_report([_alternative(basic_house)], load_catalog(), path)
    html = path.read_text(encoding="utf-8")
    assert ".alt>svg{" in html and "}svg{" not in html
