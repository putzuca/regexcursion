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

DOT_CHARS = [chr(i) for i in range(128) if i != 10]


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

    def atom(self) -> RegexNode:
        """Read the next character and return the related node.
        If the next character is "(" call
        alternation and return the related node.
        If the next character is "\\" and the next character is a special one, return it in its normal form.
        If the next character is ".", return all the ASCII characters except '\\n'.

        Raise a RegexSyntaxError with special characters,
        unless a "(" is opening an alternation, if the pattern
        has ended or was empty, if after a '\\' there is a letter,
        a digit or nothing."""
        if self.peek() == "(":
            self.advance()
            node = self.alternation()
            if self.peek() != ")":
                raise RegexSyntaxError
            self.advance()
            return node
        elif self.peek() == "\\":
            self.advance()
            match self.peek():
                case None:
                    raise RegexSyntaxError
                case n if n.isalnum():
                    raise RegexSyntaxError
                case _:
                    return Chars(frozenset(self.advance()))
        elif self.peek() == ".":
            self.advance()
            return Chars(frozenset(DOT_CHARS))
        elif self.peek() in SPECIAL_CHARS or self.peek() is None:
            raise RegexSyntaxError
        else:
            return Chars(frozenset(self.advance()))

    def repetition(self) -> RegexNode:
        """Read an atom and then look at the next character:
        - if '*' is found, return a Star of the atom
        - if '+' is found, return the tree related to 'aa*'
        - if '?' is found, return the tree related to 'a|'
        - if any other character is found, return the atom as it is."""
        node = self.atom()
        match self.peek():
            case "*":
                self.advance()
                return Star(node)
            case "+":
                self.advance()
                return Concat(node, Star(node))
            case "?":
                self.advance()
                return Union(node, Empty())
            case _:
                return node

    def sequence(self) -> RegexNode:
        """Read zero or more characters.

        Stop if the next character is '|' or ')' or the end of the pattern.

        Return an Empty, the single piece read or a Concat."""
        if self.peek() in [None, "|", ")"]:
            return Empty()
        left = self.repetition()
        while self.peek() not in [None, "|", ")"]:
            right = self.repetition()
            left = Concat(left, right)
        return left

    def alternation(self) -> RegexNode:
        """Read one or more sequences separated by '|'.

        Return the node of the only sequence read or a Union."""
        left = self.sequence()
        while self.peek() == "|":
            self.advance()
            right = self.sequence()
            left = Union(left, right)
        return left


def parse(pattern: str) -> RegexNode:
    """Transform a pattern into its syntax tree or raise a RegexSyntaxError."""
    parser = _Parser(pattern)
    node = parser.alternation()
    if parser.peek() is not None:
        raise RegexSyntaxError
    else:
        return node
