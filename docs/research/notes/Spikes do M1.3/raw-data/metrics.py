"""Medidas de uma planta para os spikes do M1.3, sem solver: forma, fachada e ventilação cruzada.

Forma (design do M1.3, 7.1): sem recorte, largo ou comprido pela proporção 1,15 das medidas externas, e
"quase quadrada" no meio; com um recorte só, L (canto) ou U (meio de um lado); qualquer outro caso, "recortes".
Ventilação cruzada: cômodo com janela possível (`window_sides`, DEC-0166) em 2 fachadas, como o script de
docs/research/notes/Ventilação cruzada/raw-data/cross_ventilation.py.
"""
from pygridplan.model.catalog import CIRCULATION_TYPE, Catalog
from pygridplan.model.plan import Plan
from pygridplan.model.site_defaults import SiteDefaults
from pygridplan.model.walls import exterior_sides, window_sides
from pygridplan.scoring.score import bounding_box

RATIO = 1.15  # design do M1.3, 7.1 [X]
OPPOSITE = (frozenset({"left", "right"}), frozenset({"front", "back"}))


def void_regions(plan: Plan) -> list[frozenset[str]]:
    """Regiões da caixa envolvente sem cômodo (componentes conexos); de cada uma, os lados da caixa que ela toca."""
    xs = sorted({v for r in plan.rooms for v in (r.rect.x, r.rect.x2)})
    ys = sorted({v for r in plan.rooms for v in (r.rect.y, r.rect.y2)})
    free = {(i, j) for i in range(len(xs) - 1) for j in range(len(ys) - 1)
            if not any(r.rect.x <= xs[i] < r.rect.x2 and r.rect.y <= ys[j] < r.rect.y2 for r in plan.rooms)}
    regions = []
    while free:
        stack, cells = [free.pop()], set()
        while stack:
            i, j = stack.pop()
            cells.add((i, j))
            for nb in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if nb in free:
                    free.remove(nb)
                    stack.append(nb)
        touched = {"left": any(i == 0 for i, _ in cells), "right": any(i == len(xs) - 2 for i, _ in cells),
                   "front": any(j == 0 for _, j in cells), "back": any(j == len(ys) - 2 for _, j in cells)}
        regions.append(frozenset(s for s, hit in touched.items() if hit))
    return regions


def form(plan: Plan) -> str:
    regions = void_regions(plan)
    if not regions:
        box = bounding_box(plan)
        w, h = box.w + plan.wall_ext_mm, box.h + plan.wall_ext_mm
        return "largo" if w >= RATIO * h else "comprido" if h >= RATIO * w else "quase quadrada"
    if len(regions) == 1 and len(regions[0]) == 2 and regions[0] not in OPPOSITE:
        return "L"
    if len(regions) == 1 and len(regions[0]) == 1:
        return "U"
    return "recortes"


def measure(plan: Plan, catalog: Catalog, defaults: SiteDefaults) -> dict:
    distance = defaults.window_min_distance_mm
    box = bounding_box(plan)
    sides = {r.id: window_sides(r, plan, distance) for r in plan.rooms}

    def ventilation(ids: list[str]) -> dict:
        return {"rooms": len(ids), "two_facades": sum(len(sides[i]) >= 2 for i in ids),
                "opposite": sum(any(o <= sides[i] for o in OPPOSITE) for i in ids)}

    kinds = {r.id: catalog.get(r.type) for r in plan.rooms}
    # hipótese dos cantos (DEC-0180): o tipo do cômodo em cada canto da caixa (None: recorte)
    corners = [next((r.type for r in plan.rooms if r.rect.x <= x < r.rect.x2 and r.rect.y <= y < r.rect.y2), None)
               for x in (box.x, box.x2 - 1) for y in (box.y, box.y2 - 1)]
    return {
        "corners": corners,
        "form": form(plan), "box_mm": [box.w + plan.wall_ext_mm, box.h + plan.wall_ext_mm],
        "voids": len(void_regions(plan)),
        # design do M1.3, seção 1: cômodo sem nenhuma parede externa, fora a circulação
        "interior": sorted(r.id for r in plan.rooms if r.type != CIRCULATION_TYPE and not exterior_sides(r, plan)),
        "no_window": sorted(i for i, k in kinds.items() if k.window_need and not sides[i]),
        "prolonged": ventilation([i for i, k in kinds.items() if k.stay == "prolonged"]),
        "required": ventilation([i for i, k in kinds.items() if k.window_need == "required"]),  # sala e quartos
        # mínimo proposto para um aviso (DEC-0180, proposta do agente): a sala e ao menos um quarto com 2 fachadas
        "min_cross": all(any(len(sides[r.id]) >= 2 for r in plan.rooms if r.type in group)
                         for group in (("sala",), ("quarto", "quarto_solteiro"))
                         if any(r.type in group for r in plan.rooms)),
    }
