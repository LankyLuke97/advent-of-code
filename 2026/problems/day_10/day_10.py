from itertools import combinations
from collections import defaultdict, deque
from heapq import heappop, heappush
import math
from pathlib import Path


# There are some constraints that make this easier, based on provided input:
# - No robot can access more than one shelter.
# - No robot can accidentally interfere with another.
# - The map is bounded by immovable tiles.
# For us, that means there's a whole set of generalised cases we can ignore.
# Simply pick a robot, BFS or DFS till the end, count moves, sum.
# I shudder to think what part 2 may bring.
DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def solve_maze(maze: list[str]) -> int:
    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []
    visited: set[tuple[int, int]] = set()
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == "S":
                shelters.append((y, x))
            elif cell == "@":
                robots.append((y, x))
    total_instructions = 0
    for y, x in robots:
        search = deque([(y, x, 0)])
        while search:
            y, x, instructions = search.popleft()
            if (y, x) in shelters:
                total_instructions += instructions
                break
            if (y, x) in visited:
                continue
            visited.add((y, x))
            for dy, dx in DIRECTIONS:
                ny, nx = y + dy, x + dx
                if maze[ny][nx] != "#" and (ny, nx) not in visited:
                    search.append((ny, nx, instructions + 1))
    return total_instructions


def part1(input_file: Path) -> int:
    maze = []
    answer = 1
    with input_file.open() as data:
        for line in data:
            line = line.strip()
            if line:
                maze.append(line)
            else:
                answer *= solve_maze(maze)
                maze = []
        if maze:
            answer *= solve_maze(maze)
    return answer


def build_robot_graph(
    maze: list[str], robot: tuple[int, int]
) -> tuple[list[list[int]], int]:
    distance = {robot: 0}
    cells = [robot]
    search = deque([robot])

    while search:
        cell = search.popleft()
        for dy, dx in DIRECTIONS:
            next_cell = move(maze, cell, (dy, dx))
            if next_cell in distance:
                continue
            distance[next_cell] = len(cells)
            cells.append(next_cell)
            search.append(next_cell)
    return (
        [
            [distance[move(maze, cell, (dy, dx))] for dy, dx in DIRECTIONS]
            for cell in cells
        ],
        [distance[cell] for cell in cells if maze[cell[0]][cell[1]] == "S"][0],
    )


def count_instructions(maze: list[str], robots: tuple[tuple[int, int], ...]) -> int:
    graphs = [build_robot_graph(maze, robot) for robot in robots]
    trans = [trans for trans, _ in graphs]
    goal = tuple(g for _, g in graphs)
    start = (0,) * len(robots)

    pairs = []

    for i, j in combinations(range(len(robots)), 2):
        dist = pair_distances(trans[i], goal[i], trans[j], goal[j])
        pairs.append((i, j, len(trans[j]), dist))

    def heuristic(state: tuple[int, ...]) -> int:
        return max(
            (dist[state[i] * nb + state[j]] for i, j, nb, dist in pairs), default=0
        )

    best = {start: 0}
    heap = [(heuristic(start), 0, start)]

    while heap:
        _, g, state = heappop(heap)

        if state == goal:
            return g

        if g > best[state]:
            continue

        for d in range(4):
            next_state = tuple(trans[i][x][d] for i, x in enumerate(state))
            next_g = g + 1

            if next_g >= best.get(next_state, 1_000_000_000):
                continue

            h = heuristic(next_state)

            if h >= 1_000_000_000:
                continue

            best[next_state] = next_g

            heappush(heap, (next_g + h, next_g, next_state))

    return -1


def move(
    maze: list[str], cell: tuple[int, int], change: tuple[int, int]
) -> tuple[int, int]:
    new_cell = (cell[0] + change[0], cell[1] + change[1])
    return cell if maze[new_cell[0]][new_cell[1]] == "#" else new_cell


def pair_distances(
    trans_a: list[list[int]], goal_a: int, trans_b: list[list[int]], goal_b: int
) -> list[int]:
    na, nb = len(trans_a), len(trans_b)
    rev: list[list[int]] = [[] for _ in range(na * nb)]

    for a in range(na):
        for b in range(nb):
            for d in range(4):
                state = trans_a[a][d] * nb + trans_b[b][d]
                rev[state].append(a * nb + b)

    dist: list[int] = [1_000_000_000] * (na * nb)
    goal = goal_a * nb + goal_b

    dist[goal] = 0

    search = deque([goal])

    while search:
        x = search.popleft()
        for y in rev[x]:
            if dist[y] == 1_000_000_000:
                dist[y] = dist[x] + 1
                search.append(y)

    return dist


def solve_simultaneous(maze: list[str]) -> int:
    robots = tuple(
        (y, x)
        for y, row in enumerate(maze)
        for x, cell in enumerate(row)
        if cell == "@"
    )
    return count_instructions(maze, robots)


def part2(input_file: Path) -> int:
    answer = 1
    with input_file.open() as data:
        data = data.read()
    for maze in data.split("\n\n"):
        answer *= solve_simultaneous(maze.split("\n"))

    return answer


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 48_384
    print("Day 10, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 11_424
    print("Day 10, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
