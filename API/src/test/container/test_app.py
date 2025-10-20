
import subprocess
import pytest
import os
import requests
from testcontainers.core.container import DockerContainer
from testcontainers.core.waiting_utils import wait_for_logs

subprocess.run([
    "docker", "build", 
    "-t", "api_todo_rd:test",  # Tag dell'immagine
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")  # Path al Dockerfile
], check=True)

@pytest.fixture(scope="session")
def app_container():
    """Container riutilizzato per tutti i test"""
    container = DockerContainer(
        image="api_todo_rd:test",
    ).with_bind_ports(80, 8000)

    container.start()
    
    wait_for_logs(container, "Uvicorn running", timeout=30)

    yield container
    
    container.stop()

def test_live(app_container):
    response = requests.get("http://localhost:8000/")
    assert response.status_code == 200

def test_fulluse(app_container):
    api_base_url = "http://localhost:8000/"

    list = {"name": "anime", "color": "purple", "pinColor": "green", "pinShape": "circle"}
    response = requests.post(api_base_url+"lists", json=list)
    assert response.status_code == 200
    list["id"] = response.json()["id"]

    response = requests.get(api_base_url+f"lists/{list["id"]}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == list["name"]
    assert data["color"] == list["color"]
    assert data["pinColor"] == list["pinColor"]
    assert data["pinShape"] == list["pinShape"]

    list["name"] = "film"
    list["color"] = "yellow"
    list["pinColor"] = "green"
    list["pinShape"] = "square"
    response = requests.put(api_base_url+f"lists/{list["id"]}", 
                            json={"name": "film", "color": "yellow", "pinColor": "green", "pinShape": "square"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == list["name"]
    assert data["color"] == list["color"]
    assert data["pinColor"] == list["pinColor"]
    assert data["pinShape"] == list["pinShape"]

    item = {"text": "Inception", "state": "ToDo", "list_id":list["id"]}
    response = requests.post(api_base_url+"items", json=item)
    assert response.status_code == 200
    item["id"] = response.json()["id"]

    response = requests.get(api_base_url+f"items/{item["id"]}")
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == item["text"]
    assert data["state"] == item["state"]
    assert data["list_id"] == item["list_id"]

    item["text"] = "Black Knight"
    item["state"] = "In corso"
    response = requests.put(api_base_url+f"items/{item["id"]}", 
                            json={"text": "Black Knight", "state": "In corso"})
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == item["text"]
    assert data["state"] == item["state"]
    assert data["list_id"] == item["list_id"]

    response = requests.delete(api_base_url+f"items/{item["id"]}")
    response = requests.get(api_base_url+f"items/{item["id"]}")
    assert response.status_code == 404

    response = requests.delete(api_base_url+f"lists/{list["id"]}")
    response = requests.get(api_base_url+f"lists/{list["id"]}")
    assert response.status_code == 404

