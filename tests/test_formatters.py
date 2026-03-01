from goit_pycore_hw_06 import AddressBook, Record
from goit_pycore_hw_06.fields import Name, Phone
from goit_pycore_hw_06.formatters import (
    RESET,
    BookFormatter,
    Lang,
    NameFormatter,
    PhoneFormatter,
    RecordFormatter,
)

# --- NameFormatter (locale-independent) ---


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

    def test_lang_does_not_affect_name(self):
        for lang in Lang:
            fmt = NameFormatter(Name("John Doe"), lang=lang)
            assert fmt.display() == "John Doe"


# --- PhoneFormatter ---


class TestPhoneFormatter:
    def test_display_en(self):
        fmt = PhoneFormatter(Phone("0501234567"))
        assert fmt.display() == "(050) 123-4567"

    def test_display_de(self):
        fmt = PhoneFormatter(Phone("0501234567"), lang=Lang.DE)
        assert fmt.display() == "050 1234567"

    def test_display_uk(self):
        fmt = PhoneFormatter(Phone("0501234567"), lang=Lang.UK)
        assert fmt.display() == "050 123 45 67"

    def test_str_with_color(self):
        color = "\033[33m"
        fmt = PhoneFormatter(Phone("0501234567"), color=color)
        assert str(fmt) == f"{color}(050) 123-4567{RESET}"


# --- RecordFormatter ---


class TestRecordFormatter:
    def test_display_en_with_phones(self):
        r = Record("John")
        r.add_phone("0501234567")
        fmt = RecordFormatter(r)
        assert fmt.display() == "Contact name: John | phones: (050) 123-4567"

    def test_display_de_with_phones(self):
        r = Record("John")
        r.add_phone("0501234567")
        fmt = RecordFormatter(r, lang=Lang.DE)
        assert fmt.display() == "Kontaktname: John | Telefone: 050 1234567"

    def test_display_uk_with_phones(self):
        r = Record("John")
        r.add_phone("0501234567")
        fmt = RecordFormatter(r, lang=Lang.UK)
        assert fmt.display() == "Контактне ім'я: John | телефони: 050 123 45 67"

    def test_display_no_phones(self):
        r = Record("John")
        fmt = RecordFormatter(r)
        assert fmt.display() == "Contact name: John"

    def test_display_no_phones_uk(self):
        r = Record("John")
        fmt = RecordFormatter(r, lang=Lang.UK)
        assert fmt.display() == "Контактне ім'я: John"

    def test_multiple_phones_sorted(self):
        r = Record("John")
        r.add_phone("0509876543")
        r.add_phone("0501234567")
        fmt = RecordFormatter(r)
        result = fmt.display()
        assert result == "Contact name: John | phones: (050) 123-4567; (050) 987-6543"

    def test_str_with_color(self):
        r = Record("John")
        r.add_phone("0501234567")
        color = "\033[36m"
        fmt = RecordFormatter(r, color=color)
        result = str(fmt)
        assert result.startswith(color)
        assert result.endswith(RESET)


# --- BookFormatter ---


class TestBookFormatter:
    def test_display_empty_en(self):
        book = AddressBook()
        fmt = BookFormatter(book)
        assert fmt.display() == "(empty)"

    def test_display_empty_de(self):
        book = AddressBook()
        fmt = BookFormatter(book, lang=Lang.DE)
        assert fmt.display() == "(leer)"

    def test_display_empty_uk(self):
        book = AddressBook()
        fmt = BookFormatter(book, lang=Lang.UK)
        assert fmt.display() == "(порожньо)"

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
        assert lines[0].startswith("Contact name: Alice")
        assert lines[1].startswith("Contact name: Bob")

    def test_display_sorted_uk(self):
        book = AddressBook()
        r1 = Record("Bob")
        r1.add_phone("0501111111")
        r2 = Record("Alice")
        r2.add_phone("0502222222")
        book.add_record(r1)
        book.add_record(r2)
        fmt = BookFormatter(book, lang=Lang.UK)
        lines = fmt.display().split("\n")
        assert lines[0].startswith("Контактне ім'я: Alice")
        assert lines[1].startswith("Контактне ім'я: Bob")

    def test_str_with_color(self):
        book = AddressBook()
        book.add_record(Record("John"))
        color = "\033[35m"
        fmt = BookFormatter(book, color=color)
        result = str(fmt)
        assert result.startswith(color)
        assert result.endswith(RESET)
