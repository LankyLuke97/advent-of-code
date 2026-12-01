from functools import cache
from collections import Counter
from pathlib import Path


def part1(input_file: Path) -> int:
    ids = sorted_ids(input_file)
    return ids[0] * ids[1] * ids[2]


def part2(input_file: Path) -> int:
    ids = sorted_ids(input_file)
    return ids[-1] * ids[-2] * ids[-3]


@cache
def sorted_ids(input_file: Path) -> list[int]:
    with input_file.open() as data:
        ids = Counter(int(line.strip()) for line in data.readlines())
    return sorted(ids.keys(), key=lambda x: ids[x], reverse=True)


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 186_276
    print("Day 1, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 193_050
    print("Day 1, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
