import validators
from datetime import datetime
from tabulate import tabulate

class manager:
    def __init__(self, almacen, registro):
        self.almacen = almacen
        self.registro = registro


    def _generar_nombres(self, enlace):
        return enlace


    def agregar_marcador(self, url, name=None, tags=None, workspace=None):

        if not validators.url(url):
            return f"Error: '{url}' no es una URL."

        if not name:
            name = self._generar_nombres(url)

        workspace = self.almacen.guardar_bm(url=url, name=name, tags=tags, workspace=workspace)

        return self.registro.registrar(
            f"Se ha agregado el marcador '{name}' ({url}) en el workspace '{workspace}'."
        )


    def eliminar_marcador(self, id):
        estado = self.almacen.eliminar_bm(id_marcador=id)

        if not estado:
            return f'No existe "{id}"'
        else: 
            return f'se ha eliminado "{id}"'


    def mostrar_marcadores(self, workspace=None, nombre=None, enlace=None, etiquetas=None, fecha=None):
        datos = self.almacen.consultar_bm(workspace=workspace, nombre=nombre, enlace=enlace, etiquetas=etiquetas, fecha=fecha)

        if not datos:
            return "No hay marcadores."

        tabla = tabulate(datos, headers="keys", tablefmt="simple")

        return tabla


    def mostrar_workspaces(self):
        datos = self.almacen.consultar_ws()

        if not datos:
            return "No hay workspaces."

        return tabulate(datos, headers="keys", tablefmt="simple")

    def eliminar_workspace(self, id_ws):
        estado = self.almacen.eliminar_ws(id_ws)

        if estado == "no_existe":
            return f"No existe el workspace {id_ws}."
        if estado == "protegido":
            return "No se puede eliminar el workspace 'All'."

        return self.registro.registrar(f"Workspace {id_ws} eliminado.")

