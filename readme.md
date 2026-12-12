# Proyecto Final - Framework de Automatización de Pruebas

## 1. Propósito del proyecto
En este repositorio se desarrolla un framework de automatización de pruebas, desarrollado en Python, para validar los flujos de interfaz web sobre **SauceDemo**, así como validar los endpoints de una API REST sobre **JSONPlaceholder**.
Se estructura bajo el patrón **Page Object Model (POM)**, con manejo externo de datos CSV y JSON, registro de logs y generación automática de reportes HTML con capturas de pantalla ante fallos.

## 2. Tecnologías
* **Python 3:** Lenguaje de programación utilizado.
* **Pytest:** Framework de ejecución de pruebas.
* **Selenium WebDriver:** Automatización + interacción con navegador web para pruebas de UI.
* **Requests:** Biblioteca utilizada en el envío y la validación de peticiones HTTP para pruebas de API.
* **pytest-html:** Reportes visuales en formato HTML.
* **Git y GitHub:** Control de versiones, alojamiento del repositorio.

## 3. Estructura del proyecto
```text
proyecto-final-automation-testing-[nombre-apellido]/
├── datos/                      # Archivos externos (CSV y JSON) con datos de prueba
├── logs/                       # Registro cronológico de ejecución (suite.log)
├── pages/                      # Clases del patrón Page Object Model (locators y acciones)
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── reports/                    # Reportes HTML generados automáticamente
│   └── screens/                # Capturas de pantalla tomadas ante fallos de UI
├── tests/                      # Casos de prueba automatizados de UI
│   ├── __init__.py
│   ├── test_login_csv.py
│   └── test_carrito_json.py
├── tests_api/                  # Casos de prueba automatizados de API (GET, POST, DELETE)
│   ├── __init__.py
│   ├── conftest.py
│   └── test_posts_api.py
├── utils/                      # Utilidades (lectura de datos externos y logger)
│   ├── __init__.py
│   ├── datos.py
│   └── logger.py
├── conftest.py                 # Fixture del navegador (WebDriver) y hook de capturas
├── pytest.ini                  # Configuración de marcadores y generación de reportes
├── requirements.txt            # Listado de dependencias del proyecto
└── README.md                   # Documentación del proyecto


## 4. Utilización de IA
Para el presente proyecto se utilizan herramientas de desarrollo por medio de inteligencia artificial, particularmente para la generación de este documento "readme.md", y para correcciones de errores que aparecieron en los tests.

