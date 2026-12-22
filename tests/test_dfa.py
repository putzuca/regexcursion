from regexcursion.dfa import DFA
from regexcursion.parser import ALPHABET

ab_or_c_star = DFA(
    start=0,
    accepting=frozenset({0, 2, 3}),
    transitions={i: {char: 4 for char in ALPHABET} for i in range(5)},
)
ab_or_c_star.transitions[0]["a"] = 1
ab_or_c_star.transitions[0]["c"] = 3
ab_or_c_star.transitions[1]["b"] = 2
ab_or_c_star.transitions[3]["c"] = 3


def test_five_states() -> None:
    assert len(ab_or_c_star.transitions) == 5


def test_128_moves() -> None:
    for i in ab_or_c_star.transitions:
        assert len(ab_or_c_star.transitions[i]) == 128


def test_moves_all_valid() -> None:
    for i in ab_or_c_star.transitions:
        for char in ALPHABET:
            assert ab_or_c_star.transitions[i][char] in ab_or_c_star.transitions
