from regexcursion.dfa import DFA, build_dfa
from regexcursion.minimize import minimize
from regexcursion.nfa import build_nfa
from regexcursion.parser import parse


def main() -> None: ...


def compile_regex(pattern: str) -> DFA:
    """Receive a pattern and return a minimized DFA"""
    tree = parse(pattern)
    nfa = build_nfa(tree)
    dfa = build_dfa(nfa)
    min_dfa = minimize(dfa)
    return min_dfa


if __name__ == "__main__":
    main()
