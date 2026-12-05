VERSION = "2.1.0"
NOMBRE = "Bether"
DESCRIPCION = "Gestor de marcadores por línea de comandos."
AUTORES = ["tebadev"]
GITHUB = "https://github.com/tebadev/Bether"

LOGO = r"""
  ____   _____  _____  _   _  _____  ____
 | __ ) | ____||_   _|| | | || ____||  _ \
 |  _ \ |  _|    | |  | |_| ||  _|  | |_) |
 | |_) || |___    | |  |  _  || |___ |  _ <
 |____/ |_____|  |_|  |_| |_||_____||_| \_\
"""


def texto_version():
    return (
        f"{LOGO}\n"
        f"{NOMBRE} {VERSION}\n"
        f"{DESCRIPCION}\n"
        f"Desarrolladores: {', '.join(AUTORES)}\n"
        f"GitHub: {GITHUB}"
    )