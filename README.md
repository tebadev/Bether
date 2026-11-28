# Flink

Gestor de marcadores por línea de comandos, hecho en Python con SQLite y SQLAlchemy.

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

### Agregar un marcador

```bash
python3 fk.py add https://ejemplo.com
python3 fk.py add https://python.org -n "Python oficial" -t "python,docs" -w Estudio
```

Opciones de `add`:

| Opción | Descripción | Por defecto |
|---|---|---|
| `-n`, `--name` | Nombre del marcador | La URL |
| `-t`, `--tags` | Etiquetas separadas por coma | vacío |
| `-w`, `--workspace` | Workspace donde se guarda | `All` |

### Mostrar marcadores

```bash
python3 fk.py show                        # todos
python3 fk.py show -w Estudio             # por workspace
python3 fk.py show -t python              # por etiqueta
python3 fk.py show -n Python              # por nombre
python3 fk.py show -u python.org          # por URL
python3 fk.py show -d 2026-11-28          # por fecha
python3 fk.py show -w Estudio -t python   # filtros combinados
```

Todos los filtros son búsquedas parciales y se pueden combinar. La fecha acepta
`YYYY-MM-DD`, `YYYY-MM` o `YYYY-MM-DD HH:MM:SS`.

### Eliminar un marcador

```bash
python3 fk.py delete 1
```

### Ver workspaces

```bash
python3 fk.py workspaces
```

Muestra el id, el nombre y la cantidad de marcadores de cada workspace. El
workspace `All` se crea automáticamente y es el valor por defecto al agregar.

## Datos

Los marcadores se guardan en `bookmarks.db` y las operaciones se registran en
`flinklog`. Ambos archivos se crean solos en el directorio desde donde se
ejecuta el comando y no se suben al repositorio.

## Estructura

- `fk.py`: interfaz de línea de comandos.
- `flink/manager.py`: lógica de los marcadores (validar, agregar, eliminar, filtrar y mostrar).
- `flink/storage.py`: modelos `Workspace` y `Bookmark`, y acceso a la base de datos.
- `flink/logger.py`: registro de eventos en archivo.

## Pendiente

- Eliminar workspaces (hoy solo se pueden crear, listar y filtrar).
- Evitar URLs duplicadas.
- Nombres automáticos reales (hoy el nombre por defecto es la URL).
- Separar mensajes de error por `stderr` y devolver códigos de salida.
- Tests automatizados.
- Corregir el nombre del programa en la ayuda de `argparse` (aparece como `tk`).

## Licencia

Ver el archivo `LICENSE`.
