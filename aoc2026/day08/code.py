from math import isqrt
from pathlib import Path


def part1(seed: str, start: int, length: int) -> str:
    cur = seed
    count = 0
    while len(cur) < start + length:
        cur += cur[count : count * 2 + 1][::-1]
        count += 1
    return cur[start - 1 : start + length - 1]


def part2(seed: str, start: int, length: int) -> str:
    # For small cases use code from part 1
    if start < 1000:
        return part1(seed, start, length)

    # Recursively find the block where the relevant part of the password comes from
    # Assume the whole range lies in a single appended block.
    q = start - len(seed)
    step = (isqrt(1 + 8 * (q - 1)) - 1) // 2 + 1
    previous = step * (step - 1) // 2
    offset = q - previous - 1
    source_start = 2 * step - offset - length
    return part2(seed, source_start, length)[::-1]


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        seed, start, length = f.read().splitlines()

    print(
        "Part 1:",
        part1(
            seed.removeprefix("Seed: "),
            int(start.removeprefix("Password start: ")),
            int(length.removeprefix("Password length: ")),
        ),
    )

    print(
        "Part 2:",
        part2(
            seed.removeprefix("Seed: "),
            int(start.removeprefix("Password start: ")) + 100000000000000,
            int(length.removeprefix("Password length: ")),
        ),
    )
