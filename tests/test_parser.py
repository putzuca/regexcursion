from regexcursion.parser import Chars, Concat, Star, Union


def test_equal_trees() -> None:
    a1 = Chars(frozenset("a"))
    b1 = Chars(frozenset("b"))
    c1 = Chars(frozenset("c"))
    star1 = Star(c1)
    concat1 = Concat(a1, b1)
    tree1 = Union(concat1, star1)
    a2 = Chars(frozenset("a"))
    b2 = Chars(frozenset("b"))
    c2 = Chars(frozenset("c"))
    star2 = Star(c2)
    concat2 = Concat(a2, b2)
    tree2 = Union(concat2, star2)
    assert tree1 == tree2


def test_different_groups() -> None:
    a = Chars(frozenset("a"))
    b = Chars(frozenset("b"))
    c = Chars(frozenset("c"))
    concatab = Concat(a, b)
    concat1 = Concat(concatab, c)
    concatbc = Concat(b, c)
    concat2 = Concat(a, concatbc)
    assert concat1 != concat2
