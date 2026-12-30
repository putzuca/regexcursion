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


def minimize(dfa: DFA) -> DFA:
    """Accept a DFA and return its minimized version"""
    groups: dict[int, int] = initial_groups(dfa)
    transitions: dict[int, dict[str, int]] = {}

    accepting = set()
    while True:
        refined_groups = refine(dfa, groups)
        if len(set(refined_groups.values())) == len(set(groups.values())):
            break
        groups = refined_groups
    start = groups[dfa.start]
    for state, group in groups.items():
        if state in dfa.accepting:
            accepting.add(group)
    for state in dfa.transitions:
        group = groups[state]
        if group not in transitions:
            transitions[group] = {}
            for char in ALPHABET:
                transitions[group][char] = groups[dfa.transitions[state][char]]
    return DFA(start, frozenset(accepting), transitions)
