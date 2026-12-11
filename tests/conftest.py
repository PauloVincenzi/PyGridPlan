from functools import cache
from pathlib import Path

import pytest

BASIC_HOUSE = Path(__file__).parent / "fixtures" / "plans" / "basic-house.json"


@pytest.fixture
def basic_house():
    from pygridplan.model.plan import load_plan

    return load_plan(BASIC_HOUSE)


def frozen_plan(request_name, n):
    """Planta da S08 conferida pelo responsável (alternativa n), congelada: os rankings dele se referem a ela."""
    from pygridplan.model.plan import load_plan

    return load_plan(BASIC_HOUSE.parent / "s08-calibration" / request_name / f"alt-{n}.json")


@pytest.fixture(autouse=True, scope="session")
def _staircase_cache_in_tmp(tmp_path_factory):
    """A escada grava cache em disco: nos testes, numa pasta temporária que começa vazia, e nunca no out/. A variável de
    ambiente leva a mesma pasta aos subprocessos (a CLI rodada por subprocess)."""
    import pygridplan.validation.furniture as oracle

    cache = tmp_path_factory.mktemp("staircase-cache")
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(oracle, "CACHE_DIR", cache)
        mp.setenv("PYGRIDPLAN_CACHE_DIR", str(cache))
        yield


@cache
def bench_alternatives(request_name):
    """As 4 alternativas de um pedido da bancada, geradas uma vez só por execução da suíte (casa grande: minutos)."""
    from pygridplan.generators.cpsat import generate_alternatives
    from pygridplan.model.catalog import load_catalog
    from pygridplan.model.request import load_request

    request = load_request(BASIC_HOUSE.parent.parent / "requests" / f"{request_name}.json")
    return request, generate_alternatives(request, load_catalog(), k=4)
