import re

from regexcursion.dfa import build_dfa
from regexcursion.minimize import minimize
from regexcursion.nfa import build_nfa
from regexcursion.parser import parse

CHARS_AND_SEQUENCES = ["", "a", "ab", "abc"]
ALTERNATIONS = ["a|b", "ab|c", "a|b|c"]
QUANTIFIERS = ["a*", "a+", "a?", "ab*", "ab|c*"]
GROUPS = ["(a|b)*c", "a(b|c)*d", "((a))", "a(bc)", "()"]
EMPTY_BRANCHES = ["a|", "|a", "(a|)*b"]
EPSILON_CYCLES = ["(a*)*"]
DOTS_AND_ESCAPES = [".", ".*", "a.b", r"\.", r"\*", r"a\.b", r"\\"]
PATTERNS = (
    CHARS_AND_SEQUENCES
    + ALTERNATIONS
    + QUANTIFIERS
    + GROUPS
    + EMPTY_BRANCHES
    + EPSILON_CYCLES
    + DOTS_AND_ESCAPES
)
TEST_CHARS = ["a", "b", "c", "d", ".", "*", "\n", "\\"]
STRINGS_0 = [""]
STRINGS_1 = [string + char for string in STRINGS_0 for char in TEST_CHARS]
STRINGS_2 = [string + char for string in STRINGS_1 for char in TEST_CHARS]
STRINGS_3 = [string + char for string in STRINGS_2 for char in TEST_CHARS]
STRINGS = STRINGS_0 + STRINGS_1 + STRINGS_2 + STRINGS_3


def test_nfa_matches_re() -> None:
    diff = []
    for pattern in PATTERNS:
        nfa = build_nfa(parse(pattern))
        for string in STRINGS:
            if nfa.accepts(string) != bool(re.fullmatch(pattern, string, re.ASCII)):
                diff.append((pattern, string))
    assert diff == []


def test_dfa_matches_re() -> None:
    diff = []
    for pattern in PATTERNS:
        dfa = build_dfa(build_nfa(parse(pattern)))
        for string in STRINGS:
            if dfa.accepts(string) != bool(re.fullmatch(pattern, string, re.ASCII)):
                diff.append((pattern, string))
    assert diff == []


def test_min_dfa_matches_re() -> None:
    diff = []
    for pattern in PATTERNS:
        dfa = build_dfa(build_nfa(parse(pattern)))
        min_dfa = minimize(dfa)
        for string in STRINGS:
            if min_dfa.accepts(string) != bool(re.fullmatch(pattern, string, re.ASCII)):
                diff.append((pattern, string))
    assert diff == []


def test_len_strings() -> None:
    assert len(STRINGS) == 585
