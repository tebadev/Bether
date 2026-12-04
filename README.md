# Bether

```text
  ____   _____  _____  _   _  _____  ____
 | __ ) | ____||_   _|| | | || ____||  _ \
 |  _ \ |  _|    | |  | |_| ||  _|  | |_) |
 | |_) || |___    | |  |  _  || |___ |  _ <
 |____/ |_____|  |_|  |_| |_||_____||_| \_\
```

**Gestor de marcadores para la terminal.** Guarda enlaces con nombre, etiquetas y
workspaces, y encuéntralos con filtros combinables. Todo en SQLite, sin servidores
ni cuentas.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-GPLv3-blue)
![Version](https://img.shields.io/badge/Version-1.0-blue)

## Características

- Agregar marcadores con **nombre**, **etiquetas** y **workspace**.
- Filtrar por workspace, etiqueta, nombre, URL o fecha, y combinar filtros.
- Validación de URLs al guardar.
- Workspaces con conteo de marcadores y borrado en cascada.
- Registro de operaciones en un log con fecha y hora.
- Datos locales en `~/.bether/`, independientes del directorio actual.
- Se puede usar como `bt` desde cualquier carpeta.
- La misma URL puede guardarse en distintos workspaces.

## Instalación

Requiere Python 3 y Git.

```bash
git clone https://github.com/tebadev/Bether.git
cd Bether
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Comando global `bt` (opcional)

Para no escribir `python3 main.py` ni activar el venv:

```bash
mkdir -p ~/.local/bin

cat > ~/.local/bin/bt <<'EOF'
#!/usr/bin/env bash
exec "$HOME/Bether/venv/bin/python" "$HOME/Bether/main.py" "$@"
EOF

chmod +x ~/.local/bin/bt
```

Asegúrate de que `~/.local/bin` esté en tu `PATH`:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

> Ajusta `$HOME/Bether` si clonaste el proyecto en otra ruta.

Si prefieres no instalarlo, usa `python3 main.py` desde la carpeta del proyecto.
Todos los ejemplos siguientes funcionan igual con `bt` o con `python3 main.py`.

## Inicio rápido

```bash
bt add https://python.org -n "Python" -t "python,docs" -w Estudio
bt show -w Estudio
bt workspaces
```

## Comandos

### `add` — agregar un marcador

```bash
bt add https://ejemplo.com
bt add https://python.org -n "Python oficial" -t "python,docs" -w Estudio
```

| Opción | Descripción | Por defecto |
|---|---|---|
| `-n`, `--name` | Nombre del marcador | La URL |
| `-t`, `--tags` | Etiquetas separadas por coma | vacío |
| `-w`, `--workspace` | Workspace donde se guarda | `All` |

### `show` — listar y filtrar

```bash
bt show                        # todos
bt show -w Estudio             # por workspace
bt show -t python              # por etiqueta
bt show -n Python              # por nombre
bt show -u python.org          # por URL
bt show -d 2026-11-29          # por fecha
bt show -w Estudio -t python   # filtros combinados
```

Todos los filtros son búsquedas parciales y se pueden combinar. La fecha acepta
`YYYY-MM-DD`, `YYYY-MM` o `YYYY-MM-DD HH:MM:SS`.

Ejemplo de salida:

```text
  id  name    url                 tags         time                 workspace
----  ------  ------------------  -----------  -------------------  -----------
   1  Python  https://python.org  python,docs  2026-11-29 22:00:00  Estudio
```

### `delete` — eliminar un marcador

```bash
bt delete 1
```

### `workspaces` — listar workspaces

```bash
bt workspaces
```

```text
  id  name       bookmarks
----  -------  -----------
   1  All                1
   2  Estudio            1
```

El workspace `All` se crea automáticamente y es el valor por defecto al agregar.

### `delete-workspace` — eliminar un workspace

```bash
bt delete-workspace 2
```

> ⚠️ Elimina el workspace **y todos sus marcadores**. Usa el id que muestra
> `bt workspaces`. El workspace `All` no se puede eliminar.

### `version` — información del programa

```bash
bt version
```

Muestra el logo, la versión, los autores y el enlace del repositorio.

## Datos y respaldo

Los datos viven en tu home, no en el repositorio:

```text
~/.bether/
├── bookmarks.db   # base SQLite
└── betherlog      # registro de operaciones
```

La carpeta se crea automáticamente la primera vez. Para respaldar:

```bash
cp ~/.bether/bookmarks.db ~/.bether/bookmarks.backup.db
```

## Estructura

```text
main.py             # interfaz de línea de comandos y cableado
bether/
├── config.py       # rutas de datos (~/.bether)
├── errors.py       # excepciones del dominio
├── logger.py       # registro de eventos con fecha
├── manager.py      # reglas: validar, agregar, eliminar, filtrar
├── presenter.py    # tablas y mensajes de error
├── storage.py      # modelos Workspace/Bookmark y consultas SQLAlchemy
└── version.py      # nombre, versión, autores y logo
requirements.txt    # dependencias fijadas
```

## Roadmap

- [ ] Exportar e importar marcadores en JSON.
- [ ] Abrir marcadores con `bt open <id>`.
- [ ] Editar y mover marcadores sin borrar y volver a agregar.
- [ ] Nombres automáticos legibles (dominio en vez de URL completa).
- [ ] Mensajes de error por `stderr` y códigos de salida.
- [ ] Tests automatizados con `pytest`.
- [ ] Empaquetado con `pyproject.toml` y entry point.

## Licencia

GPL-3.0. Ver el archivo [`LICENSE`](LICENSE).
