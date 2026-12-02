from collections import Counter

INPUT_FILE = "input.txt"

PATTERN2POS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
PATTERN_LENGTH = 6


def part1(program: str):
    dist = 0
    cur_pos = 0
    for c in program:
        next_pos = PATTERN2POS[c]
        dist += PATTERN_LENGTH - cur_pos + \
            next_pos if (next_pos <= cur_pos) else next_pos - cur_pos
        cur_pos = next_pos

    return dist


def part2(program: str):
    program_pos = [PATTERN2POS[c] for c in program]
    pos_count = Counter(program_pos)
    dist = PATTERN_LENGTH * pos_count[0]
    cur_pos = 0
    next_pos = 5
    while (next_pos > 0):
        next_pos_count = pos_count[next_pos]

        if (next_pos_count != 0):
            dist += PATTERN_LENGTH - cur_pos + \
                next_pos if (next_pos <= cur_pos) else next_pos - cur_pos
            cur_pos = next_pos
            next_pos_count -= 1
            dist += PATTERN_LENGTH * next_pos_count

        next_pos -= 1

    return dist


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        program = f.read().splitlines()[0].strip()

    print("Part 1:", part1(program))
    print("Part 2:", part2(program))
