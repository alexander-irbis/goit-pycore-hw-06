# goit-pycore-hw-06

## Requirements

- Python 3.14+
- uv

## Quick start

```bash
uv sync
uv run pytest
```

## Git hooks (optional, check-only)

This repository ships a **check-only** hooks set under `.githooks/`:

- `pre-commit`: `ruff format --check` + `ruff check`
- `pre-push`: `pytest`

To activate:

```bash
git config --local core.hooksPath .githooks
```
