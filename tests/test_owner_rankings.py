"""Gabarito de preferência (DEC-0148): os rankings do responsável para as plantas da S08, congeladas.

Lote pequeno: 2, 4, 3, 1. Três quartos: 1, 3, 2, 4. A nota reproduz o que os critérios decididos justificam; os lugares
que nenhum peso justificável reproduz ficam como falha esperada, para o aprendizado de pesos (M3). O `strict` avisa se
um deles passar a sair. Análise: docs/plans/m1-1-calibration-2.md, seção 1.1.
"""

import pytest
from conftest import frozen_plan

from pygridplan.model.catalog import load_catalog
from pygridplan.model.request import load_request
from pygridplan.scoring.score import score_plan
from test_request import BASIC_PROGRAM


def _ranking(name):
    """Alternativas da maior nota para a menor."""
    catalog, request = load_catalog(), load_request(BASIC_PROGRAM.parent / f"{name}.json")
    notes = {}
    for n in range(1, 5):
        plan = frozen_plan(name, n)
        notes[n] = score_plan(plan, request.model_copy(update={"site": plan.site}), catalog).total
    return sorted(notes, key=lambda n: -notes[n])


def test_three_bedroom_first_place():
    assert _ranking("three-bedroom")[0] == 1


def test_three_bedroom_order_of_the_plans_that_follow_the_rules():
    # a alt-2 tem dois banheiros sem parede externa: pela DEC-0146, o gerador não a propõe mais
    assert [n for n in _ranking("three-bedroom") if n != 2] == [1, 3, 4]


def test_small_lot_best_two():
    # o corredor de ponta a ponta (alt-1) e a sala sem janela possível (alt-3) ficam atrás
    assert set(_ranking("small-lot")[:2]) == {2, 4}


@pytest.mark.xfail(strict=True, reason="a alt-4 é igual ou melhor que a alt-2 em todas as medidas: nenhum peso inverte")
def test_small_lot_first_place():
    assert _ranking("small-lot")[0] == 2


@pytest.mark.xfail(strict=True, reason="a sala da alt-3 só tem parede na divisa, sem janela possível (art. 1.301)")
def test_small_lot_last_place():
    assert _ranking("small-lot")[-1] == 1


@pytest.mark.xfail(strict=True, reason="a alt-2 tem dois banheiros sem parede externa, e a janela vem primeiro (DEC-0146)")
def test_three_bedroom_last_place():
    assert _ranking("three-bedroom")[-1] == 4
