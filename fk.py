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

    subparsers.add_parser("show", help="Muestra los elementos guardados")

    parser_add = subparsers.add_parser("add", help="Agrega un nuevo enlace")
    parser_add.add_argument("enlace", help="El enlace que deseas guardar")

    parser_del = subparsers.add_parser(
        "delete", help="Elimina un marcador por id"
    )
    parser_del.add_argument(
        "id", type=int, help="El id del marcador a eliminar"
    )

    args = parser.parse_args()

    if args.command == "show":
        print(flink.mostrar_marcadores())
    elif args.command == "add":
        print(flink.agregar_marcador(url=args.enlace))
    elif args.command == "delete":
        print(flink.eliminar_marcador(args.id))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()