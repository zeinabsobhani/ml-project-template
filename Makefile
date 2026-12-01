.PHONY: setup fmt lint test test-unit test-integration check

## setup: install everything and turn on the pre-commit hooks (run once per clone)
setup:
	uv sync
	uv run pre-commit install

## fmt: auto-fix lint findings and format the code
fmt:
	uv run ruff check --fix .
	uv run ruff format .

## lint: the same checks CI runs, without fixing anything
lint:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy

test:
	uv run pytest

test-unit:
	uv run pytest -m "not integration"

test-integration:
	uv run pytest -m integration

## check: everything CI runs; green here means green on GitHub
check: lint test
