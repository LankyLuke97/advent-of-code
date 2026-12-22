from collections import deque
from pathlib import Path


# Base print times in microseconds for each trace shape.
BASE_TIME: dict[str, int] = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

# Mapping from trace shape to its 4 incident edge states: (up, down, left, right).
SHAPE_TO_EDGES: dict[str, tuple[bool, bool, bool, bool]] = {
    "|": (True, True, False, False),
    "-": (False, False, True, True),
    "F": (False, True, False, True),
    "7": (False, True, True, False),
    "L": (True, False, False, True),
    "J": (True, False, True, False),
}

EDGES_TO_SHAPE: dict[tuple[bool, bool, bool, bool], str] = {
    edges: shape for shape, edges in SHAPE_TO_EDGES.items()
}


def _solve_grid(grid: list[str], *, prevent_subloops: bool) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    total_trace = sum(1 for r in range(rows) for c in range(cols) if grid[r][c] != "#")

    # v_edges[r][c]: edge between (r-1, c) and (r, c)
    v_edges: list[list[bool | None]] = [[None] * cols for _ in range(rows + 1)]
    # h_edges[r][c]: edge between (r, c-1) and (r, c)
    h_edges: list[list[bool | None]] = [[None] * (cols + 1) for _ in range(rows)]

    # Outer boundary edges cannot have connections.
    for c in range(cols):
        v_edges[0][c] = False
        v_edges[rows][c] = False
    for r in range(rows):
        h_edges[r][0] = False
        h_edges[r][cols] = False

    # Disjoint-set union over grid cells to track connected components of True edges.
    parent = list(range(rows * cols))
    comp_size = [1] * (rows * cols)

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            if comp_size[ra] < comp_size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            comp_size[ra] += comp_size[rb]

    queue: deque[tuple[int, int]] = deque()
    in_queue: set[tuple[int, int]] = set()

    def set_edge_v(er: int, ec: int, val: bool) -> None:
        if v_edges[er][ec] is not None:
            return
        v_edges[er][ec] = val
        if val and prevent_subloops:
            union((er - 1) * cols + ec, er * cols + ec)
        for nr in (er - 1, er):
            if 0 <= nr < rows and grid[nr][ec] == "." and (nr, ec) not in in_queue:
                queue.append((nr, ec))
                in_queue.add((nr, ec))

    def set_edge_h(er: int, ec: int, val: bool) -> None:
        if h_edges[er][ec] is not None:
            return
        h_edges[er][ec] = val
        if val and prevent_subloops:
            union(er * cols + (ec - 1), er * cols + ec)
        for nc in (ec - 1, ec):
            if 0 <= nc < cols and grid[er][nc] == "." and (er, nc) not in in_queue:
                queue.append((er, nc))
                in_queue.add((er, nc))

    # Seed known tiles, obstructions, and boundary-adjacent damaged tiles.
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch == "#":
                up, down, left, right = False, False, False, False
            elif ch in SHAPE_TO_EDGES:
                up, down, left, right = SHAPE_TO_EDGES[ch]
            else:
                if (r == 0 or r == rows - 1 or c == 0 or c == cols - 1) and (
                    r,
                    c,
                ) not in in_queue:
                    queue.append((r, c))
                    in_queue.add((r, c))
                continue
            set_edge_v(r, c, up)
            set_edge_v(r + 1, c, down)
            set_edge_h(r, c, left)
            set_edge_h(r, c + 1, right)

    unknown_v = [
        (r, c) for r in range(1, rows) for c in range(cols) if v_edges[r][c] is None
    ]
    unknown_h = [
        (r, c) for r in range(rows) for c in range(1, cols) if h_edges[r][c] is None
    ]

    while True:
        # Propagate degree-2 constraints.
        while queue:
            r, c = queue.popleft()
            in_queue.discard((r, c))

            edges = (
                v_edges[r][c],
                v_edges[r + 1][c],
                h_edges[r][c],
                h_edges[r][c + 1],
            )
            true_count = sum(1 for e in edges if e is True)
            false_count = sum(1 for e in edges if e is False)

            if true_count + false_count == 4:
                continue

            fill_val: bool | None = None
            if true_count == 2:
                fill_val = False
            elif false_count == 2:
                fill_val = True

            if fill_val is not None:
                if v_edges[r][c] is None:
                    set_edge_v(r, c, fill_val)
                if v_edges[r + 1][c] is None:
                    set_edge_v(r + 1, c, fill_val)
                if h_edges[r][c] is None:
                    set_edge_h(r, c, fill_val)
                if h_edges[r][c + 1] is None:
                    set_edge_h(r, c + 1, fill_val)

        if not prevent_subloops:
            break

        # Eliminate any unknown edge that would prematurely close a sub-loop.
        made_progress = False
        next_unknown_v: list[tuple[int, int]] = []
        for r, c in unknown_v:
            if v_edges[r][c] is not None:
                continue
            ra = find((r - 1) * cols + c)
            rb = find(r * cols + c)
            if ra == rb and comp_size[ra] < total_trace:
                set_edge_v(r, c, False)
                made_progress = True
            else:
                next_unknown_v.append((r, c))
        unknown_v = next_unknown_v

        next_unknown_h: list[tuple[int, int]] = []
        for r, c in unknown_h:
            if h_edges[r][c] is not None:
                continue
            ra = find(r * cols + (c - 1))
            rb = find(r * cols + c)
            if ra == rb and comp_size[ra] < total_trace:
                set_edge_h(r, c, False)
                made_progress = True
            else:
                next_unknown_h.append((r, c))
        unknown_h = next_unknown_h

        if not made_progress:
            break

    # Sum print times for all known and uniquely deduced trace tiles.
    total_time = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                continue
            up = v_edges[r][c]
            down = v_edges[r + 1][c]
            left = h_edges[r][c]
            right = h_edges[r][c + 1]
            if (
                up is not None
                and down is not None
                and left is not None
                and right is not None
            ):
                shape = EDGES_TO_SHAPE[(up, down, left, right)]
                pos_factor = 1 + r + 1000 * c
                total_time += BASE_TIME[shape] * pos_factor

    return total_time


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        circuit_board = [line.strip() for line in data]

    return _solve_grid(circuit_board, prevent_subloops=False)


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        circuit_board = [line.strip() for line in data]

    return _solve_grid(circuit_board, prevent_subloops=True)


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 1_853_455
    print("Day 9, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 2_663_193
    print("Day 9, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
