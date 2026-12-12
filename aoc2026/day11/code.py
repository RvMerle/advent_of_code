from pathlib import Path


def part1(lines: list[str], start: int) -> int:
    acc = start
    for line in lines:
        instruction = line.removeprefix("acc = ")
        if "if" in instruction:
            instruction, condition = instruction.split(" if acc ")
            sign, value = condition.split(" ")
            if sign == ">" and acc <= int(value):
                continue
            elif sign == "<" and acc >= int(value):
                continue
        if instruction.startswith("acc + "):
            acc += int(instruction.removeprefix("acc + "))
        else:
            acc = int(instruction.removesuffix(" - acc")) - acc
    return acc


def part2(lines: list[str], desired_end: int) -> list[tuple[int, int]]:
    options: list[tuple[int, int]] = [(desired_end, desired_end)]

    for line in reversed(lines):
        instruction = line.removeprefix("acc = ")
        if "if" in instruction:
            instruction, condition = instruction.split(" if acc ")
            sign, val = condition.split(" ")
            val = int(val)
            new_options: list[tuple[int, int]] = []
            for start, end in options:
                if instruction.startswith("acc + "):
                    x = int(instruction.removeprefix("acc + "))
                    new_start, new_end = start - x, end - x
                else:
                    x = int(instruction.removesuffix(" - acc"))
                    new_start, new_end = x - end, x - start

                if sign == ">":
                    if start <= val:
                        new_options.append((start, min(end, val)))
                    if new_end > val:
                        new_options.append((max(new_start, val + 1), new_end))
                else:
                    if end >= val:
                        new_options.append((max(start, val), end))
                    if new_start < val:
                        new_options.append((new_start, min(new_end, val - 1)))

            merged_options: list[tuple[int, int]] = []
            for start, end in sorted(new_options):
                if merged_options and start <= merged_options[-1][1] + 1:
                    prev_start, prev_end = merged_options[-1]
                    merged_options[-1] = (prev_start, max(prev_end, end))
                else:
                    merged_options.append((start, end))
            options = merged_options
        elif instruction.startswith("acc + "):
            x = int(instruction.removeprefix("acc + "))
            options = [(start - x, end - x) for start, end in options]
        else:
            x = int(instruction.removesuffix(" - acc"))
            options = [(x - end, x - start) for start, end in reversed(options)]
    return options


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines, 2026))
    print("Part 2:", sum(end - start + 1 for start, end in part2(lines, 2026)))
