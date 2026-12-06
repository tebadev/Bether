<h1 align="center">Bether</h1>

<p align="center">
  <b>Tus marcadores, en la terminal.</b><br>
  Guarda enlaces con nombre, etiquetas y workspaces, y encuéntralos con filtros combinables.<br>
  Todo vive en un archivo SQLite local: sin cuentas, sin nube y sin abrir el navegador.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/License-GPLv3-blue" alt="GPLv3">
  <img src="https://img.shields.io/badge/Version-2.3.0-blue" alt="Versión 2.3.0">
</p>

<p align="center">
  <a href="#demo">Demo</a> •
  <a href="#instalación">Instalación</a> •
  <a href="#uso-rápido">Uso rápido</a> •
  <a href="#referencia-de-comandos">Comandos</a> •
  <a href="#cómo-está-hecho">Diseño</a> •
  <a href="#roadmap">Roadmap</a>
</p>

## Demo

**[Descargar la demo](demo/demo.mp4)** (mp4, 4 MB, 2:31) — recorre todos los comandos,
del alta de un marcador al renombrado de un workspace.

> GitHub no reproduce vídeos dentro del README: descarga el archivo y ábrelo con tu
> reproductor.

Y así se ve por dentro:

```console
$ bt bm
  id  name            url                            tags         time                 workspace
----  --------------  -----------------------------  -----------  -------------------  -----------
   1  Docs de Python  https://docs.python.org        python,docs  2026-12-06 08:17:04  Estudio
   2  GitHub          https://github.com             dev          2026-12-06 08:17:05  Trabajo
   3  Hacker News     https://news.ycombinator.com   noticias     2026-12-06 08:17:06  All
   4  MDN             https://developer.mozilla.org  web,docs     2026-12-06 08:17:07  Estudio
```

## ¿Por qué otro gestor de marcadores?

Porque los marcadores del navegador están encerrados: viven en un perfil, no se
pueden consultar desde un script y se pierden al cambiar de equipo o de
navegador.

Bether los guarda en **un solo archivo SQLite** que puedes copiar, inspeccionar
o respaldar con `cp`. La interfaz es un comando: `bt`. Sin servidor, sin cuenta
y sin sincronización que mantener.

| | Bether | Marcadores del navegador |
|---|---|---|
| Se consulta desde la terminal | ✅ | ❌ |
| Filtros combinables (workspace + tag + nombre + fecha) | ✅ | parcial |
| Se respalda con un `cp` | ✅ | según el perfil |
| Se puede usar en scripts | ✅ | ❌ |
| Interfaz gráfica | ❌ | ✅ |

> **Alcance:** es una herramienta personal, para un solo equipo y una sola
> persona. No hay extensión de navegador, sincronización entre dispositivos ni
> empaquetado en PyPI.

## Instalación

Requiere Python 3 y Git. No hay dependencias del sistema más allá de las de
`requirements.txt`.

### 1. Clona y prepara el entorno

```bash
git clone https://github.com/tebadev/Bether.git
cd Bether
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Crea el comando global `bt`

Para no escribir `python3 main.py` ni activar el entorno cada vez:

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
proyecto. Todos los ejemplos siguientes funcionan igual con `bt`.

### Completación de bash (opcional)

Copia el archivo de completación y vuelve a abrir la terminal:

```bash
mkdir -p ~/.local/share/bash-completion/completions
cp completions/bt ~/.local/share/bash-completion/completions/bt
```

Con eso `bt <TAB>` completa recursos, acciones y nombres de workspaces.

## Uso rápido

```bash
# Guardar un enlace con nombre, etiquetas y workspace
bt bm ad https://docs.python.org -n "Docs de Python" -t "python,docs" -w Estudio

# Ver lo que hay en ese workspace
bt bm -w Estudio

# Ver los workspaces y cuántos marcadores tiene cada uno
bt ws
```

```console
$ bt ws
  id  name       bookmarks
----  -------  -----------
   1  Estudio            2
   2  Trabajo            1
   3  All                1
```

Si omites el nombre, Bether lo genera a partir de la URL
(`https://docs.python.org` → `docs.python.org`).

## Referencia de comandos

### Chuleta

