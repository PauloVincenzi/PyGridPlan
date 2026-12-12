"""Escada de mínimos por conjunto e o subcomando furniture-minimums (design 7.3 e 7.5)."""

import dataclasses
import re
import shutil

import pytest

import pygridplan.validation.furniture as oracle
from pygridplan.__main__ import main
from pygridplan.generators.cpsat import GRID, MAX_ASPECT
from pygridplan.model.furniture import load_furniture, set_spec
from pygridplan.model.request import FurnitureOverrides
from pygridplan.validation.access import MIN_PASSAGE_MM
from pygridplan.validation.furniture import (
    STAIR_MAX_SIDE_MM, fits, furniture_minimums, meters, square_meters, staircase,
)

DATA = load_furniture()
EXT = 150  # parede externa padrão, a do furniture-minimums: o lru_cache divide as escadas com o teste da CLI
CASAL_NBR = set_spec("quarto_casal", "nbr", DATA)
BATH_NBR = set_spec("banheiro", "nbr", DATA)


def in_aspect(w: int, d: int, grid: int = GRID, ext: int = EXT) -> bool:
    """O retângulo útil w × d respeita a proporção do gerador, nas células da grade, com o arredondamento de cpsat."""
    k, j, ratio = (w + ext) // grid, (d + ext) // grid, round(MAX_ASPECT * 10)
    return 10 * k <= ratio * j and 10 * j <= ratio * k


