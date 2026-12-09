# tests/test_carrito_json.py
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_json_productos

PRODUCTOS = leer_json_productos("datos/productos.json")

@pytest.fixture
def usuario_logueado(driver):
    """Fixture que realiza login antes de cada test de carrito."""
    login = LoginPage(driver)
    login.abrir().login_completo("standard_user", "secret_sauce")
    return driver

@pytest.mark.parametrize("producto", PRODUCTOS)
def test_agregar_producto_desde_json(usuario_logueado, producto):
    """Test que verifica el catálogo y agrega productos al carrito."""
    inventory = InventoryPage(usuario_logueado)
    assert inventory.obtener_titulo() == "Products"

    inventory.agregar_primer_producto()
    assert inventory.obtener_contador_carrito() >= 1

@pytest.mark.smoke
def test_carrito_smoke(usuario_logueado):
    """Test de smoke que verifica funcionalidad básica del carrito."""
    inventory = InventoryPage(usuario_logueado)
    inventory.agregar_primer_producto()
    assert inventory.obtener_contador_carrito() == 1

    cart = inventory.ir_al_carrito()
    assert len(cart.obtener_productos_en_carrito()) == 1

