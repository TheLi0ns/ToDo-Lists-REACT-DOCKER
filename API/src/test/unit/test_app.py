from api.app import app
from fastapi.testclient import TestClient
from api.models.list import ListColor, check_color, ListPinShape, check_pinShape, ListPinColor, check_pinColor, ListUpdate
from api.models.item import ItemState, check_state
from pydantic_core import PydanticCustomError
import pytest

#region fixture
@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client
#endregion fixture

def test_live(client):
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["live"] == "Hello World"

#region list model
def test_List_check_color():
    valid_colors = {
        ListColor.RED: [ListColor.RED, "red", 0],
        ListColor.ORANGE: [ListColor.ORANGE, "orange", 1],
        ListColor.AMBER: [ListColor.AMBER, "amber", 2],
        ListColor.YELLOW: [ListColor.YELLOW, "yellow", 3],
        ListColor.LIME: [ListColor.LIME, "lime", 4],
        ListColor.GREEN: [ListColor.GREEN, "green", 5],
        ListColor.EMERALD: [ListColor.EMERALD, "emerald", 6],
        ListColor.TEAL: [ListColor.TEAL, "teal", 7],
        ListColor.CYAN: [ListColor.CYAN, "cyan", 8],
        ListColor.SKY: [ListColor.SKY, "sky", 9],
        ListColor.BLUE: [ListColor.BLUE, "blue", 10],
        ListColor.INDIGO: [ListColor.INDIGO, "indigo", 11],
        ListColor.VIOLET: [ListColor.VIOLET, "violet", 12],
        ListColor.PURPLE: [ListColor.PURPLE, "purple", 13],
        ListColor.FUCHSIA: [ListColor.FUCHSIA, "fuchsia", 14],
        ListColor.PINK: [ListColor.PINK, "pink", 15],
        ListColor.ROSE: [ListColor.ROSE, "rose", 16],
        ListColor.SLATE: [ListColor.SLATE, "slate", 17],
        ListColor.GRAY: [ListColor.GRAY, "gray", 18],
        ListColor.ZINC: [ListColor.ZINC, "zinc", 19],
        ListColor.NEUTRAL: [ListColor.NEUTRAL, "neutral", 20],
        ListColor.STONE: [ListColor.STONE, "stone", 21],
    }

    for (k, v) in valid_colors.items():
        c = check_color(v[0])
        assert c == k
        c = check_color(v[1])
        assert c == k
        c = check_color(v[2])
        assert c == k

def test_List_check_color_fail():
    invalid_colors = ["notacolor", 1010, "#ffffff"]

    for c in invalid_colors:
        c = check_color(c)
        assert c is None

def test_List_check_pinShape():
    valid_pinShape = {
        ListPinShape.SQUARE: [ListPinShape.SQUARE, "square", 0],
        ListPinShape.CIRCLE: [ListPinShape.CIRCLE, "circle", 1]
    }

    for (k, v) in valid_pinShape.items():
        s = check_pinShape(v[0])
        assert s == k
        s = check_pinShape(v[1])
        assert s == k
        s = check_pinShape(v[2])
        assert s == k

def test_List_check_pinShape_fail():
    invalid_pinShape = ["notashape", 10]

    for s in invalid_pinShape:
        s = check_pinShape(s)
        assert s is None

def test_List_check_pinColor():
    valid_pinColor = {
        ListPinColor.ORANGE: [ListPinColor.ORANGE, "orange", 0],
        ListPinColor.YELLOW: [ListPinColor.YELLOW, "yellow", 1],
        ListPinColor.GREEN: [ListPinColor.GREEN, "green", 2]        
    }

    for (k, v) in valid_pinColor.items():
        pc = check_pinColor(v[0])
        assert pc == k
        pc = check_pinColor(v[1])
        assert pc == k
        pc = check_pinColor(v[2])
        assert pc == k

def test_List_check_pinShape_fail():
    invalid_pinColor = ["notapincolor", 10]

    for pc in invalid_pinColor:
        pc = check_pinColor(pc)
        assert pc is None

#endregion list model

#region item model
def test_Item_check_state():
    valid_states = {
        ItemState.EMPTY: ItemState.EMPTY,
        ItemState.TODO: ItemState.TODO,
        ItemState.IN_PROGRESS: ItemState.index,
        ItemState.DONE: ItemState.DONE,
        ItemState.EMPTY: 0,
        ItemState.TODO: 1,
        ItemState.IN_PROGRESS: 2,
        ItemState.DONE: 3, 
        ItemState.EMPTY: "", 
        ItemState.TODO: "ToDo", 
        ItemState.IN_PROGRESS: "In corso", 
        ItemState.DONE: "Completato", 
        ItemState.TODO: "todo", 
        ItemState.IN_PROGRESS: "in corso",
        ItemState.DONE: "completato"
    }

    for (k, v) in valid_states.items():
        s = check_state(v)
        assert s == k

def test_item_state_validator_fail():
    invalid_states = [-1, 4, "notastate"]

    for s in invalid_states:
        s = check_state(s)
        assert s is None
#endregion item model