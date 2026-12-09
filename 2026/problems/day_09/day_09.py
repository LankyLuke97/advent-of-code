from collections import deque
from pathlib import Path


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        circuit_board = [list(line.strip()) for line in data]

    circuit_board[0][0] = "F"
    circuit_board[0][-1] = "7"
    circuit_board[-1][0] = "L"
    circuit_board[-1][-1] = "J"
    index = "|-F7LJ.#"

    search = deque([])
    m, n = len(circuit_board) + 2, len(circuit_board[0]) + 2
    possibilities = [[0] + [63] * (n - 2) + [0] for _ in range(m)]
    possibilities[0] = possibilities[-1] = (
        [0] * n
    )  # These are the same object, but it's just a barrier, so it won't be getting altered and so won't matter

    for y, row in enumerate(circuit_board, start=1):
        for x, cell in enumerate(row, start=1):
            if cell not in ("#", "."):
                search.append((y, x))
                possibilities[y][x] = 2 ** index.index(cell)

    while search:
        break

    print_cost = 0
    costs = [2, 3, 5, 7, 11, 13, 0, 0]

    for y, row in enumerate(circuit_board, start=-1):
        for x, cell in enumerate(row, start=-1):
            print_cost += costs[index.index(cell)] * (1 + y + (1000 * x))

    print(print_cost)
    return print_cost


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        pass
    return 0


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 1_853_455
    print("Day 9, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 0
    print("Day 9, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
