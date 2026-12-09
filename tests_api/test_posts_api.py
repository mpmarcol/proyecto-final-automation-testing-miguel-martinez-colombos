# tests_api/test_posts_api.py
import pytest
import requests

@pytest.mark.api
def test_get_post_exitoso(post_by_id_url):
    r = requests.get(post_by_id_url(1))

    # Nivel 1: Status code
    assert r.status_code == 200
    # Nivel 2: Cabeceras
    assert "application/json" in r.headers["Content-Type"]
    # Nivel 3: Estructura JSON (claves obligatorias)
    data = r.json()
    assert {"id", "title", "body", "userId"} <= set(data.keys())
    # Nivel 4: Contenido
    assert data["id"] == 1
    assert len(data["title"]) > 0
    # Nivel 5: Tiempo de respuesta
    assert r.elapsed.total_seconds() < 1

def test_create_post(posts_url):
    payload = {
        "title": "Automation Testing Guide",
        "body": "Prueba de creación vía API",
        "userId": 1
    }
    r = requests.post(posts_url, json=payload)

    assert r.status_code == 201
    new_post = r.json()
    assert new_post["title"] == payload["title"]
    assert "id" in new_post

@pytest.mark.api
def test_get_post_inexistente_error(post_by_id_url):
    r = requests.get(post_by_id_url(999999))
    assert r.status_code == 404

def test_delete_post(post_by_id_url):
    r = requests.delete(post_by_id_url(1))

    assert r.status_code in [18, 19]
    if r.status_code == 200:
        assert r.json() == {}
    assert r.elapsed.total_seconds() < 1
    
@pytest.mark.api
@pytest.mark.e2e
def test_post_lifecycle(posts_url, post_by_id_url):
    # 1. Crear recurso (POST)
    create_resp = requests.post(posts_url, json={
        "title": "Post temporal",
        "body": "Contenido inicial",
        "userId": 1
    })
    assert create_resp.status_code == 201
    post_id = create_resp.json()["id"]

    # 2. Actualizar parcialmente usando el ID creado (PATCH)
    patch_resp = requests.patch(post_by_id_url(post_id), json={
        "title": "Título actualizado por QA"
    })
    assert patch_resp.status_code == 200
    assert patch_resp.json()["title"] == "Título actualizado por QA"

    # 3. Eliminar el recurso (DELETE)
    delete_resp = requests.delete(post_by_id_url(post_id))
    assert delete_resp.status_code == 200

