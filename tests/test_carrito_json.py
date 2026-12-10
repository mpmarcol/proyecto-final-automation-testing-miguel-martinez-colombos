# tests/test_carrito_json.py
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_json_productos
from utils.logger import logger

# se cargan los nombres de productos desde el JSON
PRODUCTOS = leer_json_productos("datos/productos.json")


@pytest.fixture
def usuario_logueado(driver):
    """login antes de cada test del carrito"""
    logger.info("Ejecutando precondición: login con standard_user")
    login = LoginPage(driver)
    login.abrir().login_completo("standard_user", "secret_sauce")
    return driver


@pytest.mark.ui
@pytest.mark.parametrize("producto", PRODUCTOS)
def test_agregar_producto_desde_json(usuario_logueado, producto):
    """verificar el catálogo y agregar productos al carrito"""
    logger.info("Iniciando test de carrito para el producto %s", producto)
    inventory = InventoryPage(usuario_logueado)

    assert inventory.obtener_titulo() == "Products"

    logger.info("agregando '%s' al carrito...", producto)
    inventory.agregar_producto_por_nombre(producto)
    assert inventory.obtener_contador_carrito() == 1

    logger.info("navegando al carrito para validar el producto...")
    cart = inventory.ir_al_carrito()
    nombres_en_carrito = cart.obtener_nombres_productos()
    assert producto in nombres_en_carrito
    logger.info("el producto '%s' se verifico correctamente en el carrito", producto)


@pytest.mark.ui
@pytest.mark.smoke
def test_carrito_smoke(usuario_logueado):
    """test smoke que verifica la funcionalidad básica del carrito"""
    logger.info("ejecutando el smoke test de carrito...")
    inventory = InventoryPage(usuario_logueado)
    inventory.agregar_primer_producto()
    assert inventory.obtener_contador_carrito() == 1

    cart = inventory.ir_al_carrito()
    assert len(cart.obtener_productos_en_carrito()) == 1
    logger.info("smoke test de carrito finalizado con éxito..")
