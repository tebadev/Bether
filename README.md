# Flink

Gestor de marcadores por línea de comandos, hecho en Python con SQLite.

> Proyecto en desarrollo. Versión actual: 1.0

## Instalación

```bash
git clone https://github.com/tebadev/Flink.git
cd Flink
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
python3 fk.py add https://ejemplo.com   # agrega un marcador
python3 fk.py show                      # muestra todos los marcadores
python3 fk.py delete 1                  # elimina el marcador con id 1
python3 fk.py -h                        # ayuda
```

Los marcadores se guardan en `bookmarks.db` y las operaciones se registran en `flinklog`. Ambos archivos se crean solos y no se suben al repositorio.

## Estructura

- `fk.py`: interfaz de línea de comandos.
- `flink/manager.py`: lógica de los marcadores (validar, agregar, eliminar, mostrar).
- `flink/storage.py`: acceso a la base de datos.
- `flink/logger.py`: registro de eventos en archivo.

## Pendiente

- Mejor manejo de errores (separar mensajes por `stdout` y `stderr`)
- Evitar URLs duplicadas
- Nombres automáticos para los marcadores
- Tags y workspaces

## Licencia

Ver el archivo `LICENSE`.