from pathlib import Path


def cost(lines: list[str]) -> int:
    print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    res = 0
    for i, row in enumerate(lines):
        for j, char in enumerate(row):
            if char not in print_times:
                # "#", ".", or malformed input
                continue
            position_factor = 1 + i + 1000 * j
            res += print_times[char] * position_factor
    return res


def part1(lines: list[list[str]]) -> int:
    changed = True
    while changed:
        changed = False
        for i, row in enumerate(lines):
            for j, char in enumerate(row):
                if char != ".":
                    continue

                left, right, top, bottom = 0, 0, 0, 0
                if i == 0 or lines[i - 1][j] in ("#", "-", "L", "J"):
                    top = -1
                elif i != 0 and lines[i - 1][j] in ("|", "F", "7"):
                    top = 1
                if j == 0 or lines[i][j - 1] in ("#", "|", "7", "J"):
                    left = -1
                elif j != 0 and lines[i][j - 1] in ("-", "F", "L"):
                    left = 1
                if i == len(lines) - 1 or lines[i + 1][j] in ("#", "-", "F", "7"):
                    bottom = -1
                elif i < len(lines) - 1 and lines[i + 1][j] in ("|", "L", "J"):
                    bottom = 1
                if j == len(lines[0]) - 1 or lines[i][j + 1] in ("#", "|", "F", "L"):
                    right = -1
                elif j < len(lines[0]) - 1 and lines[i][j + 1] in ("-", "7", "J"):
                    right = 1

                if top == 1 and bottom == 1 or left == -1 and right == -1:
                    lines[i][j] = "|"
                    changed = True
                elif left == 1 and right == 1 or top == -1 and bottom == -1:
                    lines[i][j] = "-"
                    changed = True
                elif bottom == 1 and right == 1 or top == -1 and left == -1:
                    lines[i][j] = "F"
                    changed = True
                elif bottom == 1 and left == 1 or top == -1 and right == -1:
                    lines[i][j] = "7"
                    changed = True
                elif top == 1 and right == 1 or bottom == -1 and left == -1:
                    lines[i][j] = "L"
                    changed = True
                elif top == 1 and left == 1 or bottom == -1 and right == -1:
                    lines[i][j] = "J"
                    changed = True
    return cost(["".join(line) for line in lines])


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1([list(line) for line in lines]))
