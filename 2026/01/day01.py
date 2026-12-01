from collections import Counter

INPUT_FILE = "input.txt"

def sort_by_frequency(data):
    counts = Counter(data)
    sorted_unique = [n for n, _ in counts.most_common()]
    return sorted_unique

def part1(sorted_unique):
    return sorted_unique[0] * sorted_unique[1] * sorted_unique[2]  # Return the three most common elements


def part2(sorted_unique):
    return sorted_unique[-1] * sorted_unique[-2] * sorted_unique[-3]  # Return the three least common elements

if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        data = f.read().strip().splitlines()
        data = [int(x) for x in data]  # Convert input data to integers
        data = sort_by_frequency(data)
    
    print(part1(data))
    print(part2(data))