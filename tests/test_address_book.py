import pytest

from goit_pycore_hw_06.address_book import AddressBook
from goit_pycore_hw_06.record import Record


class TestAddressBook:
    def test_empty_book(self):
        book = AddressBook()
        assert len(book) == 0

    def test_add_record(self):
        book = AddressBook()
        book.add_record(Record("John"))
        assert len(book) == 1

    def test_add_duplicate_raises(self):
        book = AddressBook()
        book.add_record(Record("John"))
        with pytest.raises(ValueError, match="already exists"):
            book.add_record(Record("John"))

    def test_add_duplicate_case_insensitive(self):
        book = AddressBook()
        book.add_record(Record("John"))
        with pytest.raises(ValueError, match="already exists"):
            book.add_record(Record("JOHN"))

    def test_find_existing(self):
        book = AddressBook()
        book.add_record(Record("John"))
        assert book.find("John") is not None
        assert book.find("John").name.value == "John"

    def test_find_case_insensitive(self):
        book = AddressBook()
        book.add_record(Record("John"))
        assert book.find("JOHN") is not None

    def test_find_missing(self):
        book = AddressBook()
        assert book.find("John") is None

    def test_delete(self):
        book = AddressBook()
        book.add_record(Record("John"))
        book.delete("John")
        assert len(book) == 0

    def test_delete_case_insensitive(self):
        book = AddressBook()
        book.add_record(Record("John"))
        book.delete("JOHN")
        assert len(book) == 0

    def test_delete_missing_raises(self):
        book = AddressBook()
        with pytest.raises(KeyError, match="not found"):
            book.delete("John")

    def test_iteration(self):
        book = AddressBook()
        book.add_record(Record("Alice"))
        book.add_record(Record("Bob"))
        names = {r.name.value for r in book}
        assert names == {"Alice", "Bob"}

    def test_len(self):
        book = AddressBook()
        book.add_record(Record("Alice"))
        book.add_record(Record("Bob"))
        book.add_record(Record("Charlie"))
        assert len(book) == 3