def test_staircase_is_monotone_symmetric_and_within_aspect():
    stair = staircase(CASAL_NBR, GRID, EXT, MAX_ASPECT)
    sides = [GRID * k - EXT for k in range(2, STAIR_MAX_SIDE_MM // GRID + 1)]
    widths = sorted(stair.min_depth)
    assert widths == sides[sides.index(widths[0]):sides.index(widths[-1]) + 1]  # sem buracos
    depths = [stair.min_depth[w] for w in widths]
    assert depths == sorted(depths, reverse=True)  # mais largo nunca pede mais fundo
    assert depths[-1] == widths[0]  # a tabela para quando a profundidade chega à menor de todas
    assert all(in_aspect(w, d) for w, d in stair.min_depth.items())
    cells = {(w, d) for w in sides for d in sides if (m := stair.depth(w)) is not None and d >= m}
    assert all((d, w) in cells for w, d in cells)
    assert stair.min_side == widths[0]
    w, d = stair.min_rect
    assert w <= d and stair.min_depth[w] == d
    assert all(w * d <= a * b for a, b in cells)


def test_depth_resolves_widths_outside_the_table():
    stair = staircase(CASAL_NBR, GRID, EXT, MAX_ASPECT)
    widths = sorted(stair.min_depth)
    assert stair.depth(widths[0] - GRID) is None
    assert stair.depth(widths[0] + GRID // 2) == stair.min_depth[widths[0]]  # entre duas larguras da grade
    assert stair.depth(widths[-1] + 10 * GRID) == stair.min_depth[widths[-1]] == widths[0]


def test_narrowest_width_is_the_generator_universal_side():
    # Sem largura mínima, o lavabo cabia com 650 de largura útil; o gerador não faz cômodo com menos de uma porta
    # entre as paredes (cpsat: `ceil((MIN_PASSAGE_MM + ext) / GRID)`).
    stair = staircase(set_spec("lavabo", "nbr", DATA), GRID, EXT, MAX_ASPECT)
    assert stair.min_side == -(-(MIN_PASSAGE_MM + EXT) // GRID) * GRID - EXT == 950


def test_staircase_matches_exhaustive_search():
    spec = set_spec("lavanderia", "ergonomico", DATA)  # tanque e máquina
    grid = 200  # grade grossa; com parede 0, o lado universal é 1000
    stair = staircase(spec, grid, 0, MAX_ASPECT)
    sides = range(1000, 3001, grid)
    cells = [(w, d) for w in sides for d in sides if in_aspect(w, d, grid, 0)]  # 115 chamadas a `fits`
    for w, d in cells:
        m = stair.depth(w)
        assert (m is not None and d >= m) == (fits(spec, w, d) is not None), (w, d)


def test_override_grows_double_bedroom():
    # Só monotonia: com a cabeceira na parede longa, o menor lado é cama + pé, e não 0,90 + 1,40 + 0,90.
    base = staircase(CASAL_NBR, GRID, EXT, MAX_ASPECT)
    wide = set_spec("quarto_casal", "nbr", DATA, FurnitureOverrides(clearances={"lateral_cama": 900}))
    grown = staircase(wide, GRID, EXT, MAX_ASPECT)
    (w0, d0), (w1, d1) = base.min_rect, grown.min_rect
    assert w1 * d1 > w0 * d0
    assert grown.min_side >= base.min_side


def test_nbr_bathroom_is_narrower_than_mcmv():
    mcmv = staircase(set_spec("banheiro", "mcmv", DATA), GRID, EXT, MAX_ASPECT)
    nbr = staircase(BATH_NBR, GRID, EXT, MAX_ASPECT)
    assert mcmv.min_side >= 1500
    assert nbr.min_side < mcmv.min_side


def test_furniture_minimums_skips_rooms_that_never_fit():
    item = dataclasses.replace(BATH_NBR.items[0], w=STAIR_MAX_SIDE_MM + 1)  # maior que o teto: nenhum `fits`
    huge = dataclasses.replace(BATH_NBR, items=(item,))
    empty = staircase(huge, GRID, EXT, MAX_ASPECT)
    assert empty.min_depth == {} and empty.min_side is None and empty.min_rect is None and empty.depth(9000) is None
    minimums = furniture_minimums({"banheiro": BATH_NBR, "enorme": huge}, EXT, MAX_ASPECT)
    stair = staircase(BATH_NBR, GRID, EXT, MAX_ASPECT)
    assert stair.min_side is not None and stair.min_rect is not None
    w, d = stair.min_rect
    assert minimums == {"banheiro": (stair.min_side, w * d)}  # o lado mínimo e a área do `min_rect`
    assert stair.minimum == minimums["banheiro"] and empty.minimum is None


def test_staircase_cache_reads_the_file_without_fits(tmp_path, monkeypatch):
    monkeypatch.setattr(oracle, "CACHE_DIR", tmp_path)
    staircase.cache_clear()
    calls = []
    real = oracle.fits
    monkeypatch.setattr(oracle, "fits", lambda *args: calls.append(args) or real(*args))
    first = staircase(BATH_NBR, GRID, EXT, MAX_ASPECT)  # falta: calcula e grava
    assert calls and len(list(tmp_path.glob("*.json"))) == 1
    staircase.cache_clear()
    monkeypatch.setattr(oracle, "fits", lambda *args: pytest.fail("com o arquivo no cache, `fits` não roda"))
    assert staircase(BATH_NBR, GRID, EXT, MAX_ASPECT) == first  # acerto: lê o arquivo
    staircase.cache_clear()  # o lru_cache não guarda escadas deste diretório para os outros testes


LAVABO_NBR = set_spec("lavabo", "nbr", DATA)  # escada barata (cerca de 0,2 s) para os testes do cache


@pytest.mark.parametrize("junk", ["", '{"950": ', "[1, 2]", '{"x": 1}', '{"950": null}'])
def test_staircase_recomputes_over_a_broken_cache_file(tmp_path, monkeypatch, junk):
    monkeypatch.setattr(oracle, "CACHE_DIR", tmp_path)
    staircase.cache_clear()
    good = staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT)
    (path,) = tmp_path.glob("*.json")
    path.write_text(junk, encoding="utf-8")
    staircase.cache_clear()
    assert staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT) == good  # lê, falha, recalcula
    staircase.cache_clear()
    monkeypatch.setattr(oracle, "fits", lambda *args: pytest.fail("o arquivo devia ter sido regravado"))
    assert staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT) == good
    staircase.cache_clear()


def test_staircase_without_a_writable_cache_still_returns(tmp_path, monkeypatch):
    blocker = tmp_path / "arquivo"
    blocker.write_text("", encoding="utf-8")
    monkeypatch.setattr(oracle, "CACHE_DIR", blocker / "cache")  # mkdir dentro de um arquivo dá OSError
    staircase.cache_clear()
    assert staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT).min_side == 950
    staircase.cache_clear()


