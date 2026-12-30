from regexcursion.dfa import build_dfa
from regexcursion.minimize import initial_groups, minimize, refine
from regexcursion.nfa import build_nfa
from regexcursion.parser import parse

dfa = build_dfa(build_nfa(parse("a(b|c)*d")))
A = dfa.start
B = dfa.transitions[A]["a"]
C = dfa.transitions[B]["b"]
D = dfa.transitions[B]["c"]
E = dfa.transitions[B]["d"]
F = dfa.transitions[A]["z"]
first_groups = initial_groups(dfa)
second_groups = refine(dfa, first_groups)
third_groups = refine(dfa, second_groups)
fourth_groups = refine(dfa, third_groups)


def test_initial_groups_accepting() -> None:
    assert first_groups[E] == 1


def test_initial_groups_non_accepting() -> None:
    assert first_groups[B] == 0


def test_first_refine_A_with_F() -> None:
    assert second_groups[A] == second_groups[F]


def test_first_refine_B_with_C() -> None:
    assert second_groups[B] == second_groups[C]


def test_first_refine_C_with_D() -> None:
    assert second_groups[C] == second_groups[D]


def test_first_refine_num_groups() -> None:
    assert len(set(second_groups.values())) == 3


def test_second_refine_A_without_F() -> None:
    assert third_groups[A] != third_groups[F]


def test_second_refine_num_groups() -> None:
    assert len(set(third_groups.values())) == 4


def test_third_refine_A_without_F() -> None:
    assert fourth_groups[A] != fourth_groups[F]


def test_third_refine_num_groups() -> None:
    assert len(set(fourth_groups.values())) == 4


def test_minimize_first_dfa() -> None:
    assert len(dfa.transitions) == 6
    assert len(minimize(dfa).transitions) == 4
    assert len(minimize(minimize(dfa)).transitions) == 4


def test_minimize_second_dfa() -> None:
    dfa = build_dfa(build_nfa(parse("(a|b)*c")))
    assert len(dfa.transitions) == 5
    assert len(minimize(dfa).transitions) == 3


def test_minimize_third_dfa() -> None:
    dfa = build_dfa(build_nfa(parse("a*")))
    assert len(dfa.transitions) == 3
    assert len(minimize(dfa).transitions) == 2


def test_minimize_fourth_dfa() -> None:
    dfa = build_dfa(build_nfa(parse("ab|c*")))
    assert len(dfa.transitions) == 5
    assert len(minimize(dfa).transitions) == 5
