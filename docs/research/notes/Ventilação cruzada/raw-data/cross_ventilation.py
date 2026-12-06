"""Potencial de ventilação cruzada direta nas plantas geradas (S12, medição exploratória).

Conta, por planta, os cômodos com `window_need: required` (sala e quartos) que têm parede onde a
lei permite janela (`window_sides`, 1,50 m da divisa ou para a rua) em 2 fachadas, e quantos
desses as têm em fachadas opostas. Mede só o potencial: portas e janelas reais são do M4.

Uso, da raiz do repositório:
    PYTHONPATH=src python "docs/research/notes/Ventilação cruzada/raw-data/cross_ventilation.py" out/calibration-2
"""
import json
import sys
from pathlib import Path

from pygridplan.model.catalog import load_catalog
from pygridplan.model.plan import load_plan
from pygridplan.model.site_defaults import load_site_defaults
from pygridplan.model.walls import window_sides

OPPOSITE = (frozenset({"left", "right"}), frozenset({"front", "back"}))


def measure(root: Path) -> list[dict]:
    catalog, defaults = load_catalog(), load_site_defaults()
    min_distance = defaults.window_min_distance_mm
    rows = []
    for request in sorted(p for p in root.iterdir() if p.is_dir()):
        for path in sorted(request.glob("alt-*.json")):
            plan = load_plan(path)
            facades: set[str] = set()
            for room in plan.rooms:
                sides = window_sides(room, plan, min_distance)
                facades |= sides
                if catalog.get(room.type).window_need == "required":
                    rows.append({"request": request.name, "plan": path.stem, "room": room.id,
                                 "type": room.type, "window_sides": sorted(sides),
                                 "two_facades": len(sides) >= 2,
                                 "opposite": any(o <= sides for o in OPPOSITE)})
            rows.append({"request": request.name, "plan": path.stem, "room": None,
                         "house_facades": sorted(facades)})
    return rows


if __name__ == "__main__":
    for row in measure(Path(sys.argv[1])):
        print(json.dumps(row, ensure_ascii=False))
