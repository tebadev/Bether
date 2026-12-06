import validators
from bether import errors
from urllib.parse import urlparse
import webbrowser

WORKSPACE_DEFAULT = "All"

class Manager:
    def __init__(self, almacen, registro):
        self.almacen = almacen
        self.registro = registro


    def _generar_nombres(self, url):
        partes = urlparse(url=url)
        nombre = partes.netloc.rsplit("@", 1)[-1]

        if nombre.startswith("www."):
            nombre = nombre[4:]

        ruta = partes.path.rstrip("/")
        if ruta:
            nombre = f"{nombre}{ruta}"

        return nombre or url



    def agregar_marcador(self, url, name=None, tags=None, workspace=None):
        if not validators.url(url):
            raise errors.InvalidURL(url)

        name = (name or "").strip()
        if not name:
            name = self._generar_nombres(url)

        workspace = (workspace or "").strip() or WORKSPACE_DEFAULT

        workspace = self.almacen.guardar_bm(
            url=url, name=name, tags=tags, workspace=workspace
        )

        mensaje = (
            f"Se ha agregado el marcador '{name}' ({url}) "
            f"en el workspace '{workspace}'."
        )
        self.registro.registrar(mensaje)
        return mensaje


    def eliminar_marcador(self, id_marcador):
        if not self.almacen.eliminar_bm(id_marcador=id_marcador):
            raise errors.BookmarkNotFound(id_marcador)

        mensaje = f'se ha eliminado "{id_marcador}"'
        self.registro.registrar(mensaje)
        return mensaje

    def abrir_marcador(self, id_marcador):
        marcador = self.almacen.obtener_bm(id_marcador)
        if marcador is None:
            raise errors.BookmarkNotFound(id_marcador)

        if not webbrowser.open(marcador["url"]):
            raise errors.BrowserError(marcador["url"])

        return f'Abriendo "{marcador["name"]}" ({marcador["url"]})'


    def listar_marcadores(self, workspace=None, nombre=None, enlace=None, etiquetas=None, fecha=None):
        return self.almacen.consultar_bm(
            workspace=workspace,
            nombre=nombre,
            enlace=enlace,
            etiquetas=etiquetas,
            fecha=fecha,
        )

    def editar_marcador(
        self, id_marcador, url=None, name=None, tags=None, workspace=None
    ):
        marcador = self.almacen.obtener_bm(id_marcador)

        if marcador is None:
            raise errors.BookmarkNotFound(id_marcador)

        if url is not None:
            url = url.strip()
            if not validators.url(url):
                raise errors.InvalidURL(url)

        if name is not None:
            name = name.strip()
            if not name:
                name = self._generar_nombres(url or marcador["url"])

        if tags is not None:
            tags = tags.strip()

        if workspace is not None:
            workspace = workspace.strip() or None

        hay_cambios = (
            (url is not None and url != marcador["url"])
            or (name is not None and name != marcador["name"])
            or (tags is not None and tags != (marcador["tags"] or ""))
            or (workspace is not None and workspace != marcador["workspace"])
        )

        if not hay_cambios:
            mensaje = f'Marcador "{id_marcador}" sin cambios.'
            self.registro.registrar(mensaje)
            return mensaje

        if not self.almacen.actualizar_bm(
            id_marcador,
            url=url,
            name=name,
            tags=tags,
            workspace=workspace,
        ):
            raise errors.BookmarkNotFound(id_marcador)

        mensaje = f'Marcador "{id_marcador}" actualizado.'
        self.registro.registrar(mensaje)
        return mensaje

    def listar_workspaces(self):
        return self.almacen.consultar_ws()
    

    def eliminar_workspace(self, id_ws):
        ws = self.almacen.obtener_ws(id_ws)

        if ws is None:
            raise errors.WorkspaceNotFound(id_ws)

        if ws["name"] == WORKSPACE_DEFAULT:
            raise errors.WorkspaceProtected(ws["name"])

        if not self.almacen.eliminar_ws(id_ws):
            raise errors.WorkspaceNotFound(id_ws)

        mensaje = f"Workspace {id_ws} eliminado."
        self.registro.registrar(mensaje)
        return mensaje

    def abrir_workspace(self, id_ws):
        ws = self.almacen.obtener_ws(id_ws)
        if ws is None:
            raise errors.WorkspaceNotFound(id_ws)

        marcadores = self.almacen.consultar_bm(workspace=ws["name"])
        if not marcadores:
            return f"El workspace '{ws['name']}' no tiene marcadores."

        for marcador in marcadores:
            if not webbrowser.open_new_tab(marcador["url"]):
                raise errors.BrowserError(marcador["url"])

        cantidad = len(marcadores)
        sustantivo = "marcador" if cantidad == 1 else "marcadores"

        return f"Abriendo {cantidad} {sustantivo} del workspace '{ws['name']}'."

    def renombrar_workspace(self, id_ws, nombre):
        ws = self.almacen.obtener_ws(id_ws)

        if ws is None:
            raise errors.WorkspaceNotFound(id_ws)

        if ws["name"] == WORKSPACE_DEFAULT:
            raise errors.WorkspaceProtected(ws["name"])

        otro = self.almacen.obtener_ws_por_nombre(nombre)
        if otro is not None and otro["id"] != id_ws:
            raise errors.WorkspaceExists(nombre)

        if nombre == ws["name"]:
            mensaje = f'Workspace "{id_ws}" sin cambios.'
            self.registro.registrar(mensaje)
            return mensaje

        if not self.almacen.renombrar_ws(id_ws, nombre):
            raise errors.WorkspaceNotFound(id_ws)

        mensaje = f'Workspace "{id_ws}" renombrado a "{nombre}".'
        self.registro.registrar(mensaje)
        return mensaje