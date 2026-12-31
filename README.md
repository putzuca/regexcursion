# regexcursion

`regexcursion` compiles a regex into a finite-state machine and shows the path a text takes through it. Unlike `re.fullmatch`, which only tells you whether the text matches, it shows why a text is rejected and, if it gets stuck, at which position.
The engine is written from scratch, in pure Python and without dependencies. It supports a subset of Python's regex syntax.

## Examples

```text
$ python3 project.py 'a(b|c)*d' 'abcd'
  0 --'a'--> 1
  1 --'b'--> 1
  1 --'c'--> 1
  1 --'d'--> 2
ACCEPTED
```

```text
$ python3 project.py 'a(b|c)*d' 'axb'
  0 --'a'--> 1
  1 --'x'--> stuck
REJECTED: stuck at 'x', position 1
```

## Installation and usage

The engine has no external dependencies, so you can run it right after cloning:

```bash
git clone https://github.com/putzuca/regexcursion.git
cd regexcursion
python3 project.py 'a(b|c)*d' 'abcd'
```

Enclose the regex in single quotes: without them, the shell interprets `*`, `|` and the parentheses.

To run the tests, create a virtual environment and install the requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

On Windows, use `python` instead of `python3` and activate the environment with `.venv\Scripts\activate`.

Tested with Python 3.14.

## How it works

```text
regex → syntax tree → NFA → DFA → minimal DFA → trace
```

1. **Syntax tree**. The parser turns the regex into a tree that shows which operators it contains and what each one applies to: in `a|bc*`, for example, `*` applies only to `c`.

2. **NFA**. Thompson's construction turns the tree into a nondeterministic finite automaton, which can be in several states at once. It accepts a text if one of them is the accepting state when the text ends.

3. **DFA**. The subset construction turns each set of states the NFA can be in at once into a single state of a deterministic finite automaton, which is therefore always in exactly one state.

4. **Minimal DFA**. Moore's algorithm finds equivalent states, those that give the same result whatever is read next, and merges them. The new DFA accepts the same texts with as few states as possible.

5. **Trace**. The text is read one character at a time and every move is recorded. The trace stops early if nothing that follows could make the text accepted; otherwise, the result depends on the state in which the text ends.

## Project structure

- `project.py`: the command-line interface and the three functions `compile_regex`, `trace`, and `format_trace`.

- `regexcursion/parser.py`: the parser, the node classes of the syntax tree, and `RegexSyntaxError`, raised for invalid patterns.

- `regexcursion/nfa.py`: the `NFA` class, its simulation, and Thompson's construction.

- `regexcursion/dfa.py`: the `DFA` class, its simulation, and the subset construction.

- `regexcursion/minimize.py`: Moore's algorithm, which minimizes the DFA.

- `test_project.py`: the tests of the `project.py` functions.

- `tests/`: the tests for each module, plus a comparison of the NFA, DFA and minimal DFA with `re.fullmatch` on 28 regexes and 585 texts.

## Design choices

- **`+` and `?` have no node class of their own.** The parser rewrites them with existing nodes: `a+` becomes `aa*`, and `a?` becomes a choice between `a` and the empty string. This keeps Thompson's construction to five cases. The price is a larger NFA, because `a+` builds `a` twice, but the minimal DFA is the same either way.

- **The trace stops as soon as the text can no longer be accepted.** The DFA has a sink, a non-accepting state it can never leave: going on would only add moves from the sink to itself. By stopping there, the program shows exactly which character caused the rejection, and at which position. The remaining characters are not read, but they couldn't change the result.

- **`re.fullmatch` is the reference for the tests.** Handwritten tests cover what it can't check: the shape of the tree, the error messages, the number of states. For matching, writing 16,380 expected results by hand would have been unmanageable, and my own misunderstandings could have ended up in both the code and the tests, so each automaton is compared with `re.fullmatch` instead. I still chose the regexes and texts myself, so some cases may be uncovered: property-based tests with Hypothesis are planned.

## Limitations

- **Supported syntax:** literal characters, `|`, `*`, `+`, `?`, `.`, parentheses, and escaped punctuation such as `\.` or `\*`.

- **Not supported:** character classes (`[a-z]`), escapes such as `\d` or `\n`, anchors (`^`, `$`), counted repetition (`{2,3}`), lazy and possessive quantifiers, special groups (`(?:...)`), and backreferences. They raise an error that shows the position.

- **Whole text only:** like `re.fullmatch`, it checks the entire text. It doesn't search inside it or capture groups.

- **ASCII only:** non-ASCII patterns raise an error, and non-ASCII characters in the text are rejected.

- **Very long patterns:** about 1,000 characters, or a couple of hundred nested parentheses, exceed Python's recursion limit.

## Acknowledgements

This is my final project for [CS50P](https://cs50.harvard.edu/python/), Harvard's Introduction to Programming with Python.

The idea builds on my Computer Architecture and Digital Systems Design course at Uninettuno University, where I studied finite-state machines and state reduction, the same problem as DFA minimization. The other techniques come from outside both courses: recursive descent parsing, Thompson's construction, the subset construction, and Moore's minimization algorithm.

I used Claude and Gemini to discuss the design, explain the theory, plan the steps, review the code and tests, and help write this README. I wrote all the code and tests myself.