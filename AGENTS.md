# AGENTS.md

Flink is a small Spanish-language Python CLI bookmark manager backed by SQLite/SQLAlchemy. There is no test suite, linter, CI, packaging config, or lockfile — `requirements.txt` pins exact versions and `fk.py` is the only entrypoint.

## Run / verify

- Setup (venv already exists locally but is gitignored): `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
- Run from the repo root: `python3 fk.py show`, `python3 fk.py add <url>`, `python3 fk.py delete <id>`.
- Verify changes by exercising the CLI; there are no tests. To avoid touching real data, run from a temp directory (see path quirk below) and delete the generated files afterward.

## Gotchas

- `fk.py` hardcodes relative paths `bookmarks.db` and `flinklog`, so both are created in the **current working directory**, not next to the code.
- Schema is created by `Base.metadata.create_all` in `Almacen.__init__`; there are no migrations. Changes to models in `flink/storage.py` will not apply to an existing `bookmarks.db` — delete it or migrate manually.
- argparse uses `prog="tk"`, so help/usage text says `tk` even though the script is `fk.py`.
- `consultar_bm` calls `.like()` on a `DateTime` column, which only works under SQLite.
- `manager` is a lowercase class name; `eliminar_marcador` returns `None` on success (only returns `"No existe"` on failure), so successful deletes print `None`.

## Conventions

- Code identifiers, comments, CLI help, and user-facing strings are in Spanish — keep new code consistent.
- `fk.py` = CLI wiring only; business logic in `flink/manager.py`; SQLAlchemy models/queries in `flink/storage.py`; append-only event log in `flink/logger.py`.
- `bookmarks.db`, `flinklog`, and `*.db*` are gitignored and must not be committed.
- README "Pendiente" lists intended work (duplicate-URL prevention, auto names, tags/workspaces CLI, stdout/stderr separation); `_generar_nombres` currently just returns the URL.
