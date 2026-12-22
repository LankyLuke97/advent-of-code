import os
from collections import deque
from pathlib import Path


def loop_size(
    circuit_board: list[list[str]],
    from_cell: tuple[int, int],
    to_cell: tuple[int, int] | None = None,
    cannot_use: set[tuple[int, int]] | None = None,
    pretty=False,
) -> int:
    prev = cannot_use or set()
    directions = ((-1, 0, "|F7"), (0, 1, "-7J"), (1, 0, "|LJ"), (0, -1, "-FL"))
    count = 0

    if pretty:
        for row in circuit_board:
            print("".join(row))
        print("Checking for loop", from_cell, to_cell, cannot_use)
        input()

    cur = from_cell
    while cur not in prev:
        count += 1
        if pretty:
            os.system("clear")
            for i, row in enumerate(circuit_board):
                if i != cur[0]:
                    print("".join(row))
                else:
                    s = ""
                    for j, cell in enumerate(row):
                        if j == cur[1]:
                            s += "O"
                        else:
                            s += cell
                    print(s)
            input()

        for dy, dx, live_options in directions:
            y, x = cur[0] + dy, cur[1] + dx
            if (
                (y, x) not in prev
                and 0 <= y < len(circuit_board)
                and 0 <= x < len(circuit_board[y])
                and circuit_board[y][x] in live_options
            ):
                prev.add(cur)
                cur = (y, x)
                break

        else:
            # No loop
            return -1
    # Loop of count size
    return count


def cost_to_print_board(circuit_board: list[list[str]]) -> int:
    index = "|-F7LJ.#"
    costs = [2, 3, 5, 7, 11, 13, 0, 0]
    return sum(
        costs[index.index(cell)] * (1 + y + (1000 * x))
        for y, row in enumerate(circuit_board)
        for x, cell in enumerate(row)
    )


def fill_cell(circuit_board: list[list[str]], y: int, x: int) -> str | None:
    directions = (
        (-1, 0, "|F7", "-LJ"),
        (0, 1, "-7J", "|FL"),
        (1, 0, "|LJ", "-F7"),
        (0, -1, "-FL", "|7J"),
    )
    dead_options = []
    live_options = []

    for dy, dx, _, dead in directions:
        ny, nx = y + dy, x + dx
        if (
            ny < 0
            or ny >= len(circuit_board)
            or nx < 0
            or nx >= len(circuit_board[0])
            or circuit_board[ny][nx] in dead
            or circuit_board[ny][nx] == "#"
        ):
            dead_options.append(True)
            live_options.append(False)
        elif circuit_board[ny][nx] == ".":
            dead_options.append(False)
            live_options.append(False)
        else:
            dead_options.append(False)
            live_options.append(True)

    if sum(dead_options) == 2:
        connection_indexes = tuple(i for i, dead in enumerate(dead_options) if not dead)
    elif sum(live_options) == 2:
        connection_indexes = tuple(i for i, live in enumerate(live_options) if live)
    else:
        return None

    connections = {
        (0, 1): "L",
        (0, 2): "|",
        (0, 3): "J",
        (1, 2): "F",
        (1, 3): "-",
        (2, 3): "7",
    }
    return connections.get(connection_indexes)


def guess_cell(circuit_board: list[list[str]], y: int, x: int) -> str | None:
    directions = (
        (-1, 0, "|F7", "-LJ"),
        (0, 1, "-7J", "|FL"),
        (1, 0, "|LJ", "-F7"),
        (0, -1, "-FL", "|7J"),
    )
    dead_options = []
    live_options = []

    for dy, dx, _, dead in directions:
        ny, nx = y + dy, x + dx
        if (
            ny < 0
            or ny >= len(circuit_board)
            or nx < 0
            or nx >= len(circuit_board[y])
            or circuit_board[ny][nx] in dead
            or circuit_board[ny][nx] == "#"
        ):
            dead_options.append(True)
            live_options.append(False)
        elif circuit_board[ny][nx] == ".":
            dead_options.append(False)
            live_options.append(False)
        else:
            dead_options.append(False)
            live_options.append(True)

    if sum(live_options) != 1 or sum(dead_options) != 1:
        return None

    live_index = [i for i, val in enumerate(live_options) if val][0]
    option_indexes = [
        i
        for i, (live, dead) in enumerate(zip(live_options, dead_options))
        if not (live or dead)
    ]
    to_cell = (y + directions[live_index][0], x + directions[live_index][1])
    connections = []
    for option_index in option_indexes:
        from_cell = (y + directions[option_index][0], x + directions[option_index][1])
        if loop_size(circuit_board, from_cell, to_cell, {(y, x)}, pretty=True) == -1:
            connections.append(tuple(sorted([live_index, option_index])))
    if len(connections) != 1:
        return None

    return {
        (0, 1): "L",
        (0, 2): "|",
        (0, 3): "J",
        (1, 2): "F",
        (1, 3): "-",
        (2, 3): "7",
    }.get(connections[0])


def solve_board(
    circuit_board: list[list[str]], start_search: list[tuple[int, int]] | None = None
) -> list[list[str]]:
    m, n = len(circuit_board), len(circuit_board[0])
    directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
    search = start_search or deque(
        [(y, x) for y in range(m) for x in range(n) if circuit_board[y][x] == "."]
    )

    while search:
        y, x = search.pop()
        if circuit_board[y][x] != ".":
            continue
        if cell := fill_cell(circuit_board, y, x):
            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if 0 <= ny < m and 0 <= nx < n and circuit_board[ny][nx] == ".":
                    search.append((ny, nx))
            circuit_board[y][x] = cell
    return circuit_board


