from pathlib import Path

EXAMPLE = """\
"""


def parse(text: str) -> list[int]:
    # "645\n679\n..." -> [645, 679, ...]
    return [int(line) for line in text.strip().splitlines()]


def count_ids(data: list[int]) -> dict[int, int]:
    # Count how often each id appears: {id: occurrences}
    counts = {}
    for n in data:
        counts[n] = counts.get(n, 0) + 1
    return counts


def part1(data: list[int]) -> int:
    counts = count_ids(data)

    # One pass over the counts, keeping the 3 most frequent ids (first is highest)
    first = second = third = None
    # getMax(list, N)
    for id_, count in counts.items():
        if first is None or count > counts[first]:
            first, second, third = id_, first, second
        elif second is None or count > counts[second]:
            second, third = id_, second
        elif third is None or count > counts[third]:
            third = id_
    top3 = [first, second, third]

    product = 1
    for id_ in top3:
        product *= id_
    return product


def part2(data: list[int]) -> int:
    counts = count_ids(data)

    # One pass over the counts, keeping the 3 least frequent ids (first is lowest)
    first = second = third = None
    # getMin(list, N) 
    for id_, count in counts.items():
        if first is None or count < counts[first]:
            first, second, third = id_, first, second
        elif second is None or count < counts[second]:
            second, third = id_, second
        elif third is None or count < counts[third]:
            third = id_
    bottom3 = [first, second, third]

    product = 1
    for id_ in bottom3:
        product *= id_
    return product


def test_part1():
    # Made-up case until the puzzle's example is pasted into EXAMPLE:
    # 5 appears 3x, 2 appears 2x, 9 appears 1x -> 5 * 2 * 9 = 90
    assert part1([5, 2, 5, 9, 2, 5]) == 90


def test_part2():
    # Made-up case: 5 appears 3x, 2 appears 2x, 9 and 4 appear 1x
    # -> least frequent are 9, 4, 2 -> 9 * 4 * 2 = 72
    assert part2([5, 2, 5, 9, 2, 5, 4]) == 72


if __name__ == "__main__":
    data = parse((Path(__file__).parent / "input.txt").read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
