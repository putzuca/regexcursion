from regexcursion.dfa import build_dfa, DFA
from regexcursion.parser import ALPHABET, parse
from regexcursion.nfa import build_nfa, NFA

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


def test_build_ab_or_c_star_states() -> None:
    dfa = build_dfa(build_nfa(parse("ab|c*")))
    assert len(dfa.transitions) == 5


def test_build_ab_or_c_star_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("ab|c*")))
    assert len(dfa.accepting) == 3


def test_build_ab_or_c_star_start_is_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("ab|c*")))
    assert dfa.start in dfa.accepting


def test_build_ab_or_c_star_128_moves() -> None:
    dfa = build_dfa(build_nfa(parse("ab|c*")))
    for i in dfa.transitions:
        assert len(dfa.transitions[i]) == 128


def test_build_a_states() -> None:
    dfa = build_dfa(build_nfa(parse("a")))
    assert len(dfa.transitions) == 3


def test_build_a_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("a")))
    assert len(dfa.accepting) == 1


def test_build_a_start_is_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("a")))
    assert dfa.start not in dfa.accepting


def test_build_a_128_moves() -> None:
    dfa = build_dfa(build_nfa(parse("a")))
    for i in dfa.transitions:
        assert len(dfa.transitions[i]) == 128


def test_build_empty_states() -> None:
    dfa = build_dfa(build_nfa(parse("")))
    assert len(dfa.transitions) == 2


def test_build_empty_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("")))
    assert len(dfa.accepting) == 1


def test_build_empty_start_is_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("")))
    assert dfa.start in dfa.accepting


def test_build_empty_128_moves() -> None:
    dfa = build_dfa(build_nfa(parse("")))
    for i in dfa.transitions:
        assert len(dfa.transitions[i]) == 128


def test_build_a_star_states() -> None:
    dfa = build_dfa(build_nfa(parse("a*")))
    assert len(dfa.transitions) == 3


def test_build_a_star_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("a*")))
    assert len(dfa.accepting) == 2


def test_build_a_star_start_is_accepting() -> None:
    dfa = build_dfa(build_nfa(parse("a*")))
    assert dfa.start in dfa.accepting


def test_build_a_star_128_moves() -> None:
    dfa = build_dfa(build_nfa(parse("a*")))
    for i in dfa.transitions:
        assert len(dfa.transitions[i]) == 128
