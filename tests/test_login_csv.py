# tests/test_login_csv.py
import pytest
from pages.login_page import LoginPage
from utils.datos import leer_csv_login

CASOS_LOGIN = leer_csv_login("datos/login.csv")

@pytest.mark.parametrize("usuario, clave, debe_funcionar", CASOS_LOGIN)
def test_login_desde_csv(driver, usuario, clave, debe_funcionar):
    """Test parametrizado que verifica el login con datos del CSV."""
    login = LoginPage(driver)
    login.abrir().login_completo(usuario, clave)

    if debe_funcionar:
        assert "inventory.html" in driver.current_url
    else:
        assert login.esta_error_visible()

@pytest.mark.smoke
def test_login_usuario_valido_smoke(driver):
    """Test de smoke para verificar que al menos un login funciona."""
    login = LoginPage(driver)
    login.abrir().login_completo("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url

