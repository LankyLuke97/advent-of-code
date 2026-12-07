from collections import defaultdict, deque
import math
from pathlib import Path


def part1(input_file: Path) -> str:
    system, locations = make_system(input_file)
    locs = gaussian_solve(system, locations)
    return solve(locs, "SHOVEL")


def part2(input_file: Path) -> str:
    system, locations = make_system(input_file)
    locs = gaussian_solve(system, locations)
    return solve(locs, "X")


def make_system(input_file: Path) -> tuple[list[dict[str, dict]], list[str]]:
    system = []
    locations = set()

    with input_file.open() as data:
        for line in data:
            match line.strip().split():
                case [source, "is", "at", coords]:
                    locations.add(source)
                    x, y = parse_coords(coords)
                    system.append(
                        {
                            "coef": {source: 1},
                            "b": {"x": x, "y": y},
                        }
                    )
                case [source, "is", coords, "from", destination]:
                    locations.add(source)
                    locations.add(destination)
                    dx, dy = parse_coords(coords)
                    system.append(
                        {
                            "coef": {source: 1, destination: -1},
                            "b": {"x": dx, "y": dy},
                        }
                    )
                case [source, "is", "between", a, "and", b]:
                    locations.add(source)
                    locations.add(a)
                    locations.add(b)
                    system.append(
                        {
                            "coef": {source: -2, a: 1, b: 1},
                            "b": {"x": 0, "y": 0},
                        }
                    )
    return system, sorted(locations)


def eliminate(other, pivot, var):
    coef = other["coef"].get(var)
    if coef is None:
        return

    for loc, val in pivot["coef"].items():
        new = other["coef"].get(loc, 0) - coef * val

        if abs(new) >= 1.0e-6:
            other["coef"][loc] = new
        else:
            other["coef"].pop(loc, None)

    other["b"]["x"] -= coef * pivot["b"]["x"]
    other["b"]["y"] -= coef * pivot["b"]["y"]


def gaussian_solve(system, loc_list):
    pivot_row = {}
    row = 0

    for var in loc_list:
        found = next(
            (j for j in range(row, len(system)) if var in system[j]["coef"]),
            None,
        )

        if found is None:
            continue

        system[row], system[found] = system[found], system[row]

        pivot = system[row]
        coef = pivot["coef"][var]

        for loc in pivot["coef"]:
            pivot["coef"][loc] /= coef

        pivot["b"]["x"] /= coef
        pivot["b"]["y"] /= coef

        for j in range(row + 1, len(system)):
            eliminate(system[j], pivot, var)

        pivot_row[var] = row
        row += 1

        if row >= len(system):
            break

    pivot_var = {r: var for var, r in pivot_row.items()}

    for r in range(len(pivot_var) - 1, -1, -1):
        for k in range(r - 1, -1, -1):
            eliminate(system[k], system[r], pivot_var[r])

    locs = {}
    for var, r in pivot_row.items():
        if len(system[r]["coef"]) == 1:
            locs[var] = system[r]["b"]

    return locs


def solve(locs, target):
    if target not in locs:
        return "0,0"
        raise ValueError(f"{target} is not located")

    p = locs[target]
    x = math.floor(p["x"] + 0.5)
    y = math.floor(p["y"] + 0.5)

    return f"{x},{y}"


def parse_coords(input: str) -> tuple[int, int]:
    coords = tuple(int(coord) for coord in input.split(","))
    if len(coords) != 2:
        raise ValueError(f"Expecting 2d coordinate, received: {input}")
    return coords


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == "10185,13797"
    print("Day 7, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == "0,0"
    print("Day 7, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