def test_deleting_the_cache_changes_no_result(tmp_path, monkeypatch):
    monkeypatch.setattr(oracle, "CACHE_DIR", tmp_path / "cache")
    staircase.cache_clear()
    staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT)
    staircase.cache_clear()
    cached = staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT)  # lida do arquivo
    shutil.rmtree(tmp_path / "cache")
    staircase.cache_clear()
    assert staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT) == cached  # recalculada do zero
    staircase.cache_clear()


def test_cache_key_covers_the_universal_side_and_the_solver_version(tmp_path, monkeypatch):
    monkeypatch.setattr(oracle, "CACHE_DIR", tmp_path)
    staircase.cache_clear()
    staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT)
    monkeypatch.setattr(oracle, "MIN_PASSAGE_MM", oracle.MIN_PASSAGE_MM + 100)
    staircase.cache_clear()
    staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT)
    monkeypatch.setattr(oracle.ortools, "__version__", "0.0.0")
    staircase.cache_clear()
    staircase(LAVABO_NBR, GRID, EXT, MAX_ASPECT)
    assert len(list(tmp_path.glob("*.json"))) == 3  # três chaves, três arquivos
    staircase.cache_clear()


def test_cli_furniture_minimums_lists_types(capsys):
    assert main(["furniture-minimums", "--profile", "nbr"]) == 0
    rows = [re.fullmatch(r"(\S+)\s+(\S+)\s+(\d+,\d+) m\s+(\d+,\d+) m²", line.strip())
            for line in capsys.readouterr().out.splitlines()]
    found = [r.groups() for r in rows if r]
    assert len(found) == len(DATA.room_sets)
    assert {"quarto", "banheiro", "cozinha"} <= {kind for kind, *_ in found}
    assert all(float(side.replace(",", ".")) > 0 and float(area.replace(",", ".")) > 0
               for *_, side, area in found)
    stair = staircase(BATH_NBR, GRID, EXT, MAX_ASPECT)  # o lado mínimo da escada e a área do `min_rect`
    w, d = stair.min_rect
    assert ("banheiro", "banheiro", meters(stair.min_side), square_meters(w * d)) in found


def test_cli_furniture_minimums_rejects_unknown_profile(capsys):
    assert main(["furniture-minimums", "--profile", "inexistente"]) == 1
    assert "Perfil de mobiliário desconhecido" in capsys.readouterr().err


# O gerador (design 7.3 e 7.5): o piso de cada cômodo e o erro de conjunto que não cabe no lote.
def test_room_floor_rule():
    from pygridplan.generators.cpsat import room_floor
    from pygridplan.model.catalog import load_catalog

    catalog = load_catalog()
    bath = set_spec("banheiro", "ergonomico", DATA)
    stair = staircase(bath, GRID, EXT, MAX_ASPECT)
    assert stair.min_side is not None and stair.min_rect is not None
    w, d = stair.min_rect
    assert room_floor(catalog.get("banheiro"), True, stair) == (stair.min_side, w * d)  # a escada, não o catálogo
    assert stair.min_side != 1500  # os 1500 do catálogo
    assert room_floor(catalog.get("banheiro"), True, None) == (0, 0)  # conjunto fora do lote, em `warn`: sem piso
    # sem conjunto (DEC-0191): a área do catálogo só avisa; a largura fica, mas nunca acima da que o conjunto exigiria
    assert room_floor(catalog.get("quarto"), False, None) == (2400, 0)
    assert room_floor(catalog.get("quarto"), False, None, 1950) == (1950, 0)  # o catálogo seria mais rígido
    assert room_floor(catalog.get("quarto"), False, None, 2450) == (2400, 0)
    assert room_floor(catalog.get("closet"), False, None) == (1300, 0)  # tipo sem conjunto: só a largura


