from collections import defaultdict
from pathlib import Path


def part1(lines: list[str]) -> int:
    neighbor_dict: dict[str, set[str]] = defaultdict(set)

    for line in lines:
        light, neighbors = line.split("-", 1)
        for neighbor in neighbors.split(","):
            neighbor_dict[light].add(neighbor)
            neighbor_dict[neighbor].add(light)

    while len(neighbor_dict) > 1:
        outer_ring = set(
            id for id, neighbors in neighbor_dict.items() if len(neighbors) < 4
        )
        neighbor_dict = {
            light: neighbors - outer_ring
            for light, neighbors in neighbor_dict.items()
            if light not in outer_ring
        }

    return int(list(neighbor_dict.keys())[0])


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines))
