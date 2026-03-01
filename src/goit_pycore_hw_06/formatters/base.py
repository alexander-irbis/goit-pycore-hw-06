from abc import ABC, abstractmethod
from enum import Enum

RESET = "\033[0m"


class Lang(Enum):
    """Simplified language enum for locale-aware formatting."""

    EN = "en"
    DE = "de"
    UK = "uk"


class ShellFormatter(ABC):
    """Base formatter for shell output.

    Subclasses implement ``display()`` to produce the plain text
    representation.  ``__str__`` wraps it with ANSI color codes when
    a *color* escape sequence is provided.

    The *lang* parameter controls locale-aware formatting (labels,
    phone number grouping, etc.).
    """

    def __init__(self, *, color: str = "", lang: Lang = Lang.EN) -> None:
        self._color = color
        self._lang = lang

    @abstractmethod
    def display(self) -> str:
        """Return the plain text representation."""

    def __str__(self) -> str:
        text = self.display()
        if self._color:
            return f"{self._color}{text}{RESET}"
        return text
