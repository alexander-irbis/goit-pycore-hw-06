from collections.abc import Iterator

from .fields import Name
from .record import Record


class AddressBook:
    """Address book — aggregate root.

    Stores records keyed by normalized contact name.
    """

    def __init__(self) -> None:
        self._records: dict[str, Record] = {}

    def add_record(self, record: Record) -> None:
        key = record.name.normalized
        if key in self._records:
            raise ValueError(f"Record {record.name.value!r} already exists")
        self._records[key] = record

    def find(self, name: str) -> Record | None:
        return self._records.get(Name.normalize(name))

    def delete(self, name: str) -> None:
        key = Name.normalize(name)
        if key not in self._records:
            raise KeyError(f"Record {name!r} not found")
        del self._records[key]

    def __len__(self) -> int:
        return len(self._records)

    def __iter__(self) -> Iterator[Record]:
        return iter(self._records.values())

    def __repr__(self) -> str:
        return f"AddressBook({list(self._records.values())!r})"
