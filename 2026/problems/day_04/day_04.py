from itertools import cycle
from collections import Counter
from pathlib import Path


def part1(input_file: Path) -> int:
    instructions = 0

    def brute_force(barcode: str, instructions: str = "") -> int:
        for i, c in enumerate(cycle(instructions)):
            if i == len(barcode):
                return len(instructions)
            if barcode[i] != "?" and barcode[i] != c:
                break
        if len(instructions) >= len(barcode):
            return 1_000
        next_index = len(instructions)
        if barcode[next_index] == "?":
            return min(brute_force(barcode, instructions + c) for c in "roygbv")
        else:
            return brute_force(barcode, instructions + barcode[next_index])

    with input_file.open() as data:
        for line in data:
            barcode = line.strip()
            instructions += brute_force(barcode)

    return instructions


def part2(input_file: Path) -> int:
    instructions = 0
    return instructions


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 16
    print("Day 4, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 0
    print("Day 4, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
