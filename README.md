# Bether

```text
  ____   _____  _____  _   _  _____  ____
 | __ ) | ____||_   _|| | | || ____||  _ \
 |  _ \ |  _|    | |  | |_| ||  _|  | |_) |
 | |_) || |___    | |  |  _  || |___ |  _ <
 |____/ |_____|  |_|  |_| |_||_____||_| \_\
```

**Tus marcadores, en la terminal.** Guarda enlaces con nombre, etiquetas y
workspaces, y encuéntralos con filtros combinables. Todo vive en un archivo
SQLite local: sin cuentas, sin nube y sin navegador.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-GPLv3-blue)
![Version](https://img.shields.io/badge/Version-2.3.0-blue)

## ¿Por qué Bether?

- **Rápido.** Un comando y el enlace queda guardado.
- **Local.** Tus datos viven en `~/.bether/`; nada sale de tu máquina.
- **Simple.** Python y SQLite, sin servidores ni dependencias pesadas.
- **Organizado.** Workspaces y etiquetas para separar contextos.
- **Sin duplicados forzados.** La misma URL puede vivir en varios workspaces.

## Características

- Agregar marcadores con **nombre**, **etiquetas** y **workspace**.
- Filtrar por workspace, etiqueta, nombre, URL o fecha, y combinar filtros.
- Validación de URLs al guardar.
- Nombres automáticos legibles a partir de la URL.
- Abrir un marcador o todos los de un workspace en el navegador.
- Editar un marcador sin borrarlo: enlace, nombre, etiquetas o workspace.
- Workspaces con conteo de marcadores y borrado en cascada.
- Renombrar workspaces sin mover sus marcadores.
- Registro de operaciones en un log con fecha y hora.
- Errores por `stderr` y códigos de salida compatibles con Unix.
- Datos locales en `~/.bether/`, independientes del directorio actual.
- Se puede usar como `bt` desde cualquier carpeta.
- La misma URL puede guardarse en distintos workspaces.

## Instalación

Requiere Python 3 y Git.

### 1. Clona y prepara el entorno

```bash
git clone https://github.com/tebadev/Bether.git
cd Bether
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Crea el comando global `bt` (opcional)

Para no escribir `python3 main.py` ni activar el venv cada vez:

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

Si prefieres no instalarlo, usa `venv/bin/python main.py` desde la carpeta del
proyecto. Todos los ejemplos siguientes funcionan igual con `bt` o con
`venv/bin/python main.py`.

## Inicio rápido

```bash
bt bm ad https://python.org -n "Python" -t "python,docs" -w Estudio
bt bm -w Estudio
bt ws
```

## Cómo se leen los comandos

Bether usa una gramática de **recurso + acción**:

```text
bt <recurso> [<acción>] [opciones]
```

| Recurso | Qué maneja |
|---|---|
| `bm` | Marcadores (*bookmarks*) |
| `ws` | Workspaces |
| `v` | Versión del programa |

Si omites la acción, Bether **lista**:

```bash
bt bm     # lista todos los marcadores
bt ws     # lista todos los workspaces
```

Las acciones disponibles son:

| Acción | Significado |
|---|---|
| `ad` | agregar |
| `rm` | eliminar |
| `op` | abrir en el navegador |
| `ed` | editar |

Así, `bt bm ad https://python.org` se lee como
**Bether → marcadores → agregar → python.org**.

> **¿Por qué `bm` y `ws` en vez de un solo `rm`?** Porque los ids de marcadores
> y de workspaces son independientes y pueden coincidir. `bt bm rm 1` y
> `bt ws rm 1` eliminan cosas distintas sin ambigüedad.

## Referencia de comandos

### Marcadores

#### Listar

```bash
bt bm                        # todos
bt bm -w Estudio             # por workspace
bt bm -t python              # por etiqueta
bt bm -n Python              # por nombre
bt bm -u python.org          # por URL
bt bm -d 2026-11-29          # por fecha
bt bm -w Estudio -t python   # filtros combinados
```

Todos los filtros son búsquedas parciales y se pueden combinar.

| Opción | Descripción |
|---|---|
| `-w`, `--workspace` | Filtra por workspace |
| `-t`, `--tags` | Filtra por etiqueta |
| `-n`, `--name` | Filtra por nombre |
| `-u`, `--url` | Filtra por URL |
| `-d`, `--date` | Filtra por fecha (`YYYY`, `YYYY-MM`, `YYYY-MM-DD`…) |

Ejemplo de salida:

```text
  id  name    url                 tags         time                 workspace
----  ------  ------------------  -----------  -------------------  -----------
   1  Python  https://python.org  python,docs  2026-11-29 22:00:00  Estudio
```

#### Agregar

```bash
bt bm ad https://ejemplo.com
bt bm ad https://python.org -n "Python oficial" -t "python,docs" -w Estudio
```

| Opción | Descripción | Por defecto |
|---|---|---|
| `-n`, `--name` | Nombre del marcador | La URL |
| `-t`, `--tags` | Etiquetas separadas por coma | vacío |
| `-w`, `--workspace` | Workspace donde se guarda | `All` |

> Los flags van **después** de la acción:
> `bt bm ad https://x -w Estudio` funciona;
> `bt bm -w Estudio ad https://x` pierde el workspace.

#### Eliminar

```bash
bt bm rm 1
```

Elimina el marcador con ese id. Si no existe, muestra un mensaje de error.

#### Abrir en el navegador

```bash
bt bm op 1
```

Abre la URL del marcador con el navegador por defecto del sistema. Si el id no
existe, muestra un mensaje de error.

#### Editar

```bash
bt bm ed 1 -n "Docs de Python"          # cambiar el nombre
bt bm ed 1 -t "python,docs,web"         # cambiar las etiquetas
bt bm ed 1 -w Trabajo                   # mover a otro workspace
bt bm ed 1 -u https://python.org/       # cambiar el enlace
bt bm ed 1 -n "Nuevo" -t "a,b" -w Datos -u https://x.com
```

| Opción | Descripción |
|---|---|
| `-u`, `--url` | Nuevo enlace (se valida igual que al agregar) |
| `-n`, `--name` | Nuevo nombre (`-n ""` lo regenera desde la URL) |
| `-t`, `--tags` | Nuevas etiquetas (`-t ""` las vacía) |
| `-w`, `--workspace` | Nuevo workspace (se crea si no existe) |

El id y la fecha de creación no cambian. Si el valor nuevo es igual al actual,
Bether responde `sin cambios` y no escribe en la base.

> El nombre **no** se regenera solo al cambiar la URL: así no se pisa un nombre
> que elegiste tú. Si quieres el nombre automático, pasa `-n ""`.

Sin ninguna opción, `bt bm ed 1` no hace nada y devuelve el código de salida 2,
porque el comando no indica qué cambiar.

### Workspaces

#### Listar

```bash
bt ws
```

```text
  id  name       bookmarks
----  -------  -----------
   1  All                1
   2  Estudio            1
```

El workspace `All` se crea automáticamente y es el valor por defecto al agregar.

#### Eliminar

```bash
bt ws rm 2
```

> ⚠️ Elimina el workspace **y todos sus marcadores** en cascada, sin confirmación.
> Usa el id que muestra `bt ws`. El workspace `All` no se puede eliminar.

#### Abrir en el navegador

```bash
bt ws op 2
```

Abre en pestañas todas las URLs del workspace indicado. Si el workspace no
existe, muestra un mensaje de error; si está vacío, lo indica sin abrir nada.

#### Renombrar

```bash
bt ws ed 2 -n Proyecto
```

| Opción | Descripción |
|---|---|
| `-n`, `--name` | Nuevo nombre (obligatorio) |

Renombra el workspace sin tocar sus marcadores: la relación es por id, así que
siguen dentro. El nombre no puede quedar vacío ni repetirse, y `All` no se puede
renombrar.

El nombre distingue mayúsculas: `Estudio` y `estudio` son dos workspaces
distintos, igual que en la base de datos.

### Versión

```bash
bt v
```

Muestra el logo, la versión, los autores y el enlace del repositorio.

## Salida y códigos de salida

Bether sigue la convención de Unix: el resultado va por **stdout** y los
errores por **stderr**.

| Situación | Flujo | Código |
|---|---|---:|
| Listados, confirmaciones y `bt v` | stdout | 0 |
| Resultado vacío (`No hay marcadores.`) | stdout | 0 |
| Error de dominio (id inexistente, URL inválida) | stderr | 1 |
| Error de uso (opción o recurso inválido) | stderr | 2 |

Eso permite separar el resultado de los errores:

```bash
bt bm > marcadores.txt            # solo el resultado
bt bm op 99 2> errores.txt        # solo el error
bt bm > salida.txt 2> errores.txt # cada uno en su archivo
```

Y comprobar el resultado desde un script:

```bash
bt bm op 99
echo $?   # 1
```

## Ejemplos

Un flujo típico:

```bash
# Guardar tres enlaces en contextos distintos
bt bm ad https://docs.python.org -n "Docs de Python" -t "python,docs" -w Estudio
bt bm ad https://github.com -n "GitHub" -t "dev" -w Trabajo
bt bm ad https://news.ycombinator.com -n "Hacker News" -t "noticias"

# Ver todo lo de Estudio
bt bm -w Estudio

# Buscar por etiqueta y nombre a la vez
bt bm -t python -n Docs

# Ver workspaces y cuántos marcadores tiene cada uno
bt ws

# Borrar un marcador por id
bt bm rm 2
```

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
├── manager.py      # reglas: validar, agregar, editar, eliminar, filtrar
├── presenter.py    # tablas y mensajes de error
├── storage.py      # modelos Workspace/Bookmark y consultas SQLAlchemy
└── version.py      # nombre, versión, autores y logo
requirements.txt    # dependencias fijadas
```

## Roadmap

- [ ] Exportar e importar marcadores en JSON.
- [ ] Crear workspaces vacíos (`bt ws ad`).
- [ ] Empaquetado con `pyproject.toml` y entry point.
- [ ] Instalador con `curl` + `.sh` e instalación de la completación bash.

## Licencia

GPL-3.0. Ver el archivo [`LICENSE`](LICENSE).
