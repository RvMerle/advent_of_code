from pathlib import Path


def part1(lines: list[str]) -> int:
    res = 0
    for i in range(len(lines)):
        for j in range(len(lines[0])):
            if lines[i][j] != "#":
                continue
            for k in range(1, min(len(lines) - i, len(lines[0]) - j)):
                if (
                    lines[i + k][j] == "#"
                    and lines[i][j + k] == "#"
                    and lines[i + k][j + k] == "#"
                ):
                    res += 1
    return res


def part2(lines: list[str]) -> int:
    res = 0
    for i in range(len(lines)):
        for j in range(len(lines[0])):
            for k in range(1, min(len(lines) - i, len(lines[0]) - j)):
                for rotation in range(k):
                    if (
                        lines[i][j + rotation] == "#"
                        and lines[i + k - rotation][j] == "#"
                        and lines[i + rotation][j + k] == "#"
                        and lines[i + k][j + k - rotation] == "#"
                    ):
                        res += 1
    return res


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
