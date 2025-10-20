import os
import subprocess
import time
import pymysql
import pytest
import requests
from testcontainers.compose import DockerCompose

subprocess.run([
    "docker", "compose", 
    "-f", os.path.join(os.path.dirname(os.path.abspath(__file__)), "docker-compose.test.yaml"),  # Path al docker-compose.yaml
    "build", "--no-cache"
], check=True)

@pytest.fixture(scope="session")
def app():
    compose = DockerCompose(os.path.dirname(os.path.abspath(__file__)), compose_file_name="docker-compose.test.yaml")

    compose.start()

    start = time.time()
    live = False
    while time.time() - start < 60:
        try:
            response = requests.get("http://localhost:9000/")
            if response.status_code == 200:
                live = True
                break
        except requests.exceptions.RequestException:
            pass
        time.sleep(1)
    if live is False: 
        raise TimeoutError("Timeout waiting for HTTP endpoint http://localhost:9000/")

    yield compose
    
    compose.stop()

@pytest.fixture
def db_connection(app):
    connection = pymysql.connect(
        host='localhost',
        port=9001,
        user='user',
        password='user',
        database='todo',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    yield connection
    
    connection.close()

def test_database_list_table(app, db_connection):
    with db_connection.cursor() as cursor:
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        table_names = [list(t.values())[0] for t in tables]
        
        assert 'listtable' in table_names or 'ListTable' in table_names

        table_name = "listtable" if "listtable" in table_names else "ListTable"

        cursor.execute(f"DESCRIBE {table_name}")
        columns_info = cursor.fetchall()
        cols = [col['Field'] for col in columns_info]

        assert "id" in cols
        assert "name" in cols
        assert "color" in cols
        assert "pinColor" in cols or "pincolor" in cols
        assert "pinShape" in cols or "pinshape" in cols

def test_database_item_table(app, db_connection):
    with db_connection.cursor() as cursor:
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        table_names = [list(t.values())[0] for t in tables]

        assert 'itemtable' in table_names or 'ItemTable' in table_names

        table_name = "itemtable" if "itemtable" in table_names else "ItemTable"
        
        cursor.execute(f"DESCRIBE {table_name}")
        columns_info = cursor.fetchall()
        cols = [col['Field'] for col in columns_info]

        assert "id" in cols
        assert "text" in cols
        assert "state" in cols
        assert "list_id" in cols

def test_api_live(app):
    response = requests.get("http://localhost:9000/")
    assert response.status_code == 200

def test_fulluse(app, db_connection):
    api_base_url = "http://localhost:9000/"

    with db_connection.cursor() as cursor:
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        table_names = [list(t.values())[0] for t in tables]

    list_data = {"name": "anime", "color": "purple", "pinColor": "green", "pinShape": "square"}
    response = requests.post(api_base_url+"lists", json=list_data)
    assert response.status_code == 200
    list_data["id"] = response.json()["id"]
    db_connection.commit()

    response = requests.get(api_base_url+f"lists/{list_data["id"]}")
    assert response.status_code == 200
    
    with db_connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM {"listtable" if "listtable" in table_names else "ListTable"} " +
            f"WHERE id = {list_data["id"]}"
        )
        db_list = cursor.fetchone()
    assert db_list["name"] == list_data["name"]
    assert db_list["color"] == list_data["color"]
    assert db_list["pinColor"] == list_data["pinColor"]
    assert db_list["pinShape"] == list_data["pinShape"]

    list_data["name"] = "film"
    list_data["color"] = "yellow"
    response = requests.put(api_base_url+f"lists/{list_data["id"]}", 
                            json={"name": "film", "color": "yellow"})
    assert response.status_code == 200
    db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM {"listtable" if "listtable" in table_names else "ListTable"} " +
            f"WHERE id = {list_data["id"]}"
        )
        db_list = cursor.fetchone()
    assert db_list["name"] == list_data["name"]
    assert db_list["color"] == list_data["color"]
    assert db_list["pinColor"] == list_data["pinColor"]
    assert db_list["pinShape"] == list_data["pinShape"]

    item = {"text": "Inception", "state": "ToDo", "list_id":list_data["id"]}
    response = requests.post(api_base_url+"items", json=item)
    assert response.status_code == 200
    item["id"] = response.json()["id"]
    db_connection.commit()
    
    response = requests.get(api_base_url+f"items/{item["id"]}")
    assert response.status_code == 200

    with db_connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM {"itemtable" if "itemtable" in table_names else "ItemTable"} " +
            f"WHERE id = {item["id"]}"
        )
        db_item = cursor.fetchone()
    assert db_item["text"] == item["text"]
    assert db_item["state"] == item["state"]
    assert db_item["list_id"] == item["list_id"]

    item["text"] = "Black Knight"
    item["state"] = "In corso"
    response = requests.put(api_base_url+f"items/{item["id"]}", 
                            json={"text": "Black Knight", "state": "In corso"})
    assert response.status_code == 200
    db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM {"itemtable" if "itemtable" in table_names else "ItemTable"} " +
            f"WHERE id = {item["id"]}"
        )
        db_item = cursor.fetchone()
    assert db_item["text"] == item["text"]
    assert db_item["state"] == item["state"]
    assert db_item["list_id"] == item["list_id"]

    response = requests.delete(api_base_url+f"items/{item["id"]}")
    assert response.status_code == 200
    db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM {"itemtable" if "itemtable" in table_names else "ItemTable"} " +
            f"WHERE id = {item["id"]}"
        )
        assert len(cursor.fetchall()) == 0

    response = requests.delete(api_base_url+f"lists/{list_data["id"]}")
    assert response.status_code == 200
    db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM {"listtable" if "listtable" in table_names else "ListTable"} " +
            f"WHERE id = {list_data["id"]}"
        )
        assert len(cursor.fetchall()) == 0