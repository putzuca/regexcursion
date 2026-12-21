from regexcursion.nfa import (
    NFA,
    build_nfa,
)
from regexcursion.parser import (
    parse,
)

a = frozenset("a")
b = frozenset("b")
c = frozenset("c")

ab_or_c_star = NFA(
    start=0,
    accept=5,
    transitions={
        0: [(None, 1), (None, 6)],
        1: [(a, 2)],
        2: [(None, 3)],
        3: [(b, 4)],
        4: [(None, 5)],
        5: [],
        6: [(None, 7), (None, 9)],
        7: [(c, 8)],
        8: [(None, 7), (None, 9)],
        9: [(None, 5)],
    },
)

epsilon_cycle = NFA(start=0, accept=1, transitions={0: [(None, 1)], 1: [(None, 0)]})


def test_epsilon_closure_circle() -> None:
    assert epsilon_cycle.epsilon_closure(frozenset({0})) == {0, 1}


def test_move_b() -> None:
    assert ab_or_c_star.move(frozenset({2, 3}), "b") == {4}


def test_move_c() -> None:
    assert ab_or_c_star.move(frozenset({2, 3}), "c") == set()


def test_epsilon_closure_zero() -> None:
    assert ab_or_c_star.epsilon_closure(frozenset({0})) == {0, 1, 5, 6, 7, 9}


def test_epsilon_closure_eight() -> None:
    assert ab_or_c_star.epsilon_closure(frozenset({8})) == {5, 7, 8, 9}


def test_accepts_empty_string() -> None:
    assert ab_or_c_star.accepts("") is True


def test_accepts_ab() -> None:
    assert ab_or_c_star.accepts("ab") is True


def test_accepts_cc() -> None:
    assert ab_or_c_star.accepts("cc") is True


def test_accepts_a() -> None:
    assert ab_or_c_star.accepts("a") is False


def test_accepts_ac() -> None:
    assert ab_or_c_star.accepts("ac") is False


def test_accepts_aab() -> None:
    assert ab_or_c_star.accepts("aab") is False


def test_a() -> None:
    assert build_nfa(parse("a")).accepts("a") is True


def test_empty() -> None:
    assert build_nfa(parse("")).accepts("") is True


def test_a_empty_error() -> None:
    assert build_nfa(parse("a")).accepts("") is False


def test_a_aa_error() -> None:
    assert build_nfa(parse("a")).accepts("aa") is False


def test_empty_a_error() -> None:
    assert build_nfa(parse("")).accepts("a") is False


def test_concat() -> None:
    assert build_nfa(parse("ab")).accepts("ab") is True


def test_concat_a_error() -> None:
    assert build_nfa(parse("ab")).accepts("a") is False


def test_concat_ba_error() -> None:
    assert build_nfa(parse("ab")).accepts("ba") is False


def test_union_a() -> None:
    assert build_nfa(parse("a|b")).accepts("a") is True


def test_union_b() -> None:
    assert build_nfa(parse("a|b")).accepts("b") is True


def test_union_ab_error() -> None:
    assert build_nfa(parse("a|b")).accepts("ba") is False


def test_star_a_empty() -> None:
    assert build_nfa(parse("a*")).accepts("") is True


def test_star_a_a() -> None:
    assert build_nfa(parse("a*")).accepts("a") is True


def test_star_a_aaa() -> None:
    assert build_nfa(parse("a*")).accepts("aaa") is True


def test_star_a_b_error() -> None:
    assert build_nfa(parse("a*")).accepts("b") is False


def test_ab_or_c_star_ab() -> None:
    assert build_nfa(parse("ab|c*")).accepts("ab") is True


def test_ab_or_c_star_cc() -> None:
    assert build_nfa(parse("ab|c*")).accepts("cc") is True


def test_ab_or_c_star_ac_error() -> None:
    assert build_nfa(parse("ab|c*")).accepts("ac") is False


def test_epsilon_cycle_empty() -> None:
    assert build_nfa(parse("(a*)*")).accepts("") is True


def test_epsilon_cycle_aa() -> None:
    assert build_nfa(parse("(a*)*")).accepts("aa") is True


def test_epsilon_cycle_b_error() -> None:
    assert build_nfa(parse("(a*)*")).accepts("b") is False


def test_ab_or_c_star_states() -> None:
    assert len(build_nfa(parse("ab|c*")).transitions) == 10


def test_ab_or_c_star_arrows() -> None:
    nfa = build_nfa(parse("ab|c*"))
    total = 0
    for value in nfa.transitions.values():
        total += len(value)
    assert total == 12