def _wardrobe_request(wardrobe: int, *extra):
    """Lote 6 × 6 com um quarto cujo guarda-roupa mede `wardrobe` de largura, mais os cômodos `extra`."""
    from pygridplan.model.plan import Site
    from pygridplan.model.request import ItemSize, Request, RoomRequest

    rooms = (RoomRequest(id="c", type="circulacao"),  # atravessável sem conjunto: nenhuma escada (a da sala custa segundos no frio)
             RoomRequest(id="q1", type="quarto", furniture=("cama_king", "guarda_roupa_casal")), *extra)
    overrides = FurnitureOverrides(items={"guarda_roupa_casal": ItemSize(w=wardrobe, d=500)})
    return Request(site=Site(width_mm=6000, depth_mm=6000), rooms=rooms, furniture_overrides=overrides)


@pytest.mark.parametrize(("wardrobe", "where"), [(7000, "deste lote"), (STAIR_MAX_SIDE_MM + 1000, "8,00 m")])
def test_empty_staircase_raises_named_error(wardrobe, where):  # não cabe no lote; escada vazia
    from pygridplan.generators.cpsat import GenerationError, generate_alternatives
    from pygridplan.model.catalog import load_catalog

    with pytest.raises(GenerationError, match=rf"q1 .*Cama king.*Guarda-roupa de casal.*{where}"):
        generate_alternatives(_wardrobe_request(wardrobe), load_catalog())


def test_warn_keeps_the_staircase_only_where_the_set_fits_the_lot():
    # B′ (conferência visual do M1.2): em `warn`, o piso fica onde o conjunto cabe no lote, como em `enforce`
    from pygridplan.generators.cpsat import GenerationError, _furnishing
    from pygridplan.model.request import RoomRequest

    request = _wardrobe_request(7000, RoomRequest(id="lavabo1", type="lavabo"))
    warn = _furnishing(request.model_copy(update={"furniture_rule": "warn"}), None)
    assert set(warn.specs) == {"q1", "lavabo1"}
    assert set(warn.stairs) == {"lavabo1"}  # o lavabo cabe; o quarto, não
    assert warn.stairs["lavabo1"] == staircase(warn.specs["lavabo1"], GRID, EXT, MAX_ASPECT)
    with pytest.raises(GenerationError, match=r"q1 .*deste lote"):
        _furnishing(request, None)  # `enforce` não muda


def test_bare_room_side_cap_is_the_side_its_set_would_need():
    # DEC-0191: um cômodo com `[]` não fica mais rígido que o mesmo cômodo com o conjunto padrão em `enforce`
    from pygridplan.generators.cpsat import _furnishing
    from pygridplan.model.plan import Site
    from pygridplan.model.request import Request, RoomRequest

    rooms = (RoomRequest(id="q1", type="quarto", furniture=()), RoomRequest(id="c1", type="closet", furniture=()))
    request = Request(site=Site(width_mm=12000, depth_mm=30000), rooms=rooms, furniture_profile="nbr")
    furnishing = _furnishing(request, None)
    assert not furnishing.specs and not furnishing.stairs  # nada é checado nos dois
    # o quarto seria o casal (1º quarto); o closet não tem conjunto e fica sem teto
    assert furnishing.side_caps == {"q1": staircase(CASAL_NBR, GRID, EXT, MAX_ASPECT).min_side}


def test_cache_dir_follows_the_environment(tmp_path):
    # o processo filho (a CLI num subprocess) não herda o monkeypatch: herda a variável de ambiente
    import os
    import subprocess
    import sys

    env = {**os.environ, "PYGRIDPLAN_CACHE_DIR": str(tmp_path)}
    run = subprocess.run([sys.executable, "-c", "import pygridplan.validation.furniture as f; print(f.CACHE_DIR)"],
                         capture_output=True, text=True, env=env, check=True)
    assert run.stdout.strip() == str(tmp_path)
    assert os.environ["PYGRIDPLAN_CACHE_DIR"] == str(oracle.CACHE_DIR)  # a suíte já a define para os filhos