def fully_solve_board(circuit_board: list[list[str]]) -> list[list[str]]:
    m, n = len(circuit_board), len(circuit_board[0])
    traces = sum(1 if c != "#" else 0 for row in circuit_board for c in row)
    circuit_board = solve_board(circuit_board)

    while (size := loop_size(circuit_board, (0, 0))) != traces:
        if size != -1:
            loop_size(circuit_board, (0, 0), pretty=True)
            raise ValueError("Early loop")
        else:
            print("loop size:", size)
        for y, x in ((y, x) for y in range(m) for x in range(n)):
            if circuit_board[y][x] != ".":
                continue
            if trace := guess_cell(circuit_board, y, x):
                circuit_board[y][x] = trace
                circuit_board = solve_board(
                    circuit_board,
                    [
                        (y + dy, x + dx)
                        for dy, dx in ((-1, 0), (0, 1), (1, 0), (0, -1))
                        if 0 <= y + dy < m and 0 <= x + dx < n
                    ],
                )
                break
        else:
            loop_size(circuit_board, (0, 0), pretty=True)
            for row in circuit_board:
                print("".join(row))
            raise ValueError("Unable to make further deductions")

    for row in circuit_board:
        print("".join(row))
    return circuit_board


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        circuit_board = [list(line.strip()) for line in data]

    return cost_to_print_board(solve_board(circuit_board))


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        circuit_board = [list(line.strip()) for line in data]

    return cost_to_print_board(fully_solve_board(circuit_board))


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 1_853_455
    print("Day 9, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 2_663_193
    print("Day 9, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()


def finished_board(circuit_board: list[list[str]], blockages: int) -> bool:
    if any(c == "." for row in circuit_board for c in row):
        return False
    cur = (0, 0)
    visited = set()
    count = 0
    m, n = len(circuit_board), len(circuit_board[0])

    while cur != (0, 0) or (0, 0) not in visited:
        count += 1
        if cur in visited:
            return False
        visited.add(cur)
        if cur[0] == m or cur[1] == n:
            return False
        match circuit_board[cur[0]][cur[1]]:
            case "|":
                potential = (cur[0] - 1, cur[1])
                if potential in visited:
                    potential = (cur[0] + 1, cur[1])
            case "-":
                potential = (cur[0], cur[1] - 1)
                if potential in visited:
                    potential = (cur[0], cur[1] + 1)
            case "F":
                potential = (cur[0] + 1, cur[1])
                if potential in visited:
                    potential = (cur[0], cur[1] + 1)
            case "7":
                potential = (cur[0] + 1, cur[1])
                if potential in visited:
                    potential = (cur[0], cur[1] - 1)
            case "L":
                potential = (cur[0] - 1, cur[1])
                if potential in visited:
                    potential = (cur[0], cur[1] + 1)
            case "J":
                potential = (cur[0] - 1, cur[1])
                if potential in visited:
                    potential = (cur[0], cur[1] - 1)

        cur = potential

    return count + blockages == len(circuit_board) * len(circuit_board[0])


def recursive_solve(
    circuit_board: list[list[str]], blockages: int, index: int = 0
) -> list[list[str]] | None:
    circuit_board = solve_board(circuit_board)

    if finished_board(circuit_board, blockages):
        return circuit_board

    connects_down = "|F7"
    connects_left = "-7J"
    connects_right = "-FL"
    connects_up = "|LJ"
    m, n = len(circuit_board), len(circuit_board[0])
    for index in range(index, m * n):
        i, j = divmod(index, n)

        if circuit_board[i][j] != ".":
            continue

        up = "#" if i == 0 else circuit_board[i - 1][j]
        right = "#" if j == n - 1 else circuit_board[i][j + 1]
        down = "#" if i == m - 1 else circuit_board[i + 1][j]
        left = "#" if j == 0 else circuit_board[i][j - 1]

        candidates = []

        if (
            up in connects_down + "."
            and down in connects_up + "."
            and right not in connects_left
            and left not in connects_right
        ):
            candidates.append("|")
        if (
            right in connects_left + "."
            and left in connects_right + "."
            and up not in connects_down
            and down not in connects_up
        ):
            candidates.append("-")
        if (
            right in connects_left + "."
            and down in connects_up + "."
            and up not in connects_down
            and left not in connects_right
        ):
            candidates.append("F")
        if (
            left in connects_right + "."
            and down in connects_up + "."
            and right not in connects_left
            and up not in connects_down
        ):
            candidates.append("7")
        if (
            right in connects_left + "."
            and up in connects_down + "."
            and left not in connects_right
            and down not in connects_up
        ):
            candidates.append("L")
        if (
            up in connects_down + "."
            and left in connects_right + "."
            and right not in connects_left
            and down not in connects_up
        ):
            candidates.append("J")

        for pipe in candidates:
            new_board = [row.copy() for row in circuit_board]
            new_board[i][j] = pipe

            result = recursive_solve(new_board, blockages, index + 1)

            if result is not None:
                return result

        return None

    return None
