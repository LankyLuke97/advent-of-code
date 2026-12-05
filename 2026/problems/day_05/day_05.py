from collections import deque
from functools import partial
from typing import Callable
from pathlib import Path


def part1(input_file: Path) -> int:
    with input_file.open() as data:
        buttons = parse_button_functions(data.readline())

    reachable_numbers = set()
    stack = deque([("0", 0)])

    while stack:
        current_digits, presses = stack.pop()
        reachable_numbers.add(int(current_digits))
        if presses == 3 or current_digits in reachable_numbers:
            continue
        for button in buttons:
            stack.append((button(current_digits), presses + 1))

    return sum(reachable_numbers)


def part2(input_file: Path) -> int:
    with input_file.open() as data:
        buttons = parse_button_functions(data.readline())

    reachable_numbers = set()
    stack = deque(["0"])

    while stack:
        current_digits = stack.pop()
        if len(current_digits) > 4 or current_digits in reachable_numbers:
            continue
        reachable_numbers.add(current_digits)
        for button in buttons:
            stack.append(button(current_digits))
    return sum(int(number) for number in reachable_numbers)


def parse_button_functions(input: str) -> list[Callable]:
    buttons = []
    for button in input.strip().split():
        if button == "[oct]":
            buttons.append(octal)
        elif button == "[bksp]":
            buttons.append(backspace)
        else:
            match list(button):
                case ["[", x, "]"]:
                    buttons.append(partial(append, append_digit=x))
                case ["[", "*", x, "]"]:
                    buttons.append(partial(multiply, factor=int(x)))
                case ["[", "/", x, "]"]:
                    buttons.append(partial(divide, factor=int(x)))
                case ["[", x, "-", ">", y, "]"]:
                    buttons.append(partial(replace, from_=x, to_=y))

    return buttons


def append(current_digits: str, append_digit: str) -> str:
    if current_digits == "0":
        return append_digit
    return current_digits + append_digit


def backspace(current_digits: str) -> str:
    if len(current_digits) == 1:
        return "0"
    return current_digits[:-1]


def divide(current_digits: str, factor: int) -> str:
    return str(int(current_digits) // factor)


def multiply(current_digits: str, factor: int) -> str:
    return str(int(current_digits) * factor)


def octal(current_digits: str) -> str:
    return oct(int(current_digits))[2:]


def replace(current_digits: str, from_: str, to_: str) -> str:
    return current_digits.replace(from_, to_)


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == 4_268
    print("Day 5, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == 35_332_647
    print("Day 5, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
