from pathlib import Path
from typing import cast

from sympy import Matrix


def locate(instructions: dict[str, str], location: str) -> tuple[int, int]:
    instruction = instructions[location]
    if instruction.startswith("at "):
        x, y = instruction[3:].split(",")
        return int(x), int(y)
    elif "from" in instruction:
        delta, other = instruction.split(" from ")
        x, y = locate(instructions, other)
        dx, dy = delta.split(",")
        return x + int(dx), y + int(dy)
    else:
        start, end = instruction[8:].split(" and ")
        start_x, start_y = locate(instructions, start)
        end_x, end_y = locate(instructions, end)
        return (start_x + end_x) // 2, (start_y + end_y) // 2


def part1(lines: list[str]) -> tuple[int, int]:
    instructions: dict[str, str] = {}
    for line in lines:
        location, instruction = line.split(" is ")
        instructions[location] = instruction

    return locate(instructions, "SHOVEL")


def part2(lines: list[str]) -> tuple[int, int]:
    # Create unique ID for each location
    locations: set[str] = set()
    for line in lines:
        location, instruction = line.split(" is ")
        if instruction.startswith("at "):
            locations.add(location)
        elif "from" in instruction:
            _, other = instruction.split(" from ")
            locations.add(location)
            locations.add(other)
        else:
            start, end = instruction[8:].split(" and ")
            locations.add(location)
            locations.add(start)
            locations.add(end)
    ids: dict[str, int] = {}
    for location in locations:
        ids[location] = len(ids)

    # Create matrix representing instructions as equations
    A: list[list[int]] = []
    dx: list[int] = []
    dy: list[int] = []

    for line in lines:
        location, instruction = line.split(" is ")
        row = [0] * len(ids)

        if instruction.startswith("at "):
            x, y = instruction[3:].split(",")
            row[ids[location]] = 1
            A.append(row)
            dx.append(int(x))
            dy.append(int(y))

        elif "from" in instruction:
            delta, other = instruction.split(" from ")
            rel_x, rel_y = delta.split(",")
            row[ids[location]] = 1
            row[ids[other]] = -1
            A.append(row)
            dx.append(int(rel_x))
            dy.append(int(rel_y))

        else:
            start, end = instruction[8:].split(" and ")
            row[ids[location]] = 2
            row[ids[start]] = -1
            row[ids[end]] = -1
            A.append(row)
            dx.append(0)
            dy.append(0)

    # Reduce matrix to row-echelon form
    augmented: Matrix = Matrix(A).row_join(Matrix(dx)).row_join(Matrix(dy))
    reduced, pivots = cast(tuple[Matrix, tuple[int, ...]], augmented.rref())

    row = pivots.index(ids["X"])
    x, y = int(reduced[row, -2]), int(reduced[row, -1])
    return x, y


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
