import heapq
from collections import deque
from pathlib import Path


def part1(lines: list[str]) -> int:
    seen: set[tuple[int, int]] = set()

    def dfs(i: int, j: int) -> int:
        if lines[i][j] == "S":
            return 0
        elif lines[i][j] == "#" or (i, j) in seen:
            return 9999999999
        seen.add((i, j))
        return (
            min(
                dfs(i - 1, j),
                dfs(i + 1, j),
                dfs(i, j - 1),
                dfs(i, j + 1),
            )
            + 1
        )

    res = 0
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char == "@":
                res += dfs(i, j)
    return res


def part2(lines: list[str]) -> int:
    start_positions: list[tuple[int, int]] = []
    shelters: set[tuple[int, int]] = set()
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char == "@":
                start_positions.append((i, j))
            elif char == "S":
                shelters.add((i, j))

    remaining_distances = [[9999] * len(lines[0]) for _ in lines]
    queue: deque[tuple[int, int]] = deque(shelters)
    for shelter in shelters:
        i, j = shelter
        remaining_distances[i][j] = 0
    while queue:
        position = queue.popleft()
        i, j = position
        if lines[i - 1][j] != "#" and remaining_distances[i - 1][j] == 9999:
            remaining_distances[i - 1][j] = remaining_distances[i][j] + 1
            queue.append((i - 1, j))
        if lines[i + 1][j] != "#" and remaining_distances[i + 1][j] == 9999:
            remaining_distances[i + 1][j] = remaining_distances[i][j] + 1
            queue.append((i + 1, j))
        if lines[i][j - 1] != "#" and remaining_distances[i][j - 1] == 9999:
            remaining_distances[i][j - 1] = remaining_distances[i][j] + 1
            queue.append((i, j - 1))
        if lines[i][j + 1] != "#" and remaining_distances[i][j + 1] == 9999:
            remaining_distances[i][j + 1] = remaining_distances[i][j] + 1
            queue.append((i, j + 1))

    def max_remaining_distances(positions: list[tuple[int, int]]) -> int:
        return max(remaining_distances[i][j] for (i, j) in positions)

    keys = ["U", "D", "L", "R"]
    heap: list[tuple[int, str, list[tuple[int, int]]]] = [
        (
            max_remaining_distances(start_positions),
            "",
            start_positions,
        )
    ]
    best_steps = {tuple(start_positions): 0}
    while heap:
        pattern: str
        positions: list[tuple[int, int]]
        _, pattern, positions = heapq.heappop(heap)
        if len(pattern) != best_steps[tuple(positions)]:
            continue

        safe = True
        for position in positions:
            if position not in shelters:
                safe = False
                break
        if safe:
            return len(pattern)

        for key in keys:
            new_positions = []
            for position in positions:
                i, j = position
                if key == "U":
                    if lines[i - 1][j] == "#":
                        new_positions.append((i, j))
                    else:
                        new_positions.append((i - 1, j))
                elif key == "D":
                    if lines[i + 1][j] == "#":
                        new_positions.append((i, j))
                    else:
                        new_positions.append((i + 1, j))
                elif key == "L":
                    if lines[i][j - 1] == "#":
                        new_positions.append((i, j))
                    else:
                        new_positions.append((i, j - 1))
                else:
                    if lines[i][j + 1] == "#":
                        new_positions.append((i, j))
                    else:
                        new_positions.append((i, j + 1))
            steps = len(pattern) + 1
            state = tuple(new_positions)
            if steps >= best_steps.get(state, float("inf")):
                continue
            best_steps[state] = steps
            heapq.heappush(
                heap,
                (
                    steps + max_remaining_distances(new_positions),
                    pattern + key,
                    new_positions,
                ),
            )
    raise RuntimeError


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    res1, res2 = 1, 1
    group: list[str] = []
    for line in lines + [""]:
        if line == "":
            res1 *= part1(group)
            res2 *= part2(group)
            group = []
        else:
            group.append(line)
    print("Part 1:", res1)
    print("Part 2:", res2)
