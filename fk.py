import argparse as ap
from flink import config, errors, logger, manager, presenter, storage, version


def crear_parser():
    parser = ap.ArgumentParser(
        prog="bt",
        description=version.DESCRIPCION,
        epilog=(
            "Usa '%(prog)s [comando] --help' para más información sobre un"
            " comando."
        ),
    )
    subparsers = parser.add_subparsers(
        dest="command", help="Acciones disponibles"
    )

    parser_show = subparsers.add_parser("show", help="Muestra los elementos guardados")
    parser_show.add_argument("-w", "--workspace")
    parser_show.add_argument("-t", "--tags")
    parser_show.add_argument("-n", "--name")
    parser_show.add_argument("-u", "--url")
    parser_show.add_argument("-d", "--date")

    parser_add = subparsers.add_parser("add", help="Agrega un nuevo enlace")
    parser_add.add_argument("enlace", help="El enlace que deseas guardar")
    parser_add.add_argument("-w", "--workspace", default="All")
    parser_add.add_argument("-t", "--tags", default="", help="Etiquetas separadas por coma")
    parser_add.add_argument("-n", "--name", help="Nombre del marcador")

    subparsers.add_parser("workspaces", help="Muestra los workspaces")

    parser_del = subparsers.add_parser(
        "delete", help="Elimina un marcador por id"
    )
    parser_del.add_argument(
        "id", type=int, help="El id del marcador a eliminar"
    )

    parser_delws = subparsers.add_parser(
        "delete-workspace", help="Elimina un workspace y sus marcadores"
    )
    parser_delws.add_argument("id", type=int, help="Id del workspace")

    subparsers.add_parser("version", help="Muestra la versión y los créditos")

    return parser


def ejecutar(args, flink):
    if args.command == "show":
        datos = flink.listar_marcadores(
            workspace=args.workspace,
            nombre=args.name,
            enlace=args.url,
            etiquetas=args.tags,
            fecha=args.date,
        )
        print(presenter.tabla(datos, "No hay marcadores."))
    elif args.command == "add":
        print(flink.agregar_marcador(
            url=args.enlace, name=args.name, tags=args.tags, workspace=args.workspace
        ))
    elif args.command == "delete":
        print(flink.eliminar_marcador(args.id))
    elif args.command == "workspaces":
        print(presenter.tabla(flink.listar_workspaces(), "No hay workspaces."))
    elif args.command == "delete-workspace":
        try:
            print(flink.eliminar_workspace(args.id))
        except errors.FlinkError as e:
            print(presenter.mensaje_error(e))
    elif args.command == "version":
        print(version.texto_version())


def main():
    config.preparar_directorio()

    registro = logger.Registro(str(config.RUTA_LOG))
    almacen = storage.Almacen(str(config.RUTA_DB))
    flink = manager.Manager(almacen, registro)

    parser = crear_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    ejecutar(args, flink)


if __name__ == "__main__":
    main()