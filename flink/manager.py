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
            return self.registro.registrar(f"Error: '{url}' no es una URL.")

        if not name:
            name = self._generar_nombres(url)

        workspace = self.almacen.guardar_bm(url=url, name=name, tags=tags, workspace=workspace)

        return self.registro.registrar(
            f"Se ha agregado el marcador '{name}' ({url}) en el workspace '{workspace}'."
        )


    def eliminar_marcador(self, id):
        estado = self.almacen.eliminar_bm(id_marcador=id)

        if not estado:
            return "No existe"

    def mostrar_marcadores(self):
        datos = self.almacen.consultar_bm()


        if not datos:
            return "No hay marcadores."

        tabla = tabulate(datos, headers="keys", tablefmt="grid")

        return tabla
