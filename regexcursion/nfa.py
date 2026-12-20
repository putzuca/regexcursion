from dataclasses import dataclass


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
