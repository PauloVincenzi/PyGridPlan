from pathlib import Path

import pytest
from pydantic import ValidationError

from conftest import BASIC_HOUSE
from pygridplan.model.plan import Site, load_plan
from pygridplan.model.request import FurnitureOverrides, Relation, Request, RoomRequest, load_request

BASIC_PROGRAM = Path(__file__).parent / "fixtures" / "requests" / "basic-program.json"
SITE = Site(width_mm=10000, depth_mm=10000)
ROOMS = (RoomRequest(id="a", type="sala"), RoomRequest(id="b", type="cozinha"))


def test_load_basic_program():
    req = load_request(BASIC_PROGRAM)
    assert len(req.rooms) == 8
    assert len(req.relations) == 5
    assert req.site.north == "back"


def test_relation_to_unknown_room_rejected():
    with pytest.raises(ValidationError):
        Request(site=SITE, rooms=ROOMS, relations=(Relation(a="a", b="x", kind="near", intensity=3),))


def test_self_relation_rejected():
    with pytest.raises(ValidationError):
        Request(site=SITE, rooms=ROOMS, relations=(Relation(a="a", b="a", kind="near", intensity=3),))


def test_duplicate_pair_rejected():
    rels = (Relation(a="a", b="b", kind="near", intensity=3), Relation(a="b", b="a", kind="far", intensity=1))
    with pytest.raises(ValidationError):
        Request(site=SITE, rooms=ROOMS, relations=rels)


@pytest.mark.parametrize("intensity", [0, 6])
def test_intensity_out_of_range_rejected(intensity):
    with pytest.raises(ValidationError):
        Relation(a="a", b="b", kind="near", intensity=intensity)


def test_basic_house_still_loads():
    assert load_plan(BASIC_HOUSE).site.north is None


def test_request_furniture_defaults():
    req = Request(site=SITE, rooms=ROOMS)
    assert req.furniture_profile == "ergonomico"
    assert req.furniture_rule == "enforce"
    assert req.furniture_overrides == FurnitureOverrides()
    assert req.furniture_overrides.clearances == {}
    assert req.furniture_overrides.items == {}
    assert req.furniture_overrides.room_min_width == {}
    assert ROOMS[0].furniture is None


def test_room_furniture_accepts_set_id_list_or_empty():
    assert RoomRequest(id="q", type="quarto", furniture="quarto_duplo").furniture == "quarto_duplo"
    assert RoomRequest.model_validate({"id": "q", "type": "quarto", "furniture": ["cama_king", "criado_mudo"]}).furniture == ("cama_king", "criado_mudo")
    empty = RoomRequest.model_validate({"id": "q", "type": "quarto", "furniture": []})
    assert empty.furniture == ()
    assert empty.furniture is not None


@pytest.mark.parametrize(
    "overrides",
    [{"items": {"cama_casal": {"w": 0, "d": 1900}}}, {"clearances": {"lateral_cama": -1}}, {"room_min_width": {"quarto": 0}}],
)
def test_furniture_overrides_reject_non_positive_sizes(overrides):
    with pytest.raises(ValidationError):
        FurnitureOverrides.model_validate(overrides)
