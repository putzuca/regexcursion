import re

import pytest

from regexcursion.parser import (
    DOT_CHARS,
    Chars,
    Concat,
    Empty,
    RegexSyntaxError,
    Star,
    Union,
    parse,
)

a = Chars(frozenset("a"))
b = Chars(frozenset("b"))
c = Chars(frozenset("c"))


def test_equal_trees() -> None:
    a1 = Chars(frozenset("a"))
    b1 = Chars(frozenset("b"))
    c1 = Chars(frozenset("c"))
    assert Union(Concat(a, b), Star(c)) == Union(Concat(a1, b1), Star(c1))


def test_different_groups() -> None:
    assert Concat(Concat(a, b), c) != Concat(a, Concat(b, c))


def test_single_character() -> None:
    assert parse("a") == a


def test_special_character_error() -> None:
    with pytest.raises(RegexSyntaxError):
        parse("*")


def test_concat_two_characters() -> None:
    assert parse("ab") == Concat(a, b)


def test_concat_three_characters() -> None:
    assert parse("abc") == Concat(Concat(a, b), c)


def test_empty() -> None:
    assert parse("") == Empty()


def test_union_of_concat_and_char() -> None:
    assert parse("ab|c") == Union(Concat(a, b), c)


def test_union_of_three_chars() -> None:
    assert parse("a|b|c") == Union(Union(a, b), c)


def test_union_of_char_and_empty() -> None:
    assert parse("a|") == Union(a, Empty())


def test_union_of_empty_and_char() -> None:
    assert parse("|a") == Union(Empty(), a)


def test_star() -> None:
    assert parse("a*") == Star(a)


def test_plus() -> None:
    assert parse("a+") == Concat(a, Star(a))


def test_question_mark() -> None:
    assert parse("a?") == Union(a, Empty())


def test_concat_of_char_and_star() -> None:
    assert parse("ab*") == Concat(a, Star(b))


def test_union_of_concat_and_star() -> None:
    assert parse("ab|c*") == Union(Concat(a, b), Star(c))


def test_group_of_union() -> None:
    assert parse("(a|b)*c") == Concat(Star(Union(a, b)), c)


def test_group_of_one() -> None:
    assert parse("((a))") == a


def test_modify_group() -> None:
    assert parse("a(bc)") == Concat(a, Concat(b, c))


def test_empty_group() -> None:
    assert parse("()") == Empty()


def test_only_dot() -> None:
    assert parse(".") == Chars(frozenset(DOT_CHARS))


def test_star_of_dot() -> None:
    assert parse(".*") == Star(Chars(frozenset(DOT_CHARS)))


def test_escape_star() -> None:
    assert parse(r"\*") == Chars(frozenset("*"))


def test_escape_dot() -> None:
    assert parse(r"a\.b") == Concat(Concat(a, Chars(frozenset("."))), b)


def test_double_escape_raw() -> None:
    assert parse(r"\\") == Chars(frozenset("\\"))


def test_dotchars() -> None:
    assert len(DOT_CHARS) == 127
    assert chr(10) not in DOT_CHARS


def test_group_error() -> None:
    with pytest.raises(RegexSyntaxError, match=re.escape("Unclosed '(' at position 1")):
        parse("b(a")


def test_unread_characters_error() -> None:
    with pytest.raises(RegexSyntaxError, match="Unmatched"):
        parse("a)")


def test_trailing_backslash_error() -> None:
    with pytest.raises(RegexSyntaxError, match="Nothing after"):
        parse("a\\")


def test_escape_alphanum() -> None:
    with pytest.raises(RegexSyntaxError, match="Unsupported escape"):
        parse(r"\d")


def test_two_stars() -> None:
    with pytest.raises(
        RegexSyntaxError, match=re.escape("Unexpected quantifier '*' at position 2")
    ):
        parse("a**")


def test_syntax_not_supported() -> None:
    with pytest.raises(RegexSyntaxError, match="Unsupported syntax"):
        parse("^a")


def test_non_ascii() -> None:
    with pytest.raises(RegexSyntaxError, match="Non-ASCII"):
        parse("è")
