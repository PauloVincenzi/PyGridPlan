"""Escada de mínimos por conjunto e o subcomando furniture-minimums (design 7.3 e 7.5)."""

import dataclasses
import re

import pygridplan.__main__ as cli
from pygridplan.__main__ import main
from pygridplan.model.furniture import load_furniture, set_spec
from pygridplan.model.request import FurnitureOverrides
from pygridplan.validation.furniture import fits, furniture_minimums, staircase

DATA = load_furniture()
# Grade do gerador e parede externa padrão, como no furniture-minimums, com um lado máximo menor para o teste ser
# rápido. O teste da CLI usa o mesmo lado, e o lru_cache de `staircase` divide as escadas entre os testes.
GRID, EXT, MAX_SIDE = 100, 150, 4000
CASAL_NBR = set_spec("quarto_casal", "nbr", DATA)
BATH_NBR = set_spec("banheiro", "nbr", DATA)


def test_staircase_is_monotone_and_symmetric():
    stair = staircase(CASAL_NBR, GRID, EXT, MAX_SIDE)
    sides = [GRID * k - EXT for k in range(2, MAX_SIDE // GRID + 1)]
    widths = sorted(stair.min_depth)
    assert widths == sides[sides.index(widths[0]):]  # cabe numa largura, cabe em toda largura maior
    depths = [stair.min_depth[w] for w in widths]
    assert depths == sorted(depths, reverse=True)  # mais largo nunca pede mais fundo
    cells = {(w, d) for w in widths for d in sides if d >= stair.min_depth[w]}
    assert all((d, w) in cells for w, d in cells)
    assert stair.min_side == widths[0]
    w, d = stair.min_rect
    assert w <= d and stair.min_depth[w] == d
    assert all(w * d <= a * b for a, b in cells)


def test_staircase_matches_exhaustive_search():
    spec = set_spec("lavanderia", "ergonomico", DATA)  # tanque e máquina
    grid, max_side = 200, 3000  # grade grossa: 121 chamadas a `fits` na conferência
    stair = staircase(spec, grid, 0, max_side)
    sides = range(1000, max_side + 1, grid)
    for w in sides:
        for d in sides:
            assert (d >= stair.min_depth.get(w, max_side + 1)) == (fits(spec, w, d) is not None), (w, d)


def test_override_grows_double_bedroom():
    # Só monotonia: com a cabeceira na parede longa, o menor lado é cama + pé, e não 0,90 + 1,40 + 0,90.
    base = staircase(CASAL_NBR, GRID, EXT, MAX_SIDE)
    wide = set_spec("quarto_casal", "nbr", DATA, FurnitureOverrides(clearances={"lateral_cama": 900}))
    grown = staircase(wide, GRID, EXT, MAX_SIDE)
    (w0, d0), (w1, d1) = base.min_rect, grown.min_rect
    assert w1 * d1 > w0 * d0
    assert grown.min_side >= base.min_side


def test_nbr_bathroom_is_narrower_than_mcmv():
    mcmv = staircase(set_spec("banheiro", "mcmv", DATA), GRID, EXT, MAX_SIDE)
    nbr = staircase(BATH_NBR, GRID, EXT, MAX_SIDE)
    assert mcmv.min_side >= 1500
    assert nbr.min_side < mcmv.min_side


def test_furniture_minimums_skips_rooms_that_never_fit():
    item = dataclasses.replace(BATH_NBR.items[0], w=MAX_SIDE + 1)  # maior que o lote: nenhuma chamada a `fits`
    huge = dataclasses.replace(BATH_NBR, items=(item,))
    empty = staircase(huge, GRID, EXT, MAX_SIDE)
    assert empty.min_depth == {} and empty.min_side is None and empty.min_rect is None
    minimums = furniture_minimums({"banheiro": BATH_NBR, "enorme": huge}, EXT, MAX_SIDE)
    assert minimums == {"banheiro": staircase(BATH_NBR, GRID, EXT, MAX_SIDE).min_rect}


def test_cli_furniture_minimums_lists_types(capsys, monkeypatch):
    monkeypatch.setattr(cli, "MINIMUMS_MAX_SIDE_MM", MAX_SIDE)
    assert main(["furniture-minimums", "--profile", "nbr"]) == 0
    rows = [re.fullmatch(r"(\S+)\s+(\S+)\s+(\d+,\d+) m\s+(\d+,\d+) m²", line.strip())
            for line in capsys.readouterr().out.splitlines()]
    found = [r.groups() for r in rows if r]
    assert len(found) == len(DATA.room_sets)
    assert {"quarto", "banheiro", "cozinha"} <= {kind for kind, *_ in found}
    assert all(float(side.replace(",", ".")) > 0 and float(area.replace(",", ".")) > 0
               for *_, side, area in found)


def test_cli_furniture_minimums_rejects_unknown_profile(capsys):
    assert main(["furniture-minimums", "--profile", "inexistente"]) == 1
    assert "Perfil de mobiliário desconhecido" in capsys.readouterr().err
