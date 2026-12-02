import logging
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
log = logging.getLogger(__name__)


def test_get_post():
    log.info("GET /posts/1")
    r = requests.get(f"{BASE_URL}/posts/1")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    assert {"userId", "id", "title", "body"} <= data.keys()


def test_get_post_inexistente():
    log.info("GET /posts/99999 (escenario de error)")
    r = requests.get(f"{BASE_URL}/posts/99999")
    assert r.status_code == 404


def test_create_post():
    log.info("POST /posts")
    payload = {"title": "Prueba QA", "body": "Contenido", "userId": 1}
    r = requests.post(f"{BASE_URL}/posts", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == payload["title"]
    assert "id" in data


def test_delete_post():
    log.info("DELETE /posts/1")
    r = requests.delete(f"{BASE_URL}/posts/1")
    assert r.status_code == 200


def test_encadenamiento_usuario_y_post():
    log.info("GET /users/1 y luego POST con su id")
    user = requests.get(f"{BASE_URL}/users/1").json()
    payload = {"title": "Post encadenado", "body": "Texto", "userId": user["id"]}
    r = requests.post(f"{BASE_URL}/posts", json=payload)
    assert r.status_code == 201
    assert r.json()["userId"] == user["id"]