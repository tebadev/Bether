# AGENTS.md

Bether (formerly Flink) is a small Spanish-language Python CLI bookmark manager backed by SQLite/SQLAlchemy. The global command is `bt`; the entrypoint is `main.py`. There is no test suite, linter, CI, packaging config, or lockfile — `requirements.txt` pins exact versions.

## Run / verify

- Setup (the venv is gitignored): `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
- Run from the repo root: `venv/bin/python main.py show`, `venv/bin/python main.py add <url>`, `venv/bin/python main.py delete <id>`.
- The installed `bt` wrapper at `~/.local/bin/bt` runs `$HOME/Bether/venv/bin/python $HOME/Bether/main.py`.
- There are no tests. Verify changes by exercising the CLI.
- To avoid touching real data, point `HOME` at a temp directory: `HOME=/tmp/opencode/bt-test venv/bin/python main.py show`. `Path.home()` in `bether/config.py` follows `$HOME`.

## Data

- `~/.bether/bookmarks.db` (SQLite) and `~/.bether/betherlog` (append-only log), defined in `bether/config.py`; independent of the current working directory.
- `bookmarks.db`, `betherlog`, and `*.db*` are gitignored and must not be committed.
- Schema is created by `Base.metadata.create_all` in `Almacen.__init__`; there are no migrations. Model changes do not apply to an existing `bookmarks.db` — delete it or migrate manually.

## Architecture

- `main.py`: argparse wiring, command dispatch, and the single top-level `except BetherError`. No business rules.
- `bether/manager.py`: business rules (URL validation, default workspace `All`, protecting `All`), orchestrates storage and the log.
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
- `_generar_nombres` returns the URL unchanged; automatic names are pending.
- Duplicate URLs are allowed on purpose (the same URL can live in different workspaces).
- `delete-workspace` deletes the workspace and all its bookmarks via cascade, without confirmation. `All` is protected.
- Errors print to stdout and the process exits 0; `stderr` and exit codes are pending.

## Conventions

- Identifiers, comments, CLI help, and user-facing strings are in Spanish — keep new code consistent.
- Keep new code in the existing layers; do not import upward (for example, `storage` must not import `manager`).
- `main.py` = CLI wiring only; business logic in `bether/manager.py`; SQLAlchemy models/queries in `bether/storage.py`; presentation in `bether/presenter.py`.
- Commit in small, single-purpose commits (`feat:`, `fix:`, `refactor:`, `docs:`).
