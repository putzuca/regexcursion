from dataclasses import dataclass


@dataclass
class NFA:
    """A Nondeterministic Finite Automaton"""
    start: int
    accept: int
    transitions: dict[int, list[tuple[frozenset[str] | None, int]]]