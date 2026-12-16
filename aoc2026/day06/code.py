import math
from collections import defaultdict
from pathlib import Path


def part1(lines: list[str]) -> int:
    neighbor_dict: dict[int, set[int]] = defaultdict(set)

    for line in lines:
        light, neighbors = line.split("-", 1)
        for neighbor in neighbors.split(","):
            neighbor_dict[int(light)].add(int(neighbor))
            neighbor_dict[int(neighbor)].add(int(light))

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


def part2(lines: list[str]) -> int:
    neighbor_dict: dict[int, list[int]] = defaultdict(list)

    for line in lines:
        light, neighbors = line.split("-", 1)
        for neighbor in neighbors.split(","):
            neighbor_dict[int(light)].append(int(neighbor))
            neighbor_dict[int(neighbor)].append(int(light))

    rings = {}
    count = 0
    while len(rings) < len(neighbor_dict):
        current_ring = [
            id
            for id, neighbors in neighbor_dict.items()
            if id not in rings and len(neighbors - rings.keys()) < 4
        ]
        for id in current_ring:
            rings[id] = count
        count += 1

    N = int(math.sqrt(len(neighbor_dict)))
    coords = [[0] * N for _ in range(N)]
    coords_dict = {}
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    current_direction = -1
    seen: set[int] = set()
    corners = sorted(
        id for id, neighbors in neighbor_dict.items() if len(neighbors) == 2
    )
    current_id = corners[0]
    x, y = 0, 0

    while current_id:
        seen.add(current_id)
        coords[x][y] = current_id
        coords_dict[current_id] = (x, y)

        # Compute next coordinate
        is_corner = x == y or x + y == N - 1
        is_first_corner = x == y and current_direction == 0 and len(seen) > 1

        if is_first_corner:
            next_id = next(
                iter(
                    id
                    for id in neighbor_dict[coords[x + 1][y - 1]]
                    if rings[id] == rings[current_id]
                ),
                None,
            )
        else:
            next_id = next(
                iter(
                    id
                    for id in neighbor_dict[current_id]
                    if id not in seen and rings[id] == rings[current_id]
                ),
                None,
            )

        if next_id is None or (is_corner and not is_first_corner):
            # Corner
            current_direction = (current_direction + 1) % 4
        dx, dy = directions[current_direction]
        x += dx
        y += dy

        if next_id is None:
            next_id = next(
                iter(
                    id
                    for id in neighbor_dict[current_id]
                    if id not in seen and rings[id] == rings[current_id] + 1
                ),
                None,
            )
        current_id = next_id

    for id in [1, 2, 3, 2026]:
        (
            x,
            y,
        ) = coords_dict[id]
        print(f"{id:4d} - ({x:2d}, {y:2d}) / ({60 - x:2d},{y + 26:2d})")

    return -1


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
