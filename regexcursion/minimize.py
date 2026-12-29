from regexcursion.dfa import DFA
from regexcursion.parser import ALPHABET


def initial_groups(dfa: DFA) -> dict[int, int]:
    """Accept a DFA and return the initial groups associated with the states of the DFA"""
    groups = {}
    for state in dfa.transitions:
        if state in dfa.accepting:
            groups[state] = 1
        else:
            groups[state] = 0
    return groups


def refine(dfa: DFA, groups: dict[int, int]) -> dict[int, int]:
    """Accept a DFA and the current groups associated with each state and return the new groups associated with each state"""
    keys: dict[tuple[int, tuple[int, ...]], int] = {}
    new_groups: dict[int, int] = {}
    for state in dfa.transitions:
        row: tuple[int, ...] = ()
        for char in ALPHABET:
            row += (groups[dfa.transitions[state][char]],)
        key: tuple[int, tuple[int, ...]] = (groups[state], row)
        if key not in keys:
            keys[key] = len(keys)
        new_groups[state] = keys[key]
    return new_groups
