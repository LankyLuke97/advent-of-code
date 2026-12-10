from collections import deque
from pathlib import Path


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        circuit_board = [list(line.strip()) for line in data]
    circuit_board[0][0] = "F"
    circuit_board[0][-1] = "7"
    circuit_board[-1][0] = "L"
    circuit_board[-1][-1] = "J"

    m, n = len(circuit_board), len(circuit_board[0])
    directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
    search = deque([(y, x) for y in range(m) for x in range(n)])
    connects_down = "|F7"
    connects_left = "-7J"
    connects_right = "-FL"
    connects_up = "|LJ"

    while search:
        y, x = search.pop()
        if circuit_board[y][x] not in ("#", "."):
            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if 0 <= ny < m and 0 <= nx < n and circuit_board[ny][nx] == ".":
                    search.append((ny, nx))
            continue
        if circuit_board[y][x] == "#":
            continue
        up = "#" if y == 0 else circuit_board[y - 1][x]
        right = "#" if x == (n - 1) else circuit_board[y][x + 1]
        down = "#" if y == (m - 1) else circuit_board[y + 1][x]
        left = "#" if x == 0 else circuit_board[y][x - 1]
        found = True
        if (up in connects_down and down in connects_up) or (
            right not in connects_left + "." and left not in connects_right + "."
        ):
            circuit_board[y][x] = "|"
        elif (left in connects_right and right in connects_left) or (
            up not in connects_down + "." and down not in connects_up + "."
        ):
            circuit_board[y][x] = "-"
        elif (down in connects_up and right in connects_left) or (
            up not in connects_down + "." and left not in connects_right + "."
        ):
            circuit_board[y][x] = "F"
        elif (left in connects_right and down in connects_up) or (
            right not in connects_left + "." and up not in connects_down + "."
        ):
            circuit_board[y][x] = "7"
        elif (up in connects_down and right in connects_left) or (
            down not in connects_up + "." and left not in connects_right + "."
        ):
            circuit_board[y][x] = "L"
        elif (up in connects_down and left in connects_right) or (
            down not in connects_up + "." and right not in connects_left + "."
        ):
            circuit_board[y][x] = "J"
        else:
            found = False

        if found:
            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if 0 <= ny < m and 0 <= nx < n and circuit_board[ny][nx] == ".":
                    search.append((ny, nx))

    index = "|-F7LJ.#"
    costs = [2, 3, 5, 7, 11, 13, 0, 0]
    print_cost = sum(
        costs[index.index(cell)] * (1 + y + (1000 * x))
        for y, row in enumerate(circuit_board)
        for x, cell in enumerate(row)
    )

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
