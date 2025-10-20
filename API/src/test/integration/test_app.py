from fastapi.testclient import TestClient
from api.app import app, get_session
from api.models.list import ListTable
from api.models.item import ItemState, ItemTable
import pytest
from sqlalchemy.orm.exc import ObjectDeletedError
from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool

#region fixtures
@pytest.fixture
def session():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)

    def get_session_ovverride():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_session_ovverride

    with Session(engine) as session:
        yield session
    
    app.dependency_overrides.clear()

@pytest.fixture
def client(session):
    with TestClient(app) as client:
        yield client
#endregion fixtures

#region population fixture
@pytest.fixture
def lists(session):
    lists = [
        ListTable(name="film", color="blue", pinColor="green", pinShape="circle"), 
        ListTable(name="anime", color="purple", pinColor="orange", pinShape="square")
    ]

    session.add(lists[0])
    session.add(lists[1])
    session.commit()

    return lists

@pytest.fixture
def items(session, lists):
    items = [
        ItemTable(text="Inception", state=ItemState.TODO, list_id=lists[0].id), 
        ItemTable(text="Matrix", state=ItemState.TODO, list_id=lists[0].id),
        ItemTable(text="Attack on Titan", state=ItemState.TODO, list_id=lists[1].id),
        ItemTable(text="Bleach", state=ItemState.TODO, list_id=lists[1].id),
    ]

    session.add(items[0])
    session.add(items[1])
    session.add(items[2])
    session.add(items[3])
    session.commit()

    return items
#endregion population fixture

#region test list endpoints
def test_create_list(client, session):
    list = {"name" : "film", "color" : "blue", "pinColor": "yellow", "pinShape": "circle"}
    response = client.post("/lists", json=list)

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == list["name"]
    assert data["color"] == list["color"]
    assert data["pinColor"] == list["pinColor"]
    assert data["pinShape"] == list["pinShape"]
    assert "id" in data
    
    d = session.get(ListTable, data["id"])
    assert data["name"] == d.name
    assert data["color"] == d.color
    assert data["pinColor"] == d.pinColor
    assert data["pinShape"] == d.pinShape

def test_get_lists(client, lists):
    response = client.get("/lists")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == len(lists)
    assert "id" in data[0]
    assert data[0]["name"] == lists[0].name
    assert data[0]["color"] == lists[0].color
    assert data[0]["pinColor"] == lists[0].pinColor
    assert data[0]["pinShape"] == lists[0].pinShape
    assert "id" in data[1]
    assert data[1]["name"] == lists[1].name
    assert data[1]["color"] == lists[1].color
    assert data[1]["pinColor"] == lists[1].pinColor
    assert data[1]["pinShape"] == lists[1].pinShape
    
