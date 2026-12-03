from collections import Counter
from pathlib import Path


def part1(input_file: Path) -> int:
    trees = set()
    height = 0
    width = 0
    with input_file.open() as data:
        for y, line in enumerate(data):
            width = len(line)
            height += 1
            for x, cell in enumerate(line):
                if cell == "#":
                    trees.add((y, x))
    squares = 0
    for y, x in trees:
        for i in range(1, min(height - y, width - x)):
            squares += 1 * (
                (y + i, x) in trees and (y, x + i) in trees and (y + i, x + i) in trees
            )

    return squares


def part2(input_file: Path) -> int:
    trees = set()
    height = 0
    width = 0
    with input_file.open() as data:
        for y, line in enumerate(data):
            width = width or len(line.strip())
            height += 1
            for x, cell in enumerate(line):
                if cell == "#":
                    trees.add((y, x))
    squares = 0
    for x1, y1 in trees:
        for x2, y2 in trees:
            if x1 <= x2 and y1 < y2:
                diff2 = y2 - y1
                diff1 = x2 - x1
                squares += 1 * (
                    (x2 - diff2, y2 + diff1) in trees
                    and (
                        x1 - diff2,
                        y1 + diff1,
                    )
                    in trees
                )
    return squares


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 5
    print("Day 3, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test2.txt")) == 5
    print("Day 3, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
