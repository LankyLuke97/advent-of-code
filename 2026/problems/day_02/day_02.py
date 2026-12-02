from pathlib import Path


def part1(input_file: Path) -> int:
    current_position = 0
    dist = 0
    instructions = ""
    locations = "roygbv"
    with input_file.open() as data:
        instructions = data.readline().strip()
    for instruction in instructions:
        next_position = locations.index(instruction)
        steps = (next_position - current_position) % 6
        dist += steps if steps else 6
        current_position = next_position
    return dist


def part2(input_file: Path) -> int:
    return 0


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 16
    print("Day 2, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 0
    print("Day 2, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
