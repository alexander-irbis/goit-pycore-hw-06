from goit_pycore_hw_06 import AddressBook, Record
from goit_pycore_hw_06.fields import Name, Phone
from goit_pycore_hw_06.formatters import (
    RESET,
    BookFormatter,
    NameFormatter,
    PhoneFormatter,
    RecordFormatter,
)


class TestNameFormatter:
    def test_display_plain(self):
        fmt = NameFormatter(Name("John Doe"))
        assert fmt.display() == "John Doe"

    def test_str_no_color(self):
        fmt = NameFormatter(Name("John Doe"))
        assert str(fmt) == "John Doe"

    def test_str_with_color(self):
        color = "\033[32m"
        fmt = NameFormatter(Name("John Doe"), color=color)
        assert str(fmt) == f"{color}John Doe{RESET}"


class TestPhoneFormatter:
    def test_display_plain(self):
        fmt = PhoneFormatter(Phone("0501234567"))
        assert fmt.display() == "0501234567"

    def test_str_with_color(self):
        color = "\033[33m"
        fmt = PhoneFormatter(Phone("0501234567"), color=color)
        assert str(fmt) == f"{color}0501234567{RESET}"


class TestRecordFormatter:
    def test_display_with_phones(self):
        r = Record("John")
        r.add_phone("0501234567")
        r.add_phone("0509876543")
        fmt = RecordFormatter(r)
        result = fmt.display()
        assert result.startswith("John: ")
        assert "0501234567" in result
        assert "0509876543" in result

    def test_display_no_phones(self):
        r = Record("John")
        fmt = RecordFormatter(r)
        assert fmt.display() == "John"

    def test_str_with_color(self):
        r = Record("John")
        r.add_phone("0501234567")
        color = "\033[36m"
        fmt = RecordFormatter(r, color=color)
        result = str(fmt)
        assert result.startswith(color)
        assert result.endswith(RESET)


class TestBookFormatter:
    def test_display_empty(self):
        book = AddressBook()
        fmt = BookFormatter(book)
        assert fmt.display() == "(empty)"

    def test_display_sorted(self):
        book = AddressBook()
        r1 = Record("Bob")
        r1.add_phone("0501111111")
        r2 = Record("Alice")
        r2.add_phone("0502222222")
        book.add_record(r1)
        book.add_record(r2)
        fmt = BookFormatter(book)
        lines = fmt.display().split("\n")
        assert lines[0].startswith("Alice")
        assert lines[1].startswith("Bob")

    def test_str_with_color(self):
        book = AddressBook()
        book.add_record(Record("John"))
        color = "\033[35m"
        fmt = BookFormatter(book, color=color)
        result = str(fmt)
        assert result.startswith(color)
        assert result.endswith(RESET)
