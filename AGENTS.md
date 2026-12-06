# AGENTS.md

Bether (formerly Flink) is a small Spanish-language Python CLI bookmark manager
backed by SQLite/SQLAlchemy. The global command is `bt`; the entrypoint is
`main.py`. There is no test suite, linter, CI, packaging config, or lockfile —
`requirements.txt` pins exact versions.

## Run / verify

- Setup (the venv is gitignored): `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
- Run from the repo root: `venv/bin/python main.py bm`, `venv/bin/python main.py bm ad <url>`, `venv/bin/python main.py bm rm <id>`, `venv/bin/python main.py bm op <id>`, `venv/bin/python main.py bm ed <id> -n <nombre>`, `venv/bin/python main.py ws`, `venv/bin/python main.py ws rm <id>`, `venv/bin/python main.py ws op <id>`, `venv/bin/python main.py ws ed <id> -n <nombre>`, `venv/bin/python main.py v`.
- The installed `bt` wrapper at `~/.local/bin/bt` runs `$HOME/Bether/venv/bin/python $HOME/Bether/main.py`.
- There are no tests. Verify changes by exercising the CLI.
- To avoid touching real data, point `HOME` at a temp directory: `HOME=/tmp/opencode/bt-test venv/bin/python main.py bm`. `Path.home()` in `bether/config.py` follows `$HOME`.

## CLI grammar

Bether uses `bt <recurso> [<accion>] [opciones]`:

- `recurso`: `bm` (bookmarks), `ws` (workspaces), `v` (version).
- `accion`: `ad` (add, bookmarks only), `rm` (remove), `op` (open), `ed` (edit). If omitted, the command lists.
- `main.py` stores the chosen resource in `dest="recurso"` and the chosen action in `dest="accion"`.
- When no action is given, `args.accion` is `None`; the dispatcher uses `args.accion or "ls"`.
- `bt v` has no `accion` attribute. Branch on `args.recurso` before reading `args.accion`.
- Flags must come **after** the action: `bt bm ad <url> -w Estudio` works; `bt bm -w Estudio ad <url>` loses the workspace because the nested subparser overwrites it.
- The old flat commands (`show`, `add`, `delete`, `workspaces`, `delete-workspace`, `version`) were removed. There are no aliases.

## Data

- `~/.bether/bookmarks.db` (SQLite) and `~/.bether/betherlog` (append-only log), defined in `bether/config.py`; independent of the current working directory.
- `bookmarks.db`, `betherlog`, and `*.db*` are gitignored and must not be committed.
- Schema is created by `Base.metadata.create_all` in `Almacen.__init__`; there are no migrations. Model changes do not apply to an existing `bookmarks.db` — delete it or migrate manually.

## Architecture

- `main.py`: argparse wiring (nested subparsers), command dispatch, and the single top-level `except BetherError`. No business rules.
- `bether/manager.py`: business rules (URL validation, default workspace `All`, protecting `All`, editing bookmarks, renaming workspaces), orchestrates storage and the log.
- `bether/storage.py`: SQLAlchemy models and queries only.
- `bether/presenter.py`: tabulate tables and error-to-text translation.
- `bether/logger.py`: append-only log writer.
- `bether/errors.py`: domain exceptions (`BetherError` and subclasses).
- `bether/config.py`: data paths.
- `bether/version.py`: name, version, authors, logo.

## Gotchas

- `consultar_bm` filters dates with `.like()` on a `DateTime` column; this only works under SQLite.
- `Bookmark.time` uses `func.now()` (UTC) while the logger uses local `datetime.now()`; the two timestamps differ by the timezone offset.
- `consultar_ws` counts with `len(w.bookmarks)`, which loads every bookmark (N+1).
- `_generar_nombres` builds a readable name from the URL (host without `www.` plus path); `ad` and `ed -n ""` use it.
- Duplicate URLs are allowed on purpose (the same URL can live in different workspaces).
- `bt ws rm` deletes the workspace and all its bookmarks via cascade, without confirmation. `All` is protected from both `rm` and `ed`.
- Workspace names are `UNIQUE` but case-sensitive in SQLite: `Estudio` and `estudio` are different workspaces. Name lookups in `guardar_bm`, `consultar_bm`, `actualizar_bm`, and `obtener_ws_por_nombre` are exact matches.
- In `ed`, `None` means "leave unchanged" and `""` means "clear": `bt bm ed` with no flags exits 2; `-t ""` clears tags, `-n ""` regenerates the name, and `-u ""` is rejected as an invalid URL.
- Domain errors go to `stderr` with exit code 1; success exits 0 and argparse usage errors exit 2. `main()` returns the code and `sys.exit(main())` propagates it. `SIGPIPE` is restored to `SIG_DFL` so `bt bm | head` does not traceback.
- Bookmark ids and workspace ids are independent sequences and can collide; this is why the resource (`bm`/`ws`) is explicit in the command.

## Conventions

- Identifiers, comments, CLI help, and user-facing strings are in Spanish — keep new code consistent.
- Keep new code in the existing layers; do not import upward (for example, `storage` must not import `manager`).
- `main.py` = CLI wiring only; business logic in `bether/manager.py`; SQLAlchemy models/queries in `bether/storage.py`; presentation in `bether/presenter.py`.
- Commit in small, single-purpose commits (`feat:`, `fix:`, `refactor:`, `docs:`).
