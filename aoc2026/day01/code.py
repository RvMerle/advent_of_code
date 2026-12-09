from collections import Counter
from pathlib import Path


def part1(lines: list[str]) -> int:
    counts: Counter[int] = Counter()

    for line in lines:
        counts[int(line)] += 1

    res = 1
    for most_common, _ in counts.most_common(3):
        res *= most_common
    return res


def part2(lines: list[str]) -> int:
    counts: Counter[int] = Counter()

    for line in lines:
        counts[int(line)] -= 1

    res = 1
    for most_common, _ in counts.most_common(3):
        res *= most_common
    return res


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
