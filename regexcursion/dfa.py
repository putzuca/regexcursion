from dataclasses import dataclass

from regexcursion.nfa import NFA
from regexcursion.parser import ALPHABET


@dataclass
class DFA:
    """A Deterministic Finite Automaton"""

    start: int
    accepting: frozenset[int]
    transitions: dict[int, dict[str, int]]

    def accepts(self, text: str) -> bool:
        """Return True if the whole text leads to an accepting state."""
        state = self.start
        for char in text:
            if char not in self.transitions[state]:
                return False
            state = self.transitions[state][char]
        return state in self.accepting

    def is_sink(self, state: int) -> bool:
        """Check if the state received is a sink"""
        if state in self.accepting:
            return False
        else:
            for char in ALPHABET:
                if self.transitions[state][char] != state:
                    return False
            return True


def build_dfa(nfa: NFA) -> DFA:
    """Receive a NFA and return its DFA"""
    first_set = nfa.epsilon_closure(frozenset({nfa.start}))
    numbers: dict[frozenset[int], int] = {first_set: 0}
    to_visit: list[frozenset[int]] = [first_set]
    transitions: dict[int, dict[str, int]] = {}
    while len(to_visit) > 0:
        a_set = to_visit.pop()
        num = numbers[a_set]
        transitions[num] = {}
        for char in ALPHABET:
            expanded = nfa.epsilon_closure(nfa.move(a_set, char))
            if expanded not in numbers:
                numbers[expanded] = len(numbers)
                to_visit.append(expanded)
            transitions[num][char] = numbers[expanded]
    accepting = set()
    for nfa_states, num in numbers.items():
        if nfa.accept in nfa_states:
            accepting.add(num)
    return DFA(0, frozenset(accepting), transitions)
