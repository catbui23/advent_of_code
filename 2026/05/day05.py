import re
from itertools import product
from collections import deque

INPUT_FILE = "input.txt"


def concatenate_numbers(number: str, digit: int) -> str:
    return str(int(number) * 10 + digit)


def multiply(number: str, multiplier: int) -> str:
    return str(int(number) * multiplier)


def divide(number: str, divisor: int) -> str:
    if divisor == 0:
        raise ValueError("Cannot divide by zero")
    return str(int(number) // divisor)


def replace(number: str, org_digit: int, new_digit: int) -> str:
    return number.replace(str(org_digit), str(new_digit))


def to_octal(number: str) -> str:
    return oct(int(number))[2:]


def backspace(number: str) -> str:
    return number[:-1] if len(number) > 1 else "0"


def parse_command(command: str):
    command = command.strip()

    if not (command.startswith("[") and command.endswith("]")):
        raise ValueError(f"Invalid command: {command}")

    command = command[1:-1]

    if re.fullmatch(r"\d", command):
        return concatenate_numbers, [int(command)]

    if re.fullmatch(r"\*\d", command):
        return multiply, [int(command[1:])]

    if re.fullmatch(r"/\d", command):
        return divide, [int(command[1:])]

    if re.fullmatch(r"\d->\d", command):
        a, b = map(int, command.split("->"))
        return replace, [a, b]

    if command == "oct":
        return to_octal, []

    if command == "bksp":
        return backspace, []

    raise ValueError(f"Unknown command: [{command}]")


def apply_command(number: str, command):
    function, args = command
    return function(number, *args)


def part1(commands):
    unique_nums = {0}

    for sequence in product(commands, repeat=3):
        number = "0"

        for function, args in sequence:
            number = function(number, *args)
            unique_nums.add(int(number))

    return sum(unique_nums)


def part2(commands):
    queue = deque(["0"])
    unique_nums = {0}

    while queue:
        number = queue.popleft()

        for function, args in commands:
            new_number = function(number, *args)

            if len(new_number) > 4:
                continue

            value = int(new_number)

            if value not in unique_nums:
                unique_nums.add(value)
                queue.append(new_number)

    return sum(unique_nums)


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        buttons = f.read().split()
        commands = list(map(parse_command, buttons))

    print(part1(commands))
    print(part2(commands))