def test_get_list(client, lists):
    list = lists[0]

    response = client.get(f"/lists/{list.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == list.name
    assert data["color"] == list.color
    assert data["pinColor"] == list.pinColor
    assert data["pinShape"] == list.pinShape

def test_get_list_404(client):
    response = client.get("/lists/1")
    assert response.status_code == 404

def test_update_list(client, session, lists):
    list = lists[0]
    u_list = {"name" : "spesa", "color" : "yellow"}

    response = client.put(f"/lists/{list.id}", json=u_list)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == u_list["name"]
    assert data["color"] == u_list["color"]

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == u_list["name"]
    assert d.color == u_list["color"]

def test_update_list_no_name(client, session, lists):
    list = lists[0]
    u_list = {
        "color": "yellow",
        "pinColor": "green",
        "pinShape": "square"
    }

    response = client.put(f"/lists/{list.id}", json=u_list)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == list.name
    assert data["color"] == u_list["color"]
    assert data["pinColor"] == u_list["pinColor"]
    assert data["pinShape"] == u_list["pinShape"]

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == list.name
    assert d.color == u_list["color"]
    assert d.pinColor == u_list["pinColor"]
    assert d.pinShape == u_list["pinShape"]

def test_update_list_no_color(client, session, lists):
    list = lists[0]
    u_list = {
        "name": "spesa",
        "pinColor": "green",
        "pinShape": "square"
    }

    response = client.put(f"/lists/{list.id}", json=u_list)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == u_list["name"]
    assert data["color"] == list.color
    assert data["pinColor"] == u_list["pinColor"]
    assert data["pinShape"] == u_list["pinShape"]

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == u_list["name"]
    assert d.color == list.color
    assert d.pinColor == u_list["pinColor"]
    assert d.pinShape == u_list["pinShape"]

def test_update_list_no_pinColor(client, session, lists):
    list = lists[0]
    u_list = {
        "name": "spesa",
        "color": "orange",
        "pinShape": "square"
    }

    response = client.put(f"/lists/{list.id}", json=u_list)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == u_list["name"]
    assert data["color"] == u_list["color"]
    assert data["pinColor"] == list.pinColor
    assert data["pinShape"] == u_list["pinShape"]

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == u_list["name"]
    assert d.color == u_list["color"]
    assert d.pinColor == list.pinColor
    assert d.pinShape == u_list["pinShape"]

def test_update_list_no_pinShape(client, session, lists):
    list = lists[0]
    u_list = {
        "name": "spesa",
        "color": "pink",
        "pinColor": "green"
    }

    response = client.put(f"/lists/{list.id}", json=u_list)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == u_list["name"]
    assert data["color"] == u_list["color"]
    assert data["pinColor"] == u_list["pinColor"]
    assert data["pinShape"] == list.pinShape

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == u_list["name"]
    assert d.color == u_list["color"]
    assert d.pinColor == u_list["pinColor"]
    assert d.pinShape == list.pinShape

def test_update_list_no_data(client, session, lists):
    list = lists[0]
    u_list = {}

    response = client.put(f"/lists/{list.id}", json=u_list)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == list.name
    assert data["color"] == list.color
    assert data["pinColor"] == list.pinColor
    assert data["pinShape"] == list.pinShape

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == list.name
    assert d.color == list.color
    assert d.pinColor == list.pinColor
    assert d.pinShape == list.pinShape

def test_update_list_no_json(client, session, lists):
    list = lists[0]

    response = client.put(f"/lists/{list.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == list.name
    assert data["color"] == list.color
    assert data["pinColor"] == list.pinColor
    assert data["pinShape"] == list.pinShape

    session.expire_all()
    d = session.get(ListTable, list.id)
    assert d.name == list.name
    assert d.color == list.color
    assert d.pinColor == list.pinColor
    assert d.pinShape == list.pinShape

def test_update_list_404(client):
    response = client.put(
        "/lists/1", 
        json={"name": "film", "color": "blue"}
    )
    assert response.status_code == 404

def test_delete_list(client, session, lists):
    list = lists[0]

    response = client.delete(f"/lists/{list.id}")
    assert response.status_code == 200

    session.expire_all()
    with pytest.raises(ObjectDeletedError):
        session.get(ListTable, list.id)

def test_delete_list_404(client):
    response = client.delete("/lists/1")
    assert response.status_code == 404
#endregion test list endpoints

#region test item endpoints
def test_get_items(client, items):
    response = client.get(f"/items")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == len(items)
    assert data[0]["id"] == items[0].id
    assert data[0]["text"] == items[0].text
    assert data[0]["state"] == items[0].state
    assert data[0]["list_id"] == items[0].list_id
    assert data[1]["id"] == items[1].id
    assert data[1]["text"] == items[1].text
    assert data[1]["state"] == items[1].state
    assert data[1]["list_id"] == items[1].list_id
    assert data[2]["id"] == items[2].id
    assert data[2]["text"] == items[2].text
    assert data[2]["state"] == items[2].state
    assert data[2]["list_id"] == items[2].list_id
    assert data[3]["id"] == items[3].id
    assert data[3]["text"] == items[3].text
    assert data[3]["state"] == items[3].state
    assert data[3]["list_id"] == items[3].list_id

def test_get_items_list(client, items):
    items = [items[0], items[1]]
    
    response = client.get(f"/items?list_id={items[0].list_id}")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == len(items)
    assert data[0]["id"] == items[0].id
    assert data[0]["text"] == items[0].text
    assert data[0]["state"] == items[0].state
    assert data[0]["list_id"] == items[0].list_id
    assert data[1]["id"] == items[1].id
    assert data[1]["text"] == items[1].text
    assert data[1]["state"] == items[1].state
    assert data[1]["list_id"] == items[1].list_id

def test_get_items_list_404(client):
    response = client.get("/items?list_id=1")
    assert response.status_code == 404

def test_get_item(client, items):
    item = items[0]

    response = client.get(f"/items/{item.id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item.id
    assert data["text"] == item.text
    assert data["state"] == item.state
    assert data["list_id"] == item.list_id

def test_get_item_404(client):
    response = client.get("/items/1")
    assert response.status_code == 404

def test_create_item(client, session, lists):
    item = {"text": "Inception", "state": ItemState.TODO, "list_id": lists[0].id}
    response = client.post("/items", json=item)

    assert response.status_code == 200

    data = response.json()
    assert data["text"] == item["text"]
    assert data["state"] == item["state"]
    assert data["list_id"] == item["list_id"]
    assert "id" in data

    d = session.get(ItemTable, data["id"])
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_create_item_422(client):
    item = {"text": "Inception", "state": ItemState.TODO, "list_id": 1}
    response = client.post("/items", json=item)

    assert response.status_code == 422

def test_update_item(client, session, lists, items):
    item = items[0]
    u_item = {"text": "black knight", "state": ItemState.IN_PROGRESS, "list_id": lists[1].id}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == u_item["text"]
    assert data["state"] == u_item["state"]
    assert data["list_id"] == u_item["list_id"]

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_text(client, session, lists, items):
    item = items[0]
    u_item = {"state": ItemState.IN_PROGRESS, "list_id": lists[1].id}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == item.text
    assert data["state"] == u_item["state"]
    assert data["list_id"] == u_item["list_id"]

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_state(client, session, lists, items):
    item = items[0]
    u_item = {"text": "black knight", "list_id": lists[1].id}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == u_item["text"]
    assert data["state"] == item.state
    assert data["list_id"] == u_item["list_id"]

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_list_id(client, session, items):
    item = items[0]
    u_item = {"text": "black knight", "state": ItemState.IN_PROGRESS}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == u_item["text"]
    assert data["state"] == u_item["state"]
    assert data["list_id"] == item.list_id

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_text_no_state(client, session, lists, items):
    item = items[0]
    u_item = {"list_id": lists[1].id}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == item.text
    assert data["state"] == item.state
    assert data["list_id"] == u_item["list_id"]

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_text_no_list_id(client, session, items):
    item = items[0]
    u_item = {"state": ItemState.IN_PROGRESS}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == item.text
    assert data["state"] == u_item["state"]
    assert data["list_id"] == item.list_id

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_state_no_list_id(client, session, items):
    item = items[0]
    u_item = {"text": "black knight"}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == u_item["text"]
    assert data["state"] == item.state
    assert data["list_id"] == item.list_id

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_data(client, session, items):
    item = items[0]
    u_item = {}

    response = client.put(f"/items/{item.id}", json=u_item)
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == item.text
    assert data["state"] == item.state
    assert data["list_id"] == item.list_id

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_no_json(client, session, items):
    item = items[0]

    response = client.put(f"/items/{item.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["text"] == item.text
    assert data["state"] == item.state
    assert data["list_id"] == item.list_id

    session.expire_all()
    d = session.get(ItemTable, item.id)
    assert data["text"] == d.text
    assert data["state"] == d.state
    assert data["list_id"] == d.list_id

def test_update_item_404(client, lists):
    response = client.put(
        "/items/1",
        json={"text": "black knight", "state": "in corso", "list_id": lists[1].id}
    )
    assert response.status_code == 404

def test_delete_item(client, session, items):
    item = items[0]

    response = client.delete(f"/items/{item.id}")
    assert response.status_code == 200

    session.expire_all()
    with pytest.raises(ObjectDeletedError):
        session.get(ItemTable, item.id)

def test_delete_404(client):
    response = client.delete("/items/1")
    assert response.status_code == 404
#endregion test item endpoints