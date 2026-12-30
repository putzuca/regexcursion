import pytest

from project import compile_regex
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
