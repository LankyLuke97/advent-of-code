from collections import defaultdict, deque
from pathlib import Path


def part1(input_file: Path) -> str:
    indegrees = defaultdict(int)
    instructions = defaultdict(list)
    locations = {}
    pre_requisites = defaultdict(list)
    process = deque([])

    with input_file.open() as data:
        for line in data:
            match line.strip().split():
                case [node, _, "at", coords]:
                    instructions[node].append(("at", parse_coords(coords)))
                    process.append(node)
                case [node, _, offset, "from", reference]:
                    indegrees[node] += 1
                    pre_requisites[reference].append(node)
                    instructions[node].append(("from", reference, parse_coords(offset)))
                case [node, _, "between", reference_one, "and", reference_two]:
                    indegrees[node] += 2
                    pre_requisites[reference_one].append(node)
                    pre_requisites[reference_two].append(node)
                    instructions[node].append(("between", reference_one, reference_two))
                case _:
                    raise ValueError(f"Unknown instruction format: {line.strip()}")

    while process:
        node = process.popleft()
        if node in locations:
            continue
        for instruction in instructions[node]:
            match instruction:
                case ("at", (y, x)):
                    locations[node] = (y, x)
                case ("from", reference, (dy, dx)):
                    if reference not in locations:
                        continue
                    y, x = locations[reference]
                    locations[node] = (y + dy, x + dx)
                case ("between", reference_one, reference_two):
                    if reference_one not in locations or reference_two not in locations:
                        continue
                    y1, x1 = locations[reference_one]
                    y2, x2 = locations[reference_two]
                    locations[node] = ((y1 + y2) // 2, (x1 + x2) // 2)
                case _:
                    raise ValueError(f"Unknown instruction format: {instruction}")
            break
        for pre_requisite in pre_requisites[node]:
            indegrees[pre_requisite] -= 1
            if indegrees[pre_requisite] == 0:
                process.append(pre_requisite)

    shovel = locations["SHOVEL"]
    return f"{shovel[0]},{shovel[1]}"


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        pass
    return 0


def parse_coords(input: str) -> tuple[int, int]:
    coords = tuple(int(coord) for coord in input.split(","))
    if len(coords) != 2:
        raise ValueError(f"Expecting 2d coordinate, received: {input}")
    return coords


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == "10185,13797"
    print("Day 7, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 0
    print("Day 7, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
