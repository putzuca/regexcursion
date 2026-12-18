from dataclasses import dataclass

SPECIAL_CHARS = [
    "|",
    "*",
    "+",
    "?",
    "(",
    ")",
    ".",
    "\\",
    "[",
    "{",
    "^",
    "$",
]


class RegexNode:
    """Parent class for all the nodes."""


@dataclass(frozen=True)
class Chars(RegexNode):
    """A character taken within a valid set."""

    chars: frozenset[str]


@dataclass(frozen=True)
class Concat(RegexNode):
    """The concatenation of two nodes."""

    left: RegexNode
    right: RegexNode


@dataclass(frozen=True)
class Union(RegexNode):
    """The choice between two nodes."""

    left: RegexNode
    right: RegexNode


@dataclass(frozen=True)
class Star(RegexNode):
    """Zero or more repetitions of a node."""

    node: RegexNode


@dataclass(frozen=True)
class Empty(RegexNode):
    """The empty string."""


class RegexSyntaxError(ValueError):
    """Error raised if the regex uses a non appropriate syntax."""


@dataclass
class _Parser:
    """Parser that goes through the pattern from left to right."""

    pattern: str
    cursor: int = 0

    def peek(self) -> str | None:
        """Look at the next character without moving the cursor.

        Return None at the end of the pattern."""
        if self.cursor < len(self.pattern):
            return self.pattern[self.cursor]
        else:
            return None

    def advance(self) -> str:
        """Read the next character and move the cursor."""
        c = self.cursor
        self.cursor += 1
        return self.pattern[c]

    def atom(self) -> Chars:
        """Read the next character and return the related node.

        Raise a RegexSyntaxError with special characters or if the pattern has ended"""
        if self.peek() in SPECIAL_CHARS or self.peek() is None:
            raise RegexSyntaxError
        else:
            return Chars(frozenset(self.advance()))


def parse(pattern: str) -> RegexNode:
    """Transform a pattern into its syntax tree or raise a RegexSyntaxError."""
    parser = _Parser(pattern)
    node = parser.atom()
    if parser.peek() is not None:
        raise RegexSyntaxError
    else:
        return node
