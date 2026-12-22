from dataclasses import dataclass


@dataclass
class DFA:
    """A Deterministic Finite Automaton"""

    start: int
    accepting: frozenset[int]
    transitions: dict[int, dict[str, int]]
