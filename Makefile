UV := uv run

.PHONY: docs

docs:
	cd docs && $(UV) make livehtml

install:
	uv sync --all-groups

lint:
	uv run pre-commit run --all-files

format:
	uv run ruff format .
	uv run ruff check --fix .

build:
	uv run sphinx-build -W -b html docs docs/_build

check: lint build

.PHONY: install lint build check format
