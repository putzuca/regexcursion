import pytest

from project import Step, compile_regex, format_trace, trace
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


def test_format_trace() -> None:
    steps = [Step(0, "a", 1), Step(1, "d", 2)]
    assert format_trace(True, steps) == "  0 --'a'--> 1\n  1 --'d'--> 2\nACCEPTED"


def test_format_trace_non_accepting() -> None:
    steps = [Step(0, "a", 1), Step(1, "d", 2)]
    assert (
        format_trace(False, steps)
        == "  0 --'a'--> 1\n  1 --'d'--> 2\nREJECTED: the text ended in a non-accepting state"
    )


def test_format_trace_stuck() -> None:
    steps = [Step(0, "a", 1), Step(1, "d", None)]
    assert (
        format_trace(False, steps)
        == "  0 --'a'--> 1\n  1 --'d'--> stuck\nREJECTED: stuck at 'd', position 1"
    )


def test_format_trace_no_steps() -> None:
    steps: list[Step] = []
    assert format_trace(True, steps) == "ACCEPTED"


def test_format_trace_no_steps_false() -> None:
    steps: list[Step] = []
    assert (
        format_trace(False, steps)
        == "REJECTED: the text ended in a non-accepting state"
    )


def test_format_trace_state_zero() -> None:
    steps = [Step(1, "d", 0)]
    assert format_trace(True, steps) == "  1 --'d'--> 0\nACCEPTED"


def test_format_trace_escape_n() -> None:
    steps = [Step(1, "\n", None)]
    assert (
        format_trace(False, steps)
        == "  1 --'\\n'--> stuck\nREJECTED: stuck at '\\n', position 0"
    )
