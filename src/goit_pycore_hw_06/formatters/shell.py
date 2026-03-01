from ..address_book import AddressBook
from ..fields import Name, Phone
from ..record import Record
from .base import ShellFormatter


class NameFormatter(ShellFormatter):
    def __init__(self, name: Name, *, color: str = "") -> None:
        super().__init__(color=color)
        self._name = name

    def display(self) -> str:
        return self._name.value


class PhoneFormatter(ShellFormatter):
    def __init__(self, phone: Phone, *, color: str = "") -> None:
        super().__init__(color=color)
        self._phone = phone

    def display(self) -> str:
        return self._phone.value


class RecordFormatter(ShellFormatter):
    def __init__(self, record: Record, *, color: str = "") -> None:
        super().__init__(color=color)
        self._record = record

    def display(self) -> str:
        phones = "; ".join(sorted(p.value for p in self._record.phones))
        name = self._record.name.value
        if phones:
            return f"{name}: {phones}"
        return name


class BookFormatter(ShellFormatter):
    def __init__(self, book: AddressBook, *, color: str = "") -> None:
        super().__init__(color=color)
        self._book = book

    def display(self) -> str:
        if not self._book:
            return "(empty)"
        lines = []
        for record in self._book:
            fmt = RecordFormatter(record)
            lines.append(fmt.display())
        return "\n".join(sorted(lines))
