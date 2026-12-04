from itertools import cycle
from collections import Counter
from pathlib import Path


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        return sum(calculate_min_instructions(barcode=line.strip()) for line in data)


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        return calculate_min_instructions(
            barcode="".join(line.strip() for line in data)
        )


def calculate_min_instructions(barcode: str) -> int:
    n = len(barcode)

    for i in range(1, n + 1):
        instructions = list(barcode[:i])

        for j in range(i, n):
            k = j % i
            char = barcode[j]

            if char == "?":
                continue

            if instructions[k] == "?":
                instructions[k] = char
            elif instructions[k] != char:
                break
        else:
            return i

    return n


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 16
    print("Day 4, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test2.txt")) == 16
    print("Day 4, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
