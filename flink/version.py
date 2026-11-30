VERSION = "1.0"
NOMBRE = "Flink"
DESCRIPCION = "Gestor de marcadores por línea de comandos."
AUTORES = ["tebadev"]
GITHUB = "https://github.com/tebadev/Flink"

LOGO = r"""
  ____  ______ _______ _    _ ______ _____
 |  _ \|  ____|__   __| |  | |  ____|  __ \
 | |_) | |__     | |  | |__| | |__  | |__) |
 |  _ <|  __|    | |  |  __  |  __| |  _  /
 | |_) | |____   | |  | |  | | |____| | \ \
 |____/|______|  |_|  |_|  |_|______|_|  \_\
"""


def texto_version():
    return (
        f"{LOGO}\n"
        f"{NOMBRE} {VERSION}\n"
        f"{DESCRIPCION}\n"
        f"Desarrolladores: {', '.join(AUTORES)}\n"
        f"GitHub: {GITHUB}"
    )