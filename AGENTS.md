# AGENTS.md

First Django Admin is a Sphinx tutorial that teaches Django's admin panel for data entry. The example Django project lives in `project/` and matches the code shown in the lessons, so keep the two in sync.

## Important rule

The lessons in `docs/` are the product. Do not change lesson text, screenshots or code samples without asking Ben first. Fixes to tooling, config and CI are fine.

## Setup and checks

- `make install` installs the Python dependencies with uv.
- `make lint` runs pre-commit (ruff, codespell, actionlint and more) on every file.
- `make build` builds the Sphinx docs into `docs/_build/`.
- `make check` runs lint and build. Run it before you push.
- `make docs` or `make serve` starts a live-reloading preview server.
- `make format` runs ruff on the example project.
- The docs build already prints two warnings (a toctree entry named `prereqs` that does not exist, and `prereq.md` missing from the toctree), so `make build` does not fail on warnings. Ask Ben before fixing them.

## Deploys

Merging to `main` deploys the docs to Amazon S3 through the docs workflow. Do not change how deploys work without asking Ben.

## Notes

- Dependencies are managed with uv. Edit `pyproject.toml`, then run `uv lock`.
- Do not read or commit `.env` files.
