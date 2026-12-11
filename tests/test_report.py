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


def test_svg_has_two_rects_per_room_plus_lot(basic_house):
    svg = plan_to_svg(basic_house, load_catalog())
    assert svg.startswith("<svg")
    assert svg.count("<rect") == 2 * len(basic_house.rooms) + 2  # preenchimento e parede; muro + área verde
    assert "Sala de estar" in svg


def test_report_has_one_svg_per_alternative(basic_house, tmp_path):
    path = tmp_path / "report.html"
    write_report([_alternative(basic_house), _alternative(basic_house)], load_catalog(), path)
    html = path.read_text(encoding="utf-8")
    assert html.count("<svg") == 2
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
    assert "<td>quarto1</td><td>cabe</td><td class='v'>lado mín. 2,48 m · área mín. 7,55 m²</td>" in html
    assert "<td>quarto2</td><td>não cabe</td><td class='v'>lado mín. 3,00 m · área mín. 9,60 m²</td>" in html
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
    assert svg.count("<rect") == 2 * len(plan.rooms) + 2 + 1 + 1  # preenchimento e parede; + corpo + zona
    assert "<title>Cama de casal</title>" in svg
    assert svg.count("stroke-dasharray") == 1
    assert "<title>cama_casal</title>" in plan_to_svg(plan, load_catalog())


def test_svg_draws_clearances_faintly_under_furniture_walls_and_labels(basic_house):
    # diretriz do responsável (conferência visual do M1.2): a folga só ajuda a leitura, nunca atrapalha
    import xml.etree.ElementTree as ET

    ns = "{http://www.w3.org/2000/svg}"
    kids = list(ET.fromstring(plan_to_svg(_furnished(basic_house), load_catalog())))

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
