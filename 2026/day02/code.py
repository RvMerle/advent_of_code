from pathlib import Path


def part1(line: str) -> int:
    positions = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    cur = "r"
    res = 0
    for move in line:
        if move == cur:
            res += 6
        else:
            res += (positions[move] - positions[cur]) % 6
        cur = move
    return res


def part2(line: str) -> int:
    ordered = "".join(c * line.count(c) for c in "rvbgyo")
    return part1(ordered)


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        line = f.readline()

    print("Part 1:", part1(line))
    print("Part 2:", part2(line))
