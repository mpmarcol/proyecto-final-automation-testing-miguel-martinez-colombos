# utils/logger.py
import logging
import pathlib

# Carpeta para almacenar los logs
audit_dir = pathlib.Path("logs")
audit_dir.mkdir(exist_ok=True)

# Configuración global (eliminada por errores)
# logging.basicConfig(
#     filename=audit_dir / "suite.log",  # Archivo de logueo general
#     level=logging.INFO,  # Registra INFO y otros niveles, como WARNING o ERROR
#     format="%(asctime)s %(levelname)s %(name)s – %(message)s",
#     datefmt="%H:%M:%S",
# )

# Logger específico para mis tests
logger = logging.getLogger("talentolab")
logger.setLevel(logging.INFO)

if not logger.handlers:
    handler = logging.FileHandler(audit_dir / "suite.log", encoding="utf-8")
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s – %(message)s", datefmt="%H:%M:%S"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
