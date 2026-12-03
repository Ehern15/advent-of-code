# Advent of Code

Python 3.14 solutions, one folder per day: `<year>/dayNN/solution.py`.

## Setup

```sh
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Daily workflow

```sh
python new_day.py 2026 3        # scaffold 2026/day03/solution.py (+ input.txt if AOC_SESSION is set)
pytest 2026/day03               # run the example tests inside solution.py
python 2026/day03/solution.py   # run against your real input
```

Optional auto-download: set your adventofcode.com `session` cookie privately (not inline):

```sh
read -s AOC_SESSION && export AOC_SESSION
```

Puzzle inputs are gitignored. The AoC author asks that they not be published.
