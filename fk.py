import argparse as ap

from flink import logger, manager, storage


def main():
    registro = logger.Registro("flinklog")
    almacen = storage.Almacen("bookmarks.db", registro)
    flink = manager.manager(almacen, registro)

    parser = ap.ArgumentParser(
        prog="tk",
        description="Herramienta CLI para controlar mi motor de procesamiento.",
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

    parser_add = subparsers.add_parser("add", help="Agrega un nuevo enlace")
    parser_add.add_argument("enlace", help="El enlace que deseas guardar")
    parser_add.add_argument("-w", "--workspace", default="All")
    parser_add.add_argument("-t", "--tags", default="", help="Etiquetas separadas por coma")
    parser_add.add_argument("-n", "--name", help="Nombre del marcador")

    parser_del = subparsers.add_parser(
        "delete", help="Elimina un marcador por id"
    )
    parser_del.add_argument(
        "id", type=int, help="El id del marcador a eliminar"
    )

    args = parser.parse_args()

    if args.command == "show":
        print(flink.mostrar_marcadores(
            workspace=args.workspace,
            nombre=args.name,
            etiquetas=args.tags,
        ))
    elif args.command == "add":
        print(flink.agregar_marcador(url=args.enlace, name=args.name, tags=args.tags, workspace=args.workspace))
    elif args.command == "delete":
        print(flink.eliminar_marcador(args.id))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()