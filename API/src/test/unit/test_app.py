from fastapi.testclient import TestClient
from api.app import app, List, Item, get_session
import pytest
from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool

@pytest.fixture
def client():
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

    with TestClient(app) as client:
        yield client
    
    app.dependency_overrides.clear()

def test_live(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["live"] == "Hello World"

def test_create_list(client):
    response = client.post(
        "/lists",
        json={"name" : "film", "color" : "blue"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "film"
    assert data["color"] == "blue"
    assert "id" in data

def test_get_lists(client):
    list1 = {"name" : "film", "color" : "blue"}
    list2 = {"name" : "anime", "color" : "purple"}
    client.post(
        "/lists",
        json=list1
    )
    client.post(
        "/lists",
        json=list2
    )

    response = client.get("/lists")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert "id" in data[0]
    assert data[0]["name"] == "film"
    assert data[0]["color"] == "blue"
    assert "id" in data[1]
    assert data[1]["name"] == "anime"
    assert data[1]["color"] == "purple"
    
def test_get_list(client):
    response = client.post(
        "/lists",
        json={"name" : "film", "color" : "blue"}
    )
    id = response.json()["id"]

    response = client.get(f"/lists/{id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == id
    assert data["name"] == "film"
    assert data["color"] == "blue"


def test_update_list(client):
    list = {"name" : "film", "color" : "blue"}
    response = client.post(
        "/lists",
        json=list
    )
    id = response.json()["id"]

    u_list = {"name" : "anime", "color" : "purple"}

    response = client.put(f"/lists/{id}", json=u_list)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == id
    assert data["name"] == "anime"
    assert data["color"] == "purple"

def test_delete_list(client):
    list = {"name" : "film", "color" : "blue"}
    response = client.post(
        "/lists",
        json=list
    )
    id = response.json()["id"]

    response = client.delete(f"/lists/{id}")
    assert response.status_code == 200
    response = client.get(f"/lists/{id}")
    assert response.status_code == 404
