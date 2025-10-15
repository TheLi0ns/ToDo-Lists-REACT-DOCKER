from api.app import app
from fastapi.testclient import TestClient
from api.models.list import check_color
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
        "#0000FF": "blue",
        "#0000FF": (0, 0, 255),
        "#0000FF": "#0000FF",
        "#0000FF": "#0000ff",
        "#0000FF": "0000ff"
    }

    for (k, v) in valid_colors.items():
        c = check_color(v)
        assert c == k

def test_List_check_color_fail():
    invalid_colors = ["notacolor", 1010]

    for c in invalid_colors:
        with pytest.raises(PydanticCustomError):
            c = check_color(c)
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