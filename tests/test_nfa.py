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
