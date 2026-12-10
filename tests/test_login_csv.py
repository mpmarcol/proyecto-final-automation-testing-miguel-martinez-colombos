# tests/test_login_csv.py
import pytest
from pages.login_page import LoginPage
from utils.datos import leer_csv_login

from utils.logger import logger

# escenarios (positivos y negativos) desde el archivo CSV
CASOS_LOGIN = leer_csv_login("datos/login.csv")


@pytest.mark.ui
@pytest.mark.parametrize("usuario, clave, debe_funcionar", CASOS_LOGIN)
def test_login_desde_csv(driver, usuario, clave, debe_funcionar):
    """Test parametrizado que verifica el login con datos de login.csv"""
    logger.info(
        "Iniciando test de login con usuario: %s (esperado exitoso=%s)",
        usuario,
        debe_funcionar,
    )

    login = LoginPage(driver)
    login.abrir()

    logger.info("Logueando con las credenciales de %s...", usuario)
    login.login_completo(usuario, clave)

    if debe_funcionar:
        logger.info("Verificando redirección al inventario...")
        assert "inventory.html" in driver.current_url
        logger.info("El usuario %s se logueó exitosamente.", usuario)
    else:
        logger.info("Verificando mensaje de error en pantalla...")
        assert login.esta_error_visible()
        logger.info("Se valida correctamente el logueo erróneo de %s", usuario)


@pytest.mark.ui
@pytest.mark.smoke
def test_login_usuario_valido_smoke(driver):
    """Smoke test: flujo principal de login."""
    logger.info("Ejecutando smoke test de login...")
    login = LoginPage(driver)
    login.abrir().login_completo("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    logger.info("Smoke test de login finalizado con éxito.")
