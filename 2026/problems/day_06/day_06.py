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


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        pass

    return 0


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
    assert part2(Path(root_dir, "test.txt")) == 0
    print("Day 6, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
