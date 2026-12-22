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
ALPHABET = [chr(i) for i in range(128)]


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

    def group(self) -> RegexNode:
        """Group between parentheses and call alternation.
        Return the resultant node.

        Raise a RegexSyntaxError if the group ends without ')'"""
        pos = self.cursor
        self.advance()
        node = self.alternation()
        if self.peek() != ")":
            raise RegexSyntaxError(f"Unclosed '(' at position {pos}")
        self.advance()
        return node

    def escape(self) -> RegexNode:
        """Return the special character following an escape in its normal form.

        Raise a RegexSyntaxError if the character is alphanumeric or None"""
        pos = self.cursor
        self.advance()
        match self.peek():
            case None:
                raise RegexSyntaxError(f"Nothing after '\\' at position {pos}")
            case n if n.isalnum():
                raise RegexSyntaxError(f"Unsupported escape at position {pos}")
            case _:
                return Chars(frozenset(self.advance()))

    def atom(self) -> RegexNode:
        """Read an atom and return the related node.

        Raise a RegexSyntaxError if the next character cannot start an atom."""
        match self.peek():
            case "(":
                return self.group()
            case "\\":
                return self.escape()
            case ".":
                self.advance()
                return Chars(frozenset(DOT_CHARS))
            case special if special in SPECIAL_CHARS:
                if special in ["*", "+", "?"]:
                    raise RegexSyntaxError(
                        f"Unexpected quantifier '{special}' at position {self.cursor}"
                    )
                else:
                    raise RegexSyntaxError(
                        f"Unsupported syntax '{special}' at position {self.cursor}"
                    )
            case None:
                raise RegexSyntaxError("Unexpected end of pattern")
            case _:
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
    if not pattern.isascii():
        raise RegexSyntaxError("Non-ASCII")
    parser = _Parser(pattern)
    node = parser.alternation()
    pos = parser.cursor
    if parser.peek() is not None:
        raise RegexSyntaxError(f"Unmatched ')' at position {pos}")
    else:
        return node
