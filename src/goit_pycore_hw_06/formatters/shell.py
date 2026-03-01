from ..address_book import AddressBook
from ..fields import Name, Phone
from ..record import Record
from .base import Lang, ShellFormatter


class NameFormatter(ShellFormatter):
    def __init__(self, name: Name, *, color: str = "", lang: Lang = Lang.EN) -> None:
        super().__init__(color=color, lang=lang)
        self._name = name

    def display(self) -> str:
        return self._name.value


class PhoneFormatter(ShellFormatter):
    def __init__(self, phone: Phone, *, color: str = "", lang: Lang = Lang.EN) -> None:
        super().__init__(color=color, lang=lang)
        self._phone = phone

    def display(self) -> str:
        d = self._phone.value
        match self._lang:
            case Lang.EN:
                return f"({d[:3]}) {d[3:6]}-{d[6:]}"
            case Lang.DE:
                return f"{d[:3]} {d[3:]}"
            case Lang.UK:
                return f"{d[:3]} {d[3:6]} {d[6:8]} {d[8:]}"
            case _:  # pragma: no cover
                raise ValueError(f"Unsupported language: {self._lang}")


_RECORD_LABELS: dict[Lang, tuple[str, str]] = {
    Lang.EN: ("Contact name", "phones"),
    Lang.DE: ("Kontaktname", "Telefone"),
    Lang.UK: ("Контактне ім'я", "телефони"),
}


class RecordFormatter(ShellFormatter):
    def __init__(
        self, record: Record, *, color: str = "", lang: Lang = Lang.EN
    ) -> None:
        super().__init__(color=color, lang=lang)
        self._record = record

    def display(self) -> str:
        contact_label, phones_label = _RECORD_LABELS[self._lang]
        name = self._record.name.value
        phones = "; ".join(
            PhoneFormatter(p, lang=self._lang).display()
            for p in sorted(self._record.phones, key=lambda p: p.value)
        )
        if phones:
            return f"{contact_label}: {name} | {phones_label}: {phones}"
        return f"{contact_label}: {name}"


_EMPTY_LABELS: dict[Lang, str] = {
    Lang.EN: "(empty)",
    Lang.DE: "(leer)",
    Lang.UK: "(порожньо)",
}


class BookFormatter(ShellFormatter):
    def __init__(
        self, book: AddressBook, *, color: str = "", lang: Lang = Lang.EN
    ) -> None:
        super().__init__(color=color, lang=lang)
        self._book = book

    def display(self) -> str:
        if not self._book:
            return _EMPTY_LABELS[self._lang]
        lines = []
        for record in self._book:
            fmt = RecordFormatter(record, lang=self._lang)
            lines.append(fmt.display())
        return "\n".join(sorted(lines))
