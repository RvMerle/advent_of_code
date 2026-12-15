import heapq
from collections import defaultdict, deque
from functools import cache
from itertools import groupby
from math import inf, isfinite
from pathlib import Path
from typing import Literal

Direction = Literal["west", "north", "east", "south"]
ExitDistances = dict[Direction, list[tuple[int, float]]]
RoomSummary = dict[Direction, dict[int, ExitDistances]]
SearchState = tuple[int, int, Direction, int]


def mundane_doorway_distances(
    grid: list[str], start_i: int, start_j: int
) -> dict[Direction, float]:
    directions = [(-1, 0), (+1, 0), (0, -1), (0, +1)]
    queue = deque([(start_i, start_j)])
    min_cost = [[inf for _ in grid[0]] for _ in grid]
    min_cost[start_i][start_j] = 0

    while queue:
        i, j = queue.popleft()
        for di, dj in directions:
            new_i = i + di
            new_j = j + dj
            if (
                0 <= new_i < len(grid)
                and 0 <= new_j < len(grid[0])
                and grid[new_i][new_j] == "."
                and min_cost[new_i][new_j] == inf
            ):
                min_cost[new_i][new_j] = min_cost[i][j] + 1
                queue.append((new_i, new_j))

    mid = len(grid) // 2
    return {
        "west": min_cost[mid][0],
        "north": min_cost[0][mid],
        "east": min_cost[mid][-1],
        "south": min_cost[-1][mid],
    }


def parse_schematic(
    lines: list[str],
) -> tuple[dict[str, list[str]], dict[str, RoomSummary], int]:
    blocks = [list(block) for nonempty, block in groupby(lines, bool) if nonempty]
    mundane_width = len(blocks[2][0])
    templates: dict[str, list[str]] = {}
    neighbors: dict[str, RoomSummary] = {}

    for i in range(0, len(blocks), 3):
        header, template, grid = blocks[i : i + 3]
        room_type = header[0].removeprefix('Room "').removesuffix('":')
        templates[room_type] = template

        mid = len(grid) // 2
        entrances: dict[Direction, tuple[int, int]] = {
            "west": (mid, 0),
            "north": (0, mid),
            "east": (mid, len(grid[0]) - 1),
            "south": (len(grid) - 1, mid),
        }
        room_neighbors: RoomSummary = {}
        for entrance, (i, j) in entrances.items():
            exits = {
                side: [(mid, distance)]
                for side, distance in mundane_doorway_distances(grid, i, j).items()
                if side != entrance and isfinite(distance)
            }
            if exits:
                room_neighbors[entrance] = {mid: exits}
        neighbors[room_type] = room_neighbors

    return templates, neighbors, mundane_width


def find_boundary_exit_distances(
    cells: list[str],
    neighbors: dict[str, RoomSummary],
    start_i: int,
    start_j: int,
    start_entrance: Direction,
    start_index: int,
    child_width: int,
) -> ExitDistances:
    grid_size = len(cells)
    start: SearchState = (start_i, start_j, start_entrance, start_index)
    queue: list[tuple[float, SearchState]] = [(0, start)]
    min_cost: dict[SearchState, float] = {start: 0}
    shortest_paths: dict[tuple[Direction, int], float] = {}
    directions: dict[Direction, tuple[int, int, Direction]] = {
        "west": (0, -1, "east"),
        "north": (-1, 0, "south"),
        "east": (0, 1, "west"),
        "south": (1, 0, "north"),
    }

    while queue:
        cost, state = heapq.heappop(queue)
        if cost != min_cost[state]:
            continue

        i, j, entrance, index = state
        room = neighbors[cells[i][j]]
        for exit_side, exits in room.get(entrance, {}).get(index, {}).items():
            di, dj, next_entrance = directions[exit_side]
            new_i, new_j = i + di, j + dj
            for exit_index, distance in exits:
                exit_cost = cost + distance

                if new_i < 0 or new_j < 0 or new_i == grid_size or new_j == grid_size:
                    child_position = i if di == 0 else j
                    boundary_index = child_position * child_width + exit_index
                    key = (exit_side, boundary_index)
                    shortest_paths[key] = min(shortest_paths.get(key, inf), exit_cost)
                    continue

                next_state = (new_i, new_j, next_entrance, exit_index)
                next_cost = exit_cost + 1
                if next_cost < min_cost.get(next_state, inf):
                    min_cost[next_state] = next_cost
                    heapq.heappush(queue, (next_cost, next_state))

    result: ExitDistances = defaultdict(list)
    for (direction, index), cost in shortest_paths.items():
        result[direction].append((index, cost))
    return result


def summarize_template(
    cells: list[str],
    neighbors: dict[str, RoomSummary],
    child_width: int,
) -> RoomSummary:
    grid_size = len(cells)
    last = grid_size - 1
    summary: RoomSummary = defaultdict(dict)
    for position in range(grid_size):
        entrances: tuple[tuple[Direction, int, int], ...] = (
            ("west", position, 0),
            ("north", 0, position),
            ("east", position, last),
            ("south", last, position),
        )
        for start_entrance, start_i, start_j in entrances:
            child_type = cells[start_i][start_j]
            for start_index in neighbors[child_type].get(start_entrance, {}):
                exits = find_boundary_exit_distances(
                    cells,
                    neighbors,
                    start_i,
                    start_j,
                    start_entrance,
                    start_index,
                    child_width,
                )
                if exits:
                    boundary_index = position * child_width + start_index
                    summary[start_entrance][boundary_index] = exits
    return summary


def part1(lines: list[str], expansions: int = 8) -> float:
    if expansions < 0:
        raise ValueError("expansions must be non-negative")
    templates, mundane_neighbors, mundane_width = parse_schematic(lines)
    template_width = len(templates["T"])

    @cache
    def summarize_room_at_depth(room_type: str, depth: int) -> RoomSummary:
        if depth == 0:
            return mundane_neighbors[room_type]
        cells = templates[room_type]
        neighbors = {
            child_type: summarize_room_at_depth(child_type, depth - 1)
            for child_type in set("".join(cells))
        }
        child_width = mundane_width * template_width ** (depth - 1)
        return summarize_template(cells, neighbors, child_width)

    # Even zero expansions deploys the initial T template.
    workshop = summarize_room_at_depth("T", expansions + 1)
    return min(
        cost for exits in workshop["west"].values() for _, cost in exits.get("east", [])
    )


if __name__ == "__main__":
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().splitlines()

    print("Part 1:", part1(lines))
