from pathlib import Path


def compute_cost(lines: list[list[str]]) -> int:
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


def has_loop(lines: list[list[str]]) -> bool:
    connections = {
        "|": [(-1, 0), (+1, 0)],
        "-": [(0, -1), (0, +1)],
        "F": [(+1, 0), (0, +1)],
        "7": [(+1, 0), (0, -1)],
        "L": [(-1, 0), (0, +1)],
        "J": [(-1, 0), (0, -1)],
    }

    def _find_loop(start_i: int, start_j: int) -> bool:
        start_connections = connections[lines[start_i][start_j]]
        lines[start_i][start_j] = "X"
        for di, dj in start_connections:
            prev_i, prev_j = start_i, start_j
            i, j = start_i + di, start_j + dj
            while (char := lines[i][j]) != ".":
                if char == "X":
                    return True

                lines[i][j] = "X"
                first, second = connections[char]
                back = (prev_i - i, prev_j - j)
                next_di, next_dj = second if first == back else first
                prev_i, prev_j = i, j
                i, j = i + next_di, j + next_dj
        return False

    is_complete = not any(char == "." for line in lines for char in line)

    for i, row in enumerate(lines):
        for j, char in enumerate(row):
            if char in ["#", ".", "X"]:
                continue
            if _find_loop(i, j):
                if is_complete:
                    return any(
                        char not in ["#", "X"] for line in lines for char in line
                    )
                return True
    return False


def solve_simple(lines: list[list[str]]) -> None:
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


def solve_advanced(lines: list[list[str]], branching_allowed: bool = True) -> bool:
    changed = True
    while changed:
        changed = False
        for i in range(len(lines)):
            for j in range(len(lines[0])):
                char = lines[i][j]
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

                options = []
                if top != -1 and bottom != -1 and left != 1 and right != 1:
                    options.append("|")
                if left != -1 and right != -1 and top != 1 and bottom != 1:
                    options.append("-")
                if bottom != -1 and right != -1 and top != 1 and left != 1:
                    options.append("F")
                if bottom != -1 and left != -1 and top != 1 and right != 1:
                    options.append("7")
                if top != -1 and right != -1 and bottom != 1 and left != 1:
                    options.append("L")
                if top != -1 and left != -1 and bottom != 1 and right != 1:
                    options.append("J")

                if len(options) == 0:
                    return False
                elif len(options) == 1:
                    lines[i][j] = options[0]
                    changed = True
                elif branching_allowed:
                    valid_options = []
                    for option in options:
                        new_lines = [line.copy() for line in lines]
                        new_lines[i][j] = option
                        is_valid = solve_advanced(new_lines, branching_allowed=False)
                        if is_valid and not has_loop(new_lines):
                            valid_options.append(option)

                    if len(valid_options) == 0:
                        raise RuntimeError
                    elif len(valid_options) == 1:
                        lines[i][j] = valid_options[0]
                        solve_advanced(lines, branching_allowed=False)
                        changed = True
    return True


def part1(lines: list[list[str]]) -> int:
    solve_simple(lines)
    return compute_cost(lines)


def part2(lines: list[list[str]]) -> int:
    solve_advanced(lines)
    return compute_cost(lines)


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1([list(line) for line in lines]))
    print("Part 2:", part2([list(line) for line in lines]))
