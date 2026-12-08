from pathlib import Path


def part1(input_file: Path) -> str:
    with input_file.open() as data:
        input = data.readlines()
    password = input[0].split(":")[1].strip()
    start = int(input[1].split(":")[1].strip())
    length = int(input[2].split(":")[1].strip())
    end = start + length

    n = 1
    while len(password) < end:
        password += password[n - 1 : 2 * n - 1][::-1]
        n += 1

    return password[start - 1 : end - 1]


def part2(input_file: Path) -> str:
    with input_file.open() as data:
        _input = data.readlines()
    password = _input[0].split(":")[1].strip()
    start = 100_000_000_000_000 + int(_input[1].split(":")[1].strip())
    length = int(_input[2].split(":")[1].strip())
    end = start + length

    n = 0
    target_length = len(password)
    while target_length < end:
        n += 1
        target_length += n

    solution = ""
    for i in range(length):
        index = start + i
        iterator = n
        current_length = target_length
        while index > len(password):
            index = iterator + current_length - index
            while index > len(password) and current_length - iterator >= index:
                current_length -= iterator
                iterator -= 1

        solution += password[index - 1]

    return solution


def run():
    root_dir = Path(__file__).absolute().parent
    assert part1(Path(root_dir, "test.txt")) == "dceacbed"
    print("Day 8, part 1", part1(Path(root_dir, "data.txt")))
    assert part2(Path(root_dir, "test.txt")) == "edebcaac"
    print("Day 8, part 2", part2(Path(root_dir, "data.txt")))


if __name__ == "__main__":
    run()
