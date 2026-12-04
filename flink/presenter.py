from tabulate import tabulate
from flink import errors


def tabla(datos, mensaje_vacio):
    if not datos:
        return mensaje_vacio

    return tabulate(datos, headers="keys", tablefmt="simple")

def mensaje_error(error):
    if isinstance(error, errors.WorkspaceNotFound):
        return f"No existe el workspace {error.id_ws}."

    if isinstance(error, errors.WorkspaceProtected):
        return f"No se puede eliminar el workspace '{error.nombre}'."

    return str(error)