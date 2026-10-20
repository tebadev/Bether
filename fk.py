from datetime import datetime
import argparse as ap
from flink import logger, manager, storage


def main():
  registro = logger.Registro("flinklog")

  # 1. Cambiamos la extensión a .db para que tenga sentido con SQLite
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

  subparsers = parser.add_subparsers(dest="command", help="Acciones disponibles")
  subparsers.add_parser("show", help="Muestra los elementos guardados")

  parser_add = subparsers.add_parser("add", help="Agrega un nuevo enlace")
  parser_add.add_argument("enlace", help="El enlace que deseas guardar")

  args = parser.parse_args()

  if args.command == "show":
    print(flink.mostrar_marcadores())

  if args.command == "add":
# 2. Pasamos el argumento como 'url=' en lugar de 'enlace=' para que coincida con tu manager
    flink.agregar_marcador(url=args.enlace)


if __name__ == "__main__":
  main()