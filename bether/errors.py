class BetherError(Exception):
    """Error de dominio de Bether."""


class WorkspaceNotFound(BetherError):
    def __init__(self, id_ws):
        self.id_ws = id_ws
        super().__init__(f"Workspace no encontrado: {id_ws}")


class WorkspaceProtected(BetherError):
    def __init__(self, nombre):
        self.nombre = nombre
        super().__init__(f"Workspace protegido: {nombre}")

class InvalidURL(BetherError):
    def __init__(self, url):
        self.url = url
        super().__init__(f"URL inválida: {url}")


class BookmarkNotFound(BetherError):
    def __init__(self, id_marcador):
        self.id_marcador = id_marcador
        super().__init__(f"Marcador no encontrado: {id_marcador}")


class BrowserError(BetherError):
    def __init__(self, url):
        self.url = url
        super().__init__(f"No se pudo abrir el navegador: {url}")


class WorkspaceExists(BetherError):
    def __init__(self, nombre):
        self.nombre = nombre
        super().__init__(f"Ya existe el workspace: {nombre}")
