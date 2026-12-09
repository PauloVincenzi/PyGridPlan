"""Modelo de mobiliário: perfis com fallback, personalização e conjunto de cada cômodo (design 4, 6, 9)."""

import pytest

from pygridplan.model.furniture import (
    FreeZone,
    load_furniture,
    profile_label,
    room_specs,
    set_spec,
)
from pygridplan.model.plan import Site
from pygridplan.model.request import FurnitureOverrides, ItemSize, Request, RoomRequest

DATA = load_furniture()
SITE = Site(width_mm=10000, depth_mm=10000)


def request(*rooms: tuple[str, str] | tuple[str, str, object], **kw) -> Request:
    return Request(
        site=SITE,
        rooms=tuple(RoomRequest(id=r[0], type=r[1], **({"furniture": r[2]} if len(r) == 3 else {})) for r in rooms),
        **kw,
    )


def ids(spec) -> list[str]:
    return [i.id for i in spec.items]


def item(spec, item_id):
    return next(i for i in spec.items if i.id == item_id)


def test_profile_fallback_resolves_missing_values():
    ergo = dict(item(set_spec("cozinha", "ergonomico", DATA), "pia").zones)
    assert ergo["front"] == 850
    assert dict(item(set_spec("quarto_casal", "ergonomico", DATA), "cama_casal").zones)["left"] == 600
    folgado = set_spec("quarto_duplo", "folgado", DATA)
    low = FurnitureOverrides(clearances={"lateral_cama": 100})
    assert item(set_spec("quarto_duplo", "folgado", DATA, low), "cama_solteiro").side_zone == 600  # entre_camas, do ergonômico
    assert item(folgado, "cama_solteiro").side_zone == 910  # max(lateral 910, entre_camas 600 do ergonômico)
    only_pair = set_spec("quarto_duplo", "mcmv", DATA)
    assert item(only_pair, "cama_solteiro").side_zone == 800  # max(500, 800)


def test_missing_clearance_means_no_zone():
    assert "front" not in dict(item(set_spec("banheiro", "nbr", DATA), "box").zones)
    assert dict(item(set_spec("banheiro", "ergonomico", DATA), "box").zones)["front"] == 600


def test_mcmv_profile_uses_its_own_sizes_and_free_zones():
    solteiro = set_spec("quarto_solteiro", "mcmv", DATA)
    assert item(solteiro, "cama_solteiro").w == 900
    assert item(set_spec("quarto_solteiro", "nbr", DATA), "cama_solteiro").w == 800
    req = request(("b", "banheiro"), ("q", "quarto"), ("v", "varanda", ["poltrona"]), furniture_profile="mcmv")
    specs = room_specs(req, DATA)
    assert specs["b"].min_width == 1500
    assert FreeZone(1500, 1500) in specs["b"].free_zones
    assert FreeZone(1200, 1500) in specs["q"].free_zones
    assert specs["v"].free_zones == ()


def test_door_zone_depth_uses_door_front_or_circulation():
    depths = {p: set_spec("cozinha", p, DATA).door_depth for p in ("mcmv", "ergonomico", "nbr")}
    assert depths == {"mcmv": 1200, "ergonomico": 600, "nbr": 500}
    assert set_spec("cozinha", "nbr", DATA).door_width == 800
    assert set_spec("cozinha", "ergonomico", DATA).circulation == 600


def test_overrides_replace_profile_values():
    ov = FurnitureOverrides(
        clearances={"lateral_cama": 700},
        items={"guarda_roupa_casal": ItemSize(w=2100, d=600)},
        room_min_width={"cozinha": 2000},
    )
    req = request(("q1", "quarto"), ("c", "cozinha"), furniture_overrides=ov)
    specs = room_specs(req, DATA)
    assert dict(item(specs["q1"], "cama_casal").zones)["left"] == 700
    wardrobe = item(specs["q1"], "guarda_roupa_casal")
    assert (wardrobe.w, wardrobe.d) == (2100, 600)
    assert specs["c"].min_width == 2000


@pytest.mark.parametrize(
    "ov, furniture, missing",
    [
        (FurnitureOverrides(clearances={"folga_x": 1}), None, "folga_x"),
        (FurnitureOverrides(items={"item_x": ItemSize(w=1, d=1)}), None, "item_x"),
        (FurnitureOverrides(room_min_width={"tipo_x": 1}), None, "tipo_x"),
        (FurnitureOverrides(), "conjunto_x", "conjunto_x"),
        (FurnitureOverrides(), ("item_y",), "item_y"),
    ],
)
def test_unknown_ids_raise_portuguese_error(ov, furniture, missing):
    req = request(("q", "quarto", furniture) if furniture else ("q", "quarto"), furniture_overrides=ov)
    with pytest.raises(ValueError, match=missing):
        room_specs(req, DATA)
    with pytest.raises(ValueError, match="conjunto_x"):
        set_spec("conjunto_x", "nbr", DATA)


def test_non_positive_circulation_raises_portuguese_error():
    ov = FurnitureOverrides(clearances={"circulacao": 0})
    with pytest.raises(ValueError, match="circulação.*'quarto_casal'.*'nbr'"):
        set_spec("quarto_casal", "nbr", DATA, ov)
    with pytest.raises(ValueError, match="circulação.*'cozinha'.*'mcmv'"):
        room_specs(request(("c", "cozinha"), furniture_profile="mcmv", furniture_overrides=ov), DATA)


def test_explicit_list_counts_repeats():
    specs = room_specs(request(("q", "quarto", ["criado_mudo", "criado_mudo", "cama_casal"])), DATA)
    assert ids(specs["q"]) == ["criado_mudo", "criado_mudo", "cama_casal"]


def test_empty_list_skips_the_room():
    assert room_specs(request(("q", "quarto", []), ("c", "cozinha")), DATA).keys() == {"c"}


def test_bedrooms_follow_nbr_order():
    req = request(("a", "quarto"), ("b", "quarto"), ("s", "quarto_solteiro"), ("c", "quarto"), ("d", "quarto"))
    specs = room_specs(req, DATA)
    for room, set_id in [("a", "quarto_casal"), ("b", "quarto_duplo"), ("s", "quarto_solteiro"),
                         ("c", "quarto_solteiro"), ("d", "quarto_solteiro")]:
        assert specs[room] == set_spec(set_id, "ergonomico", DATA), room


def test_explicit_set_overrides_bedroom_order():
    specs = room_specs(request(("a", "quarto", "quarto_duplo"), ("b", "quarto")), DATA)
    assert specs["a"] == specs["b"] == set_spec("quarto_duplo", "ergonomico", DATA)


def test_seats_follow_beds():
    three = room_specs(request(("a", "quarto"), ("b", "quarto"), ("c", "quarto"), ("s", "sala")), DATA)
    assert ids(three["s"]) == ["sofa_3", "poltrona", "estante_tv", "sofa_2", "mesa_4"]
    two = room_specs(request(("a", "quarto"), ("b", "quarto"), ("s", "sala")), DATA)
    assert ids(two["s"])[:3] == ["sofa_3", "poltrona", "estante_tv"] and "sofa_2" not in ids(two["s"])
    many = room_specs(request(("a", "quarto"), ("b", "quarto"), ("c", "quarto"), ("d", "quarto"),
                              ("e", "quarto"), ("s", "sala")), DATA)
    assert ids(many["s"]).count("poltrona") == 2  # 2+2+1+1+1 = 7 leitos: 3+1+2 = 6, falta 1


def test_explicit_list_beds_count_toward_seats():
    req = request(("a", "quarto", ["cama_king", "cama_king", "cama_king"]), ("s", "sala"))
    assert "sofa_2" in ids(room_specs(req, DATA)["s"])


def test_program_without_bedrooms_keeps_base_living_set():
    s = room_specs(request(("s", "sala"), ("j", "sala_jantar")), DATA)["s"]
    assert ids(s) == ["sofa_3", "poltrona", "estante_tv"]


def test_dining_table_goes_to_living_room_without_dining_room():
    assert "mesa_4" in ids(room_specs(request(("s", "sala")), DATA)["s"])
    for other in ("sala_jantar", "copa"):
        assert "mesa_4" not in ids(room_specs(request(("s", "sala"), ("o", other)), DATA)["s"])


def test_explicit_list_in_living_room_gets_no_program_rules():
    req = request(("a", "quarto"), ("s", "sala", ["sofa_3"]))
    assert ids(room_specs(req, DATA)["s"]) == ["sofa_3"]


def test_types_without_set_are_not_checked():
    assert "e" not in room_specs(request(("e", "escritorio")), DATA)
    assert ids(room_specs(request(("e", "escritorio", ["mesa_4"])), DATA)["e"]) == ["mesa_4"]


def test_room_spec_is_hashable_and_comparable_by_value():
    a = room_specs(request(("q", "quarto")), DATA)["q"]
    b = room_specs(request(("z", "quarto")), DATA)["z"]
    assert a == b and hash(a) == hash(b)


def test_profile_label():
    req = request(("q", "quarto"), furniture_overrides=FurnitureOverrides(clearances={"lateral_cama": 700}))
    assert profile_label(req, DATA) == "Ergonômico · impor · 1 valor personalizado"
    ov = FurnitureOverrides(clearances={"lateral_cama": 700}, room_min_width={"cozinha": 2000})
    req = request(("q", "quarto"), furniture_rule="warn", furniture_profile="nbr", furniture_overrides=ov)
    assert profile_label(req, DATA) == "NBR 15575-1 (informativo) · só avisar · 2 valores personalizados"
    assert profile_label(request(("q", "quarto")), DATA) == "Ergonômico · impor"
