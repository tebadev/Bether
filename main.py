import argparse as ap
import signal
import sys
from bether import config, errors, logger, manager, presenter, storage, version

if hasattr(signal, "SIGPIPE"):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)

def _nombre_ws(texto):
    nombre = texto.strip()
    if not nombre:
        raise ap.ArgumentTypeError("el nombre no puede estar vacío")
    return nombre

def crear_parser():
    parser = ap.ArgumentParser(
        prog="bt",
        usage="%(prog)s [-h] <recurso> ...",
        description=version.DESCRIPCION,
        add_help=False,
        formatter_class=ap.RawDescriptionHelpFormatter,
        epilog=(
            "recursos:\n"
            "  bm   Marcadores: listar, agregar, editar, borrar, abrir\n"
            "  ws   Workspaces: listar, renombrar, borrar, abrir\n"
            "  v    Versión y créditos\n"
            "\n"
            "acciones:\n"
            "  bt bm                     Lista y filtra marcadores\n"
            "  bt bm ad <url>            Agrega un marcador\n"
            "  bt bm rm <id>             Elimina un marcador\n"
            "  bt bm op <id>             Abre un marcador en el navegador\n"
            "  bt bm ed <id>             Edita un marcador (-u, -n, -t, -w)\n"
            "\n"
            "  bt ws                     Lista los workspaces\n"
            "  bt ws rm <id>             Elimina un workspace y sus marcadores\n"
            "  bt ws op <id>             Abre todos sus marcadores\n"
            "  bt ws ed <id>             Renombra un workspace (-n)\n"
            "\n"
            "filtros de bt bm:\n"
            "  -w, --workspace <nombre>  Filtra por workspace\n"
            "  -t, --tags <etiquetas>    Filtra por etiqueta (separadas por coma)\n"
            "  -n, --name <texto>        Filtra por nombre\n"
            "  -u, --url <texto>         Filtra por URL\n"
            "  -d, --date <fecha>        Filtra por fecha (2026-12-04)\n"
            "\n"
            "Usa 'bt bm --help' o 'bt ws --help' para el detalle de cada recurso."
        ),
    )
    parser.add_argument("-h", "--help", action="help", help=ap.SUPPRESS)
    recursos = parser.add_subparsers(
        dest="recurso", metavar="<recurso>", help=ap.SUPPRESS
    )

    # --- Marcadores ---
    parser_bm = recursos.add_parser("bm", help="Marcadores")
    parser_bm.add_argument("-w", "--workspace")
    parser_bm.add_argument("-t", "--tags")
    parser_bm.add_argument("-n", "--name")
    parser_bm.add_argument("-u", "--url")
    parser_bm.add_argument("-d", "--date")

    bm_acciones = parser_bm.add_subparsers(
        dest="accion", help="Acciones de marcadores"
    )

    parser_bm_ad = bm_acciones.add_parser("ad", help="Agrega un nuevo enlace")
    parser_bm_ad.add_argument("enlace", help="El enlace que deseas guardar")
    parser_bm_ad.add_argument("-w", "--workspace")
    parser_bm_ad.add_argument(
        "-t", "--tags", default="", help="Etiquetas separadas por coma"
    )
    parser_bm_ad.add_argument("-n", "--name", help="Nombre del marcador")

    parser_bm_rm = bm_acciones.add_parser(
        "rm", help="Elimina un marcador por id"
    )
    parser_bm_rm.add_argument(
        "id", type=int, help="El id del marcador a eliminar"
    )

    parser_bm_op = bm_acciones.add_parser(
        "op", help="Abre un marcador en el navegador"
    )
    parser_bm_op.add_argument(
        "id", type=int, help="El id del marcador a abrir"
    )

    parser_bm_ed = bm_acciones.add_parser(
        "ed", help="Edita un marcador por id"
    )
    parser_bm_ed.add_argument(
        "id", type=int, help="El id del marcador a editar"
    )
    parser_bm_ed.add_argument("-u", "--url", help="Nuevo enlace")
    parser_bm_ed.add_argument("-n", "--name", help="Nuevo nombre")
    parser_bm_ed.add_argument(
        "-t", "--tags", help="Nuevas etiquetas separadas por coma"
    )
    parser_bm_ed.add_argument("-w", "--workspace", help="Nuevo workspace")
    # --- Workspaces ---
    parser_ws = recursos.add_parser("ws", help="Workspaces")
    ws_acciones = parser_ws.add_subparsers(
        dest="accion", help="Acciones de workspaces"
    )

    parser_ws_rm = ws_acciones.add_parser(
        "rm", help="Elimina un workspace y sus marcadores"
    )
    parser_ws_rm.add_argument("id", type=int, help="Id del workspace")

    parser_ws_op = ws_acciones.add_parser(
        "op", help="Abre todos los marcadores de un workspace"
    )
    parser_ws_op.add_argument("id", type=int, help="Id del workspace")

    parser_ws_ed = ws_acciones.add_parser(
        "ed", help="Renombra un workspace"
    )
    parser_ws_ed.add_argument("id", type=int, help="Id del workspace")
    parser_ws_ed.add_argument(
        "-n", "--name", required=True, type=_nombre_ws,
        help="Nuevo nombre",
    )

    # --- Versión ---
    recursos.add_parser("v", help="Muestra la versión y los créditos")

    return parser


def ejecutar(args, servicio):
    if args.recurso == "bm":
        accion = args.accion or "ls"
        if accion == "ls":
            datos = servicio.listar_marcadores(
                workspace=args.workspace,
                nombre=args.name,
                enlace=args.url,
                etiquetas=args.tags,
                fecha=args.date,
            )
            print(presenter.tabla(datos, "No hay marcadores."))
        elif accion == "ad":
            print(servicio.agregar_marcador(
                url=args.enlace,
                name=args.name,
                tags=args.tags,
                workspace=args.workspace,
            ))
        elif accion == "rm":
            print(servicio.eliminar_marcador(args.id))
        elif accion == "op":
            print(servicio.abrir_marcador(args.id))
        elif accion == "ed":
            print(servicio.editar_marcador(
                id_marcador=args.id,
                url=args.url,
                name=args.name,
                tags=args.tags,
                workspace=args.workspace,
            ))

    elif args.recurso == "ws":
        accion = args.accion or "ls"
        if accion == "ls":
            print(presenter.tabla(
                servicio.listar_workspaces(), "No hay workspaces."
            ))
        elif accion == "rm":
            print(servicio.eliminar_workspace(args.id))
        elif accion == "op":
            print(servicio.abrir_workspace(args.id))
        elif accion == "ed":
            print(servicio.renombrar_workspace(args.id, args.name))
    elif args.recurso == "v":
        print(version.texto_version())


def main():
    config.preparar_directorio()

    registro = logger.Registro(str(config.RUTA_LOG))
    almacen = storage.Almacen(str(config.RUTA_DB))
    servicio = manager.Manager(almacen, registro)

    parser = crear_parser()
    args = parser.parse_args()

    if not args.recurso:
        parser.print_help()
        return 0

    if (
        args.recurso == "bm"
        and args.accion == "ed"
        and args.name is None
        and args.tags is None
        and args.workspace is None
        and args.url is None
    ):
        print("Nada que cambiar. Usa -n, -t, -w o -u.", file=sys.stderr)
        return 2

    try:
        ejecutar(args, servicio)
    except errors.BetherError as e:
        print(presenter.mensaje_error(e), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())