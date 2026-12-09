from pathlib import Path


def part1(line: str) -> int:
    for i in range(1, len(line)):
        pattern = list(line[:i])
        valid = True
        for j, char in enumerate(line):
            if char == "?":
                continue
            elif pattern[j % i] == "?":
                pattern[j % i] = char
            elif pattern[j % i] != char:
                valid = False
                break
        if valid:
            return i
    return len(line)


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", sum(part1(line) for line in lines))
    print("Part 2:", part1("".join(lines)))
