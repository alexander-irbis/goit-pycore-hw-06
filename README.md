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

## Project layout

```
src/goit_pycore_hw_06/
    fields/              # value objects (leaf nodes, no dependencies)
        name.py          # Name — stores original + normalized form
        phone.py         # Phone — readonly wrapper, validates 10 digits
    record.py            # Record — entity, holds Name + set of Phones
    address_book.py      # AddressBook — aggregate, dict keyed by normalized name
    formatters/          # presentation layer (depends on domain, not vice versa)
        base.py          # ShellFormatter ABC — __str__ with optional ANSI color
        shell.py         # NameFormatter, PhoneFormatter, RecordFormatter, BookFormatter
tests/
    test_fields.py
    test_record.py
    test_address_book.py
    test_formatters.py
```

## Architecture

### Domain vs presentation

The domain layer (`fields/`, `record.py`, `address_book.py`) contains pure
business logic with no awareness of how objects are displayed.  Domain classes
implement `__repr__` (developer introspection) but not `__str__` (user-facing
output).

The presentation layer (`formatters/`) is responsible for rendering domain
objects as text.  Each formatter wraps a domain object and implements
`display()` → plain text.  The base class `ShellFormatter` provides `__str__`
that optionally wraps the output in ANSI color codes:

```python
class ShellFormatter(ABC):
    def __init__(self, *, color: str = ""):
        self._color = color

    @abstractmethod
    def display(self) -> str: ...

    def __str__(self) -> str:
        text = self.display()
        if self._color:
            return f"{self._color}{text}{RESET}"
        return text
```

This separation keeps the domain testable and reusable — a different consumer
(web, API, TUI) would add its own formatter without touching the domain.

### Why `__repr__` stays in domain

`__repr__` is a developer tool: it shows how to reconstruct the object
(`Phone('0501234567')`), appears in debugger output and test failures.  This is
introspection, not presentation — it belongs with the object itself.

`__str__`, on the other hand, produces user-facing text ("how should this look
in the terminal?").  That decision depends on the output medium, so it lives in
the formatter layer.

### Why AddressBook uses composition, not `UserDict`

`AddressBook` wraps a private `dict` instead of inheriting from `UserDict`.
Inheriting from `UserDict` would expose the full dict API (`__setitem__`,
`pop`, `update`, `clear`, etc.), allowing callers to bypass the aggregate's
validation — duplicate checks and name normalization.

Overriding every mutating method to restore invariants defeats the purpose of
inheritance: the "free" methods become a liability, not a benefit.  With
composition, `AddressBook` exposes only the operations that make domain sense
(`add_record`, `find`, `delete`, iteration) and the internal `dict` remains
inaccessible.  The aggregate controls its boundary.

`UserDict` is a good fit for general-purpose collection utilities.  For a
domain aggregate with rules, composition is the right choice.

### Dependency direction

```
formatters/ ──→ record.py ──→ fields/
                address_book.py ──→ record.py
```

Dependencies flow one way: presentation → domain → value objects.  The domain
layer has zero imports from `formatters/`.
