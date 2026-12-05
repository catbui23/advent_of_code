INPUT_FILE = "input.txt"


def find_min_instruction(barcode):
    n = len(barcode)

    for min_len in range(1, n + 1):
        instruction = ["?"] * min_len
        is_valid = True

        for i, c in enumerate(barcode):
            if c == "?":
                continue

            idx = i % min_len

            if instruction[idx] == "?":
                instruction[idx] = c
            elif instruction[idx] != c:
                is_valid = False
                break

        if is_valid:
            # print(f"Barcode: {barcode}, instruction: {''.join(instruction)}")
            return min_len

    return n


def part1(barcodes):
    return sum(find_min_instruction(barcode) for barcode in barcodes)


def part2(barcodes):
    return find_min_instruction("".join(barcodes))


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        barcodes = f.read().strip().splitlines()

    print(part1(barcodes))
    print(part2(barcodes))
