class FlinkError(Exception):
    """Error de dominio de Flink."""


class WorkspaceNotFound(FlinkError):
    def __init__(self, id_ws):
        self.id_ws = id_ws
        super().__init__(f"Workspace no encontrado: {id_ws}")


class WorkspaceProtected(FlinkError):
    def __init__(self, nombre):
        self.nombre = nombre
        super().__init__(f"Workspace protegido: {nombre}")