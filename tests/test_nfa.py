from regexcursion.nfa import (
    NFA,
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