| Comando | Qué hace |
|---|---|
| `bt bm` | Lista y filtra marcadores |
| `bt bm ad <url>` | Agrega un marcador |
| `bt bm rm <id>` | Elimina un marcador |
| `bt bm op <id>` | Abre un marcador en el navegador |
| `bt bm ed <id>` | Edita un marcador |
| `bt ws` | Lista los workspaces |
| `bt ws rm <id>` | Elimina un workspace y sus marcadores |
| `bt ws op <id>` | Abre todos sus marcadores |
| `bt ws ed <id> -n <nombre>` | Renombra un workspace |
| `bt v` | Muestra versión y créditos |

### Cómo se leen los comandos

Bether usa una gramática de **recurso + acción**:

```text
bt <recurso> [<acción>] [opciones]
```

| Recurso | Qué maneja |
|---|---|
| `bm` | Marcadores (*bookmarks*) |
| `ws` | Workspaces |
| `v` | Versión del programa |

| Acción | Significado |
|---|---|
| `ad` | agregar (solo `bm`) |
| `rm` | eliminar |
| `op` | abrir en el navegador |
| `ed` | editar |

Si omites la acción, Bether **lista**. Así, `bt bm ad https://python.org` se lee
como **Bether → marcadores → agregar → python.org**.

> **¿Por qué `bm` y `ws` en vez de un solo `rm`?** Porque los ids de marcadores
> y de workspaces son independientes y pueden coincidir: `bt bm rm 1` y
> `bt ws rm 1` borran cosas distintas sin ambigüedad.

Los flags van **después** de la acción. `bt bm ad https://x -w Estudio`
funciona; `bt bm -w Estudio ad https://x` pierde el workspace.

> `bt -h` muestra esta misma estructura en la terminal, sin abrir el README.

### Marcadores

#### Listar y filtrar

```bash
bt bm                        # todos
bt bm -w Estudio             # por workspace
bt bm -t python              # por etiqueta
bt bm -n Docs                # por nombre
bt bm -u python.org          # por URL
bt bm -d 2026-12             # por fecha
bt bm -w Estudio -t docs     # filtros combinados
```

| Opción | Descripción |
|---|---|
| `-w`, `--workspace` | Filtra por workspace |
| `-t`, `--tags` | Filtra por etiqueta |
| `-n`, `--name` | Filtra por nombre |
| `-u`, `--url` | Filtra por URL |
| `-d`, `--date` | Filtra por fecha (`2026`, `2026-12`, `2026-12-06`…) |

Todos los filtros son búsquedas parciales y se pueden combinar. Sin resultados:

```console
$ bt bm -w NoExiste
No hay marcadores.
```

#### Agregar

```bash
bt bm ad https://ejemplo.com
bt bm ad https://python.org -n "Python oficial" -t "python,docs" -w Estudio
```

| Opción | Descripción | Por defecto |
|---|---|---|
| `-n`, `--name` | Nombre del marcador | generado desde la URL |
| `-t`, `--tags` | Etiquetas separadas por coma | vacío |
| `-w`, `--workspace` | Workspace donde se guarda | `All` |

El workspace se crea si no existe. La URL se valida antes de escribir:

```console
$ bt bm ad no-es-una-url
Error: 'no-es-una-url' no es una URL.
$ echo $?
1
```

#### Eliminar

```bash
bt bm rm 1
```

```console
$ bt bm rm 99
No existe el marcador "99".
$ echo $?
1
```

#### Abrir en el navegador

```bash
bt bm op 1
```

Abre la URL con el navegador por defecto del sistema. El comando no espera a que
cierres la pestaña.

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
Bether responde `sin cambios` y no escribe en la base:

```console
$ bt bm ed 1 -n "Docs de Python"
Marcador "1" sin cambios.
```

> El nombre **no** se regenera solo al cambiar la URL: así no se pisa un nombre
> que elegiste tú. Si quieres el nombre automático, pasa `-n ""`.

Sin ninguna opción, `bt bm ed 1` no hace nada y devuelve el código 2, porque el
comando no indica qué cambiar.

### Workspaces

Un workspace es un contexto: `Estudio`, `Trabajo`, `Lecturas`. `All` se crea
automáticamente y es el valor por defecto al agregar.

#### Listar

