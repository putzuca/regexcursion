from dataclasses import dataclass, field

from regexcursion.parser import (
    Chars,
    Concat,
    Empty,
    RegexNode,
    Star,
    Union,
)


@dataclass
class NFA:
    """A Nondeterministic Finite Automaton"""

    start: int
    accept: int
    transitions: dict[int, list[tuple[frozenset[str] | None, int]]]

    def move(self, states: frozenset[int], char: str) -> frozenset[int]:
        """Return the states reached from the starting states through normal transitions."""
        arrivals = set()
        for state in states:
            rows = self.transitions.get(state, [])
            for label, arrival in rows:
                if label is not None and char in label:
                    arrivals.add(arrival)
        return frozenset(arrivals)

    def epsilon_closure(self, states: frozenset[int]) -> frozenset[int]:
        """Return the given states plus the states reachable through epsilon transitions."""
        found = set(states)
        to_visit = list(states)
        while len(to_visit) > 0:
            state = to_visit.pop()
            rows = self.transitions.get(state, [])
            for label, arrival in rows:
                if label is None and arrival not in found:
                    found.add(arrival)
                    to_visit.append(arrival)
        return frozenset(found)

    def accepts(self, text: str) -> bool:
        """Return True if the whole text leads to the accept state."""
        states = self.epsilon_closure(frozenset({self.start}))
        for char in text:
            states = self.move(states, char)
            states = self.epsilon_closure(states)
        return self.accept in states


@dataclass
class _Builder:
    """Build an NFA one piece at a time and collect the transitions of all the pieces into a single dictionary."""

    transitions: dict[int, list[tuple[frozenset[str] | None, int]]] = field(
        default_factory=dict
    )

    def new_state(self) -> int:
        """Create a state with no transitions and return its number, always different from the previous ones."""
        length = len(self.transitions)
        self.transitions[length] = []
        return length

    def build(self, node: RegexNode) -> tuple[int, int]:
        """Add the states and transitions of the node's piece and return its start and accept states.

        Raise TypeError if the node is not one of the five types."""
        match node:
            case Chars(chars):
                s = self.new_state()
                f = self.new_state()
                self.transitions[s].append((chars, f))
                return (s, f)
            case Empty():
                s = self.new_state()
                f = self.new_state()
                self.transitions[s].append((None, f))
                return (s, f)
            case Concat(left, right):
                s1, f1 = self.build(left)
                s2, f2 = self.build(right)
                self.transitions[f1].append((None, s2))
                return (s1, f2)
            case Union(left, right):
                s = self.new_state()
                s1, f1 = self.build(left)
                s2, f2 = self.build(right)
                f = self.new_state()
                self.transitions[s].append((None, s1))
                self.transitions[s].append((None, s2))
                self.transitions[f1].append((None, f))
                self.transitions[f2].append((None, f))
                return (s, f)
            case Star(child):
                s = self.new_state()
                s1, f1 = self.build(child)
                f = self.new_state()
                self.transitions[s].append((None, s1))
                self.transitions[s].append((None, f))
                self.transitions[f1].append((None, s1))
                self.transitions[f1].append((None, f))
                return (s, f)
            case _:
                raise TypeError()


def build_nfa(tree: RegexNode) -> NFA:
    """Return the NFA that accepts the same strings as the tree."""
    builder = _Builder()
    s, f = builder.build(tree)
    return NFA(s, f, builder.transitions)
