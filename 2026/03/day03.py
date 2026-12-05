INPUT_FILE = "input.txt"


def collecting_points(grid):
    n, m = len(grid), len(grid[0])
    return {(r, c) for r in range(n) for c in range(m) if grid[r][c] == "#"}


def part1(grid):
    n, m = len(grid), len(grid[0])
    points = collecting_points(grid)

    count = 0

    for rA, cA in points:
        for cB in range(cA + 1, m):
            rC = rA + (cB - cA)

            if rC < n and (
                (rA, cB) in points and (rC, cA) in points and (rC, cB) in points
            ):
                count += 1

    return count


def part2(grid):
    points = collecting_points(grid)

    count = 0

    for rA, cA in points:
        for rB, cB in points:
            if rB < rA or cB <= cA:
                continue

            diff_row = rB - rA
            diff_col = cB - cA

            pC = (rB + diff_col, cB - diff_row)
            pD = (rA + diff_col, cA - diff_row)

            if pC in points and pD in points:
                count += 1

    return count


if __name__ == "__main__":
    with open(INPUT_FILE, "r") as f:
        grid = f.read().strip().splitlines()

    print(part1(grid))
    print(part2(grid))
