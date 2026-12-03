"""Scaffold a day folder: python new_day.py 2026 3

Creates <year>/dayNN/solution.py from the template. If AOC_SESSION is set,
also downloads your puzzle input to input.txt (gitignored).
"""
import os
import sys
import urllib.request
from pathlib import Path

TEMPLATE = '''from pathlib import Path

EXAMPLE = """\\
"""


def parse(text: str):
    return text.strip().splitlines()


def part1(data) -> int:
    return 0


def part2(data) -> int:
    return 0


def test_part1():
    assert part1(parse(EXAMPLE)) == 0


def test_part2():
    assert part2(parse(EXAMPLE)) == 0


if __name__ == "__main__":
    data = parse((Path(__file__).parent / "input.txt").read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
'''


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("usage: python new_day.py <year> <day>")
    year, day = int(sys.argv[1]), int(sys.argv[2])
    folder = Path(__file__).parent / str(year) / f"day{day:02d}"
    folder.mkdir(parents=True, exist_ok=True)

    solution = folder / "solution.py"
    if solution.exists():
        print(f"{solution} already exists, leaving it alone")
    else:
        solution.write_text(TEMPLATE)
        print(f"created {solution}")

    input_file = folder / "input.txt"
    session = os.environ.get("AOC_SESSION")
    if input_file.exists():
        print(f"{input_file} already exists")
    elif not session:
        print(f"AOC_SESSION not set; paste your input into {input_file}")
    else:
        req = urllib.request.Request(
            f"https://adventofcode.com/{year}/day/{day}/input",
            headers={
                "Cookie": f"session={session}",
                "User-Agent": "github.com/Ehern15/advent-of-code new_day.py",
            },
        )
        with urllib.request.urlopen(req) as resp:
            input_file.write_bytes(resp.read())
        print(f"downloaded {input_file}")


if __name__ == "__main__":
    main()
