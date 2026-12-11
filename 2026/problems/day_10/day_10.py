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
def solve_maze(maze: list[str]) -> int:
    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []
    directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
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
            for dy, dx in directions:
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


def distance_to_shelter(maze: list[str]) -> dict[tuple[int, int], int]:
    distances = {}
    queue = deque()

    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == "S":
                distances[(y, x)] = 0
                queue.append((y, x))

    directions = ((-1, 0), (0, 1), (1, 0), (0, -1))

    while queue:
        y, x = queue.popleft()

        for dy, dx in directions:
            ny, nx = y + dy, x + dx
            if maze[ny][nx] == "#" or (ny, nx) in distances:
                continue

            distances[(ny, nx)] = distances[(y, x)] + 1
            queue.append((ny, nx))

    return distances


def solve_simultaneous(maze: list[str]) -> int:
    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []
    directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
    visited = defaultdict(lambda: math.inf)
    costs = distance_to_shelter(maze)
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == "S":
                shelters.append((y, x))
            elif cell == "@":
                robots.append((y, x))
    search = [(max(costs[robot] for robot in robots), 0, robots)]
    total_instructions = 1_000_000_000
    while search:
        _, instructions, robots = heappop(search)
        if instructions >= total_instructions:
            continue
        if all(robot in shelters for robot in robots):
            total_instructions = min(total_instructions, instructions)
            continue
        hash_robots = tuple(robots)
        if instructions >= visited[hash_robots]:
            continue
        visited[hash_robots] = instructions
        for dy, dx in directions:
            new_robots = []
            for y, x in robots:
                ny, nx = y + dy, x + dx
                if maze[ny][nx] != "#":
                    new_robots.append((ny, nx))
                else:
                    new_robots.append((y, x))
            if instructions + 1 <= visited[tuple(new_robots)]:
                heappush(
                    search,
                    (
                        instructions + 1 + max(costs[robot] for robot in new_robots),
                        instructions + 1,
                        new_robots,
                    ),
                )
    return total_instructions


def part2(input_file: Path) -> int:
    maze = []
    answer = 1
    with input_file.open() as data:
        for line in data:
            line = line.strip()
            if line:
                maze.append(line)
            else:
                answer *= solve_simultaneous(maze)
                print(answer)
                maze = []
        if maze:
            answer *= solve_simultaneous(maze)
            print(answer)
    return answer


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 48_384
    print("Day 10, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 11_424
    print("Day 10, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
