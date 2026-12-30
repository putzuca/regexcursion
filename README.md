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