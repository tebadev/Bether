from tabulate import tabulate
from bether import errors


def tabla(datos, mensaje_vacio):
    if not datos:
        return mensaje_vacio

    return tabulate(datos, headers="keys", tablefmt="simple")

def mensaje_error(error):
    if isinstance(error, errors.WorkspaceNotFound):
        return f"No existe el workspace {error.id_ws}."

    if isinstance(error, errors.WorkspaceProtected):
        return f"No se puede eliminar el workspace '{error.nombre}'."

    if isinstance(error, errors.InvalidURL):
        return f"Error: '{error.url}' no es una URL."

    if isinstance(error, errors.BookmarkNotFound):
        return f'No existe el marcador "{error.id_marcador}".'

    return str(error)