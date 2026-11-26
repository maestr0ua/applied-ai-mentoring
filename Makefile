.PHONY: format check test

format:
	uv run ruff format work/hw001-python-diagnostic

check:
	uv run ruff format --check work/hw001-python-diagnostic
	uv run ruff check work/hw001-python-diagnostic
	uv run pyright
	uv run pytest

test:
	uv run pytest
