from collections import deque
from itertools import combinations
from typing import Any
from pathlib import Path

type Coordinate2D = tuple[int, int]
type RoomLabel = str
type RoomPlan = list[str]

DIRECTIONS = ((-1,0),(0,1),(1,0),(0,-1))

def parse_input(
    input_file: Path,
) -> tuple[dict[RoomLabel, RoomPlan], dict[RoomLabel, RoomPlan]]:
    mundane: dict[RoomLabel, RoomPlan] = {}
    recursive: dict[RoomLabel, RoomPlan] = {}

    with input_file.open() as file:
        for room in file.read().split("\n\n\n"):
            room_name, recursive_plan, mundane_plan = room.split("\n\n")
            room_label = room_name.strip()[-3]

            mundane[room_label] = [
                line.strip() for line in mundane_plan.split("\n") if line.strip()
            ]
            recursive[room_label] = [
                line.strip() for line in recursive_plan.split("\n") if line.strip()
            ]

    return mundane, recursive


def get_ports(plan: RoomPlan) -> list[Coordinate2D]:
    m, n = len(plan), len(plan[0])
    ports = [(0, i) for i, c in enumerate(plan[0]) if c == "."]
    ports.extend([(m - 1, i) for i, c in enumerate(plan[-1]) if c == "."])
    ports.extend([(i, 0) for i, c in enumerate(row[0] for row in plan) if c == "."])
    ports.extend(
        [(i, n - 1) for i, c in enumerate(row[-1] for row in plan) if c == "."]
    )
    return ports


def mundane_bfs(plan: RoomPlan) -> Any:
    ports = get_ports(plan)
    shortest_path_port_inner: dict[tuple[Coordinate2D, Coordinate2D], int] = {}
    distances = {}

    for source_port, destination_port in combinations(ports, 2):
        search = deque([(source_port, 0)]

def part1(input_file: Path) -> int:
    mundane_plans, recursive_plans = parse_input(input_file)

    return 0


def part2(input_file: Path) -> int:
    return 0


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 0
    print("Day 9, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 0
    print("Day 9, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
