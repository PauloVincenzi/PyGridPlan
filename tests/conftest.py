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
