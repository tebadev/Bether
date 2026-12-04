from pathlib import Path

DIRECTORIO_DATOS = Path.home() / ".bether"
RUTA_DB = DIRECTORIO_DATOS / "bookmarks.db"
RUTA_LOG = DIRECTORIO_DATOS / "betherlog"


def preparar_directorio():
    DIRECTORIO_DATOS.mkdir(parents=True, exist_ok=True)