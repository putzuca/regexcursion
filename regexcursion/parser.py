from dataclasses import dataclass


class RegexNode:
    """Parent class for all the nodes"""


@dataclass(frozen=True)
class Chars(RegexNode):
    """A character taken within a valid set"""

    chars: frozenset[str]


@dataclass(frozen=True)
class Concat(RegexNode):
    """The concatenation of two nodes"""

    left: RegexNode
    right: RegexNode


@dataclass(frozen=True)
class Union(RegexNode):
    """The choice between two nodes"""

    left: RegexNode
    right: RegexNode


@dataclass(frozen=True)
class Star(RegexNode):
    """Zero or more repetitions of a node"""

    node: RegexNode


@dataclass(frozen=True)
class Empty(RegexNode):
    """The empty string"""


class RegexSyntaxError(ValueError):
    """Error raised if the regex uses a non appropriate syntax"""
