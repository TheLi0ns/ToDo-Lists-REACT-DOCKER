from fastapi.testclient import TestClient
from api.app import app, List, Item, get_session
import pytest
from sqlalchemy.orm.exc import ObjectDeletedError
from sqlmodel import SQLModel, Session, create_engine, select
from sqlalchemy.pool import StaticPool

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

@pytest.fixture
def lists(session):
    lists = [
        List(name="film", color="blue"), 
        List(name="anime", color="purple")
    ]

    session.add(lists[0])
    session.add(lists[1])
    session.commit()

    return lists

def test_live(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["live"] == "Hello World"

def test_create_list(client, session):
    response = client.post(
        "/lists",
        json={"name" : "film", "color" : "blue"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "film"
    assert data["color"] == "blue"
    assert "id" in data
    
    list = session.get(List, data["id"])
    assert data["id"] == list.id
    assert data["name"] == list.name
    assert data["color"] == list.color

def test_get_lists(client, lists):
    response = client.get("/lists")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == len(lists)
    assert "id" in data[0]
    assert data[0]["name"] == lists[0].name
    assert data[0]["color"] == lists[0].color
    assert "id" in data[1]
    assert data[1]["name"] == lists[1].name
    assert data[1]["color"] == lists[1].color
    
def test_get_list(client, lists):
    list = lists[0]

    response = client.get(f"/lists/{list.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == list.id
    assert data["name"] == list.name
    assert data["color"] == list.color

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
    d = session.get(List, list.id)
    assert d.name == u_list["name"]
    assert d.color == u_list["color"]

def test_update_list_404(client):
    response = client.put("/lists/1", json={"name": "film", "color": "blue"})
    assert response.status_code == 404

def test_delete_list(client, session, lists):
    list = lists[0]

    response = client.delete(f"/lists/{list.id}")
    assert response.status_code == 200

    session.expire_all()
    with pytest.raises(ObjectDeletedError):
        session.get(List, list.id)

def test_delete_list_404(client):
    response = client.delete("/lists/1")
    assert response.status_code == 404

