import pytest

from project import compile_regex, trace
from regexcursion.parser import RegexSyntaxError


def test_compile_regex() -> None:
    assert compile_regex("a(b|c)*d").accepts("ad")
    assert compile_regex("a(b|c)*d").accepts("abcd")


def test_compile_regex_not_accepted() -> None:
    assert not compile_regex("a(b|c)*d").accepts("ab")
    assert not compile_regex("a(b|c)*d").accepts("axb")


def test_compile_regex_number_of_states() -> None:
    assert len(compile_regex("a(b|c)*d").transitions) == 4


def test_compile_regex_error() -> None:
    with pytest.raises(RegexSyntaxError):
        compile_regex("a(")


def test_trace() -> None:
    dfa = compile_regex("a(b|c)*d")
    accept, steps = trace(dfa, "abd")
    assert accept
    assert len(steps) == 3
    assert steps[-1].next_state is not None


def test_trace_false_ab() -> None:
    dfa = compile_regex("a(b|c)*d")
    accept, steps = trace(dfa, "ab")
    assert not accept
    assert len(steps) == 2
    assert steps[-1].next_state is not None


def test_trace_false_axb() -> None:
    dfa = compile_regex("a(b|c)*d")
    accept, steps = trace(dfa, "axb")
    assert not accept
    assert len(steps) == 2
    assert steps[-1].next_state is None


def test_trace_false_non_ascii() -> None:
    dfa = compile_regex("a(b|c)*d")
    accept, steps = trace(dfa, "aé")
    assert not accept
    assert len(steps) == 2
    assert steps[-1].next_state is None


def test_trace_false_empty_string() -> None:
    dfa = compile_regex("a(b|c)*d")
    accept, steps = trace(dfa, "")
    assert not accept
    assert len(steps) == 0


def test_trace_true_ab() -> None:
    dfa = compile_regex("(.|\n)*")
    accept, steps = trace(dfa, "ab")
    assert accept
    assert len(steps) == 2
    assert steps[-1].next_state is not None
