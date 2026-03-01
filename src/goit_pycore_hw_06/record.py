from .fields import Name, Phone


class Record:
    """Contact record — entity.

    Identity is determined by the contact name.  Holds a mutable set of
    phone numbers.
    """

    def __init__(self, name: str) -> None:
        self._name = Name(name)
        self._phones: set[Phone] = set()

    @property
    def name(self) -> Name:
        return self._name

    @property
    def phones(self) -> frozenset[Phone]:
        return frozenset(self._phones)

    def add_phone(self, phone: str) -> None:
        self._phones.add(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        target = Phone(phone)
        if target not in self._phones:
            raise ValueError(f"Phone {phone!r} not found in record")
        self._phones.discard(target)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        self.remove_phone(old_phone)
        self.add_phone(new_phone)

    def find_phone(self, phone: str) -> Phone | None:
        target = Phone(phone)
        for p in self._phones:
            if p == target:
                return p
        return None

    def __repr__(self) -> str:
        return f"Record({self._name!r}, {self._phones!r})"
