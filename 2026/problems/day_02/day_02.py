from collections import Counter
from pathlib import Path


def part1(input_file: Path) -> int:
    current_position = 0
    dist = 0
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
    with input_file.open() as data:
        instructions = data.readline().strip()
    frequency = Counter(instructions)
    dist = 0
    prev = "r"
    instructions = "roygbv"
    for instruction in "rvbgyo":
        if instruction == "r":
            dist += 6 * frequency[instruction]
        else:
            dist += 6 * (frequency[instruction] - 1)
            dist += (instructions.index(instruction) - instructions.index(prev)) % 6
            prev = instruction

    return dist


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 16
    print("Day 2, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test2.txt")) == 103
    print("Day 2, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
