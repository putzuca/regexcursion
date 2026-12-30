from dataclasses import dataclass

from regexcursion.dfa import DFA, build_dfa
from regexcursion.minimize import minimize
from regexcursion.nfa import build_nfa
from regexcursion.parser import parse


@dataclass(frozen=True)
class Step:
    state: int
    char: str
    next_state: int | None


def main() -> None: ...


def trace(dfa: DFA, text: str) -> tuple[bool, list[Step]]:
    """Scan a DFA and stop when a step leads to the sink. Return: True, if the scan was complete; the list of steps"""
    steps: list[Step] = []
    state = dfa.start
    for char in text:
        if char not in dfa.transitions[state] or dfa.is_sink(
            dfa.transitions[state][char]
        ):
            steps.append(Step(state, char, None))
            return (False, steps)
        else:
            steps.append(Step(state, char, dfa.transitions[state][char]))
            state = dfa.transitions[state][char]
    return (state in dfa.accepting, steps)


def compile_regex(pattern: str) -> DFA:
    """Receive a pattern and return a minimized DFA"""
    tree = parse(pattern)
    nfa = build_nfa(tree)
    dfa = build_dfa(nfa)
    min_dfa = minimize(dfa)
    return min_dfa


if __name__ == "__main__":
    main()
