import math
from pathlib import Path


def process_answer(instructions: list[list[str | int]], acc: int) -> int:
    for instruction in instructions:
        match instruction:
            case [_, _, "acc", "+", x]:
                acc += x
            case [_, _, x, "-", "acc"]:
                acc = x - acc
            case [_, _, "acc", "+", x, _, _, ">", y]:
                acc = acc + x if acc > y else acc
            case [_, _, x, "-", "acc", _, _, ">", y]:
                acc = x - acc if acc > y else acc
            case [_, _, "acc", "+", x, _, _, "<", y]:
                acc = acc + x if acc < y else acc
            case [_, _, x, "-", "acc", _, _, "<", y]:
                acc = x - acc if acc < y else acc
            case _:
                raise ValueError("Unknown instruction", instruction)
    return acc


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        lines = data.readlines()
    instructions = []
    for line in lines:
        instruction = []
        for component in line.strip().split():
            try:
                instruction.append(int(component))
            except ValueError:
                instruction.append(component)
        instructions.append(instruction)
    return process_answer(instructions, 2026)


def intersect(
    a: tuple[int, int], b: tuple[int | float, int | float], /
) -> tuple[int, int] | None:
    low = max(a[0], b[0])
    high = min(a[1], b[1])

    if low <= high:
        return (int(low), int(high))

    return None


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    intervals.sort()
    merged = [intervals[0]]
    for low, high in intervals:
        if low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        lines = [line.strip().split() for line in data.readlines()]
        instructions = []
        for line in lines:
            instruction = []
            for component in line:
                try:
                    instruction.append(int(component))
                except ValueError:
                    instruction.append(component)
            instructions.append(instruction)

    search = [(2026, 2026)]

    for instruction in instructions[::-1]:
        next_search = []
        match instruction:
            case [_, _, "acc", "+", x]:
                next_search = [(low - x, high - x) for low, high in search]
            case [_, _, x, "-", "acc"]:
                next_search = [(x - high, x - low) for low, high in search]
            case [_, _, "acc", "+", x, _, _, ">", y]:
                for low, high in search:
                    if potential := intersect((low, high), (-math.inf, y)):
                        next_search.append(potential)
                    if potential := intersect((low - x, high - x), (y + 1, math.inf)):
                        next_search.append(potential)
            case [_, _, x, "-", "acc", _, _, ">", y]:
                for low, high in search:
                    if potential := intersect((low, high), (-math.inf, y)):
                        next_search.append(potential)
                    if potential := intersect((x - high, x - low), (y + 1, math.inf)):
                        next_search.append(potential)
            case [_, _, "acc", "+", x, _, _, "<", y]:
                for low, high in search:
                    if potential := intersect((low, high), (y, math.inf)):
                        next_search.append(potential)
                    if potential := intersect((low - x, high - x), (-math.inf, y - 1)):
                        next_search.append(potential)
            case [_, _, x, "-", "acc", _, _, "<", y]:
                for low, high in search:
                    if potential := intersect((low, high), (y, math.inf)):
                        next_search.append(potential)
                    if potential := intersect((x - high, x - low), (-math.inf, y - 1)):
                        next_search.append(potential)
            case _:
                raise ValueError("Unknown instruction", instruction)
        search = merge_intervals(next_search)
    return sum(high - low + 1 for low, high in search)


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 3_545
    print("Day 11, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 40
    print("Day 11, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