```bash
bt ws
```

```console
$ bt ws
  id  name       bookmarks
----  -------  -----------
   1  Estudio            2
   2  Trabajo            1
   3  All                1
```

#### Eliminar

```bash
bt ws rm 2
```

> ⚠️ Elimina el workspace **y todos sus marcadores** en cascada, sin
> confirmación. `All` no se puede eliminar.

#### Abrir en el navegador

```bash
bt ws op 2
```

Abre en pestañas todas las URLs del workspace. Si está vacío, lo indica sin abrir
nada.

#### Renombrar

```bash
bt ws ed 2 -n Proyecto
```

| Opción | Descripción |
|---|---|
| `-n`, `--name` | Nuevo nombre (obligatorio) |

Renombra el workspace sin tocar sus marcadores: la relación es por id, así que
siguen dentro. El nombre no puede quedar vacío ni repetirse, y `All` no se puede
renombrar. Los nombres distinguen mayúsculas: `Estudio` y `estudio` son dos
workspaces distintos.

### Versión

```bash
bt v
```

Muestra la versión, los autores y el enlace del repositorio.

```console
$ bt v
Bether 2.3.0
Gestor de marcadores por línea de comandos.
Desarrolladores: tebadev
GitHub: https://github.com/tebadev/Bether
```

## Salida y códigos de salida

Bether sigue la convención de Unix: el resultado va por **stdout** y los errores
por **stderr**.

| Situación | Flujo | Código |
|---|---|---:|
| Listados, confirmaciones y `bt v` | stdout | 0 |
| Resultado vacío (`No hay marcadores.`) | stdout | 0 |
| Error de dominio (id inexistente, URL inválida) | stderr | 1 |
| Error de uso (opción o recurso inválido) | stderr | 2 |

Eso permite separar resultado y errores:

```bash
bt bm > marcadores.txt             # solo el resultado
bt bm op 99 2> errores.txt         # solo el error
bt bm > salida.txt 2> errores.txt  # cada uno en su archivo
```

Y comprobarlo desde un script:

```bash
bt bm op 99
echo $?   # 1
```

## Datos y respaldo

Todo vive en tu `$HOME`, nunca en el repositorio:

```text
~/.bether/
├── bookmarks.db   # base SQLite
└── betherlog      # registro de operaciones, una línea por evento
```

La carpeta se crea sola la primera vez. Para respaldar:

```bash
cp ~/.bether/bookmarks.db ~/.bether/bookmarks.$(date +%F).db
```

Como es SQLite, también puedes consultarlo con cualquier herramienta:

```bash
sqlite3 ~/.bether/bookmarks.db "select name, url from bookmarks"
```

## Cómo está hecho

El proyecto está separado en capas para que cada cambio tenga un sitio claro:

```text
main.py             # argparse, despacho de comandos y códigos de salida
bether/
├── manager.py      # reglas: validar, agregar, editar, filtrar
├── storage.py      # modelos Workspace/Bookmark y consultas SQLAlchemy
├── presenter.py    # tablas y traducción de errores a texto
├── errors.py       # excepciones del dominio
├── logger.py       # registro de operaciones con fecha
├── config.py       # rutas de datos (~/.bether)
└── version.py      # nombre, versión, autores y logo
```

| Decisión | Motivo |
|---|---|
| SQLite en vez de un JSON | consultas y filtros sin cargar todo en memoria |
| SQLAlchemy en vez de SQL a mano | modelos explícitos y relaciones con cascada |
| Códigos de salida Unix | se puede encadenar con `grep`, `wc` o un script |
| Capas separadas | la CLI no sabe de SQL y el storage no sabe de imprimir |
| Sin deduplicación | la misma URL puede pertenecer a varios contextos |

## Roadmap

- [ ] Exportar e importar marcadores en JSON.
- [ ] Crear workspaces vacíos (`bt ws ad`).
- [ ] Empaquetado con `pyproject.toml` y entry point.
- [ ] Instalador con `curl` + `.sh`.

Lo que queda fuera a propósito: interfaz gráfica, sincronización entre
dispositivos y cualquier dependencia que no esté en `requirements.txt`.

## Licencia

GPL-3.0. Ver [`LICENSE`](LICENSE).
