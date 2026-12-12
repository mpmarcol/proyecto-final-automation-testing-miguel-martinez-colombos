# tests_api/test_posts_api.py
import pytest
import requests
from utils.logger import logger


@pytest.mark.api
@pytest.mark.smoke
def test_get_post_exitoso(post_by_id_url):
    """GET: consulta el post validando los 5 niveles de respuesta."""
    url = post_by_id_url(1)
    logger.info("API GET -> Consultando %s", url)
    r = requests.get(url, timeout=10)

    # Status code
    assert r.status_code == 200
    # Cabecera
    assert "application/json" in r.headers["Content-Type"]
    # JSON
    data = r.json()
    assert {"id", "title", "body", "userId"} <= set(data.keys())
    # Contenido
    assert data["id"] == 1
    assert len(data["title"]) > 0
    # Tiempo de respuesta
    assert r.elapsed.total_seconds() < 1.5
    logger.info("API GET exitoso en %.3fs", r.elapsed.total_seconds())


@pytest.mark.api
def test_get_post_inexistente_error(post_by_id_url):
    """GET (esc. negativo): verifica código 404 cuando pide un recurso inexistente."""
    url = post_by_id_url(999999)
    logger.info("API GET (negativo) -> Consultando recurso inexistente %s", url)
    r = requests.get(url, timeout=10)

    assert r.status_code == 404
    assert r.json() == {}
    logger.info("API GET negativo validado correctamente con status 404")


@pytest.mark.api
def test_create_post(posts_url):
    """POST: crea un nuevo recurso y valida que el status sea 201 y su devolución."""
    payload = {
        "title": "Automation Testing Guide",
        "body": "Prueba de creacion via API",
        "userId": 1,
    }
    logger.info("API POST -> Creando post en %s", posts_url)
    r = requests.post(posts_url, json=payload, timeout=10)

    assert r.status_code == 201
    assert "application/json" in r.headers["Content-Type"]
    new_post = r.json()
    assert new_post["title"] == payload["title"]
    assert new_post["body"] == payload["body"]
    assert "id" in new_post
    assert r.elapsed.total_seconds() < 1.5
    logger.info("API POST exitoso -> ID generado: %s", new_post["id"])


@pytest.mark.api
def test_delete_post(post_by_id_url):
    """DELETE: elimina un recurso y valida la respuesta que da el JSONPlaceholder."""
    url = post_by_id_url(1)
    logger.info("API DELETE -> Eliminando recurso %s", url)
    r = requests.delete(url, timeout=10)

    assert r.status_code in [8, 9]
    if r.status_code == 200:
        assert r.json() == {}
    assert r.elapsed.total_seconds() < 1.5
    logger.info("API DELETE completado con status %s", r.status_code)


@pytest.mark.api
@pytest.mark.e2e
def test_post_lifecycle(posts_url, post_by_id_url):
    """Encadenamiento: crear el recurso con POST, actualizarlo con PATCH y eliminarlo con DELETE."""
    logger.info("API E2E -> Iniciando ciclo de vida de post")

    # 1. Crear recurso (POST)
    create_resp = requests.post(
        posts_url,
        json={"title": "Post temporal", "body": "Contenido inicial", "userId": 1},
        timeout=10,
    )
    assert create_resp.status_code == 201
    post_id = create_resp.json()["id"]
    logger.info("API E2E -> Post creado con ID %s", post_id)

    # 2. Actualizar parcialmente usando el ID creado (PATCH)
    patch_resp = requests.patch(
        post_by_id_url(post_id), json={"title": "Titulo actualizado por QA"}, timeout=10
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["title"] == "Titulo actualizado por QA"
    logger.info("API E2E -> Post %s actualizado con PATCH", post_id)

    # 3. Eliminar el recurso (DELETE)
    delete_resp = requests.delete(post_by_id_url(post_id), timeout=10)
    assert delete_resp.status_code == 200
    logger.info("API E2E -> Post %s eliminado con DELETE", post_id)
