import argparse
import sys
from dataclasses import dataclass

from regexcursion.dfa import DFA, build_dfa
from regexcursion.minimize import minimize
from regexcursion.nfa import build_nfa
from regexcursion.parser import RegexSyntaxError, parse


@dataclass(frozen=True)
class Step:
    state: int
    char: str
    next_state: int | None


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compile a regex into a finite-state machine and trace a text through it"
    )
    parser.add_argument("pattern", help="the regular expression")
    parser.add_argument("text", help="the text to be checked")
    args = parser.parse_args()
    try:
        dfa = compile_regex(args.pattern)
    except RegexSyntaxError as error:
        sys.exit(f"Invalid regex: {error}")
    print(format_trace(*trace(dfa, args.text)))


def trace(dfa: DFA, text: str) -> tuple[bool, list[Step]]:
    """Scan a DFA and stop when a step leads to the sink. Return: True, if the scan was complete and the text is accepted; the list of steps"""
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


def format_trace(accepted: bool, steps: list[Step]) -> str:
    """Return a string with the result and the steps of trace"""
    rows: list[str] = []
    for step in steps:
        if step.next_state is None:
            rows.append(f"  {step.state} --{step.char!r}--> stuck")
        else:
            rows.append(f"  {step.state} --{step.char!r}--> {step.next_state}")
    if accepted:
        rows.append("ACCEPTED")
    elif len(steps) > 0 and steps[-1].next_state is None:
        rows.append(f"REJECTED: stuck at {steps[-1].char!r}, position {len(steps) - 1}")
    else:
        rows.append("REJECTED: the text ended in a non-accepting state")
    return "\n".join(rows)


def compile_regex(pattern: str) -> DFA:
    """Receive a pattern and return a minimized DFA"""
    tree = parse(pattern)
    nfa = build_nfa(tree)
    dfa = build_dfa(nfa)
    min_dfa = minimize(dfa)
    return min_dfa


if __name__ == "__main__":
    main()
