from math import sqrt
from collections import defaultdict, deque
from pathlib import Path


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        adjacency_matrix = get_id_adjacency(data.readlines())

    middle = int(sqrt(len(adjacency_matrix))) // 2
    right = None
    left = None
    for from_, to in adjacency_matrix.items():
        if len(to) == 2:
            left = from_
            right = to[0]
            break
    if not (left and right):
        raise Exception(
            "Something has gone wrong with the construction of the adjacency matrix"
        )
    visited = set()
    for _ in range(middle - 1):
        visited.add(left)
        left = right
        for neighbour in adjacency_matrix[right]:
            if len(adjacency_matrix[neighbour]) == 3 and neighbour not in visited:
                right = neighbour
                break

    for _ in range(middle):
        visited.add(left)
        visited.add(right)
        left_neighbours = {
            neighbour
            for neighbour in adjacency_matrix[left]
            if neighbour not in visited
        }
        right_neighbours = {
            neighbour
            for neighbour in adjacency_matrix[right]
            if neighbour not in visited
        }
        for left_potential in left_neighbours:
            for right_potential in right_neighbours:
                if right_potential in adjacency_matrix[left_potential]:
                    left = left_potential
                    right = right_potential
                    break
            else:
                continue
            break

    return right


def part2(input_file: Path) -> str:
    with input_file.open() as data:
        adjacency_matrix = get_id_adjacency(data.readlines())
    grid = construct_grid(adjacency_matrix)
    realigned = (
        [(47, 30), (29, 59), (56, 35)]
        if input_file.name != "test.txt"
        else [(11, 20), (10, 22), (12, 20)]
    )

    def check_valid(grid: list[list[int]]) -> tuple[bool, int, int]:
        grid_coords = []
        for i in range(1, 4):
            for y, row in enumerate(grid):
                for x, c in enumerate(row):
                    if c == i:
                        grid_coords.append((y, x))
        offset_y, offset_x = (
            realigned[0][0] - grid_coords[0][0],
            realigned[0][1] - grid_coords[0][1],
        )
        return (
            realigned[1][0] - grid_coords[1][0] == offset_y
            and realigned[1][1] - grid_coords[1][1] == offset_x
            and realigned[2][0] - grid_coords[2][0] == offset_y
            and realigned[2][1] - grid_coords[2][1] == offset_x,
            offset_y,
            offset_x,
        )

    def transform(
        grid: list[list[int]], actions: list[str]
    ) -> tuple[bool, list[list[int]], int, int]:
        valid, offset_y, offset_x = check_valid(grid)
        if valid:
            return True, grid, offset_y, offset_x
        for i in range(len(actions)):
            new_actions = actions[:i] + actions[i + 1 :]
            if actions[i] == "flip_y":
                new_grid = grid[::-1]
                valid, result, offset_y, offset_x = transform(new_grid, new_actions)
            elif actions[i] == "flip_x":
                new_grid = [row[::-1] for row in grid]
                valid, result, offset_y, offset_x = transform(new_grid, new_actions)
            elif actions[i] == "flip_xy":
                new_grid = [list(row) for row in zip(*grid)]
                valid, result, offset_y, offset_x = transform(new_grid, new_actions)
            elif actions[i] == "clockwise":
                new_grid = [row[::-1] for row in zip(*grid)]
                valid, result, offset_y, offset_x = transform(new_grid, new_actions)
            elif actions[i] == "anticlockwise":
                new_grid = [list(row) for row in zip(*[row[::-1] for row in grid])]
                valid, result, offset_y, offset_x = transform(new_grid, new_actions)
            else:
                raise AttributeError(f"Action {actions[i]} is invalid")
            if valid:
                return True, result, offset_y, offset_x

        return False, grid, 0, 0

    _, oriented, offset_y, offset_x = transform(
        grid, ["flip_y", "flip_x", "clockwise", "anticlockwise", "flip_xy"]
    )

    target = 2026 if input_file.name != "test.txt" else 7

    for y, row in enumerate(oriented):
        for x, c in enumerate(row):
            if c == target:
                return f"{y + offset_y},{x + offset_x}"

    return "0,0"


def construct_grid(adjacency_matrix: dict[int, list[int]]) -> list[list[int]]:
    grid_size = int(sqrt(len(adjacency_matrix)))
    grid = [[0] * grid_size for _ in range(grid_size)]

    search = deque([])
    visited = set()
    for node, neighbours in adjacency_matrix.items():
        if len(neighbours) == 2:
            visited.add(node)
            grid[0][0] = node
            search.append((neighbours[0], 0, 0))
            break
    directions = iter(((0, 1), (1, 0), (0, -1), (-1, 0)))
    direction = next(directions)
    while search:
        node, y, x = search.popleft()
        if node in visited:
            continue
        if len(adjacency_matrix[node]) > 3:
            continue
        ny, nx = y + direction[0], x + direction[1]
        grid[ny][nx] = node
        visited.add(node)
        for neighbour in adjacency_matrix[node]:
            search.append((neighbour, ny, nx))
        if len(adjacency_matrix[node]) < 3:
            try:
                direction = next(directions)
            except StopIteration:
                break

    for y in range(1, grid_size - 1):
        for x in range(1, grid_size - 1):
            node = [
                node
                for node in adjacency_matrix[grid[y][x - 1]]
                if node in adjacency_matrix[grid[y - 1][x]] and node not in visited
            ][0]
            grid[y][x] = node
            visited.add(node)

    return grid


def get_id_adjacency(input: list[str]) -> dict[int, list[int]]:
    adjacency_matrix = defaultdict(list)

    for line in input:
        from_, to_ = line.strip().split("-")
        to_ = [int(id) for id in to_.split(",")]
        adjacency_matrix[int(from_)].extend(to_)
        for id in to_:
            adjacency_matrix[id].append(int(from_))

    return adjacency_matrix


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 6
    print("Day 6, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == "12,22"
    print("Day 6, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
