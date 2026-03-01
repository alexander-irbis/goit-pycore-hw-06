from abc import ABC, abstractmethod

RESET = "\033[0m"


class ShellFormatter(ABC):
    """Base formatter for shell output.

    Subclasses implement ``display()`` to produce the plain text
    representation.  ``__str__`` wraps it with ANSI color codes when
    a *color* escape sequence is provided.
    """

    def __init__(self, *, color: str = "") -> None:
        self._color = color

    @abstractmethod
    def display(self) -> str:
        """Return the plain text representation."""

    def __str__(self) -> str:
        text = self.display()
        if self._color:
            return f"{self._color}{text}{RESET}"
        return text
