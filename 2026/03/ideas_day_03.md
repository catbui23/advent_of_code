# Ideas for Advent of Code 2026 - Day 3

> Problem: [Day 3 - Advent of Code 2026](https://adventofcode.com/2026/day/3)

## Definitions

To make the explanation easier, let's label the four corners of a square as A, B, C, and D, starting from the top-left corner and going clockwise.

For example, in Part 1, the square looks like this:

```text
..........
..A....B..
..........
..........
..........
..D....C..
..........
```

In Part 2, the square can also be rotated:

```text
.......
..A....
.....B.
.......
.D.....
....C..
.......
```

Each point has a row and column coordinate:

- `A(rA, cA)`
- `B(rB, cB)`
- `C(rC, cC)`
- `D(rD, cD)`

## Part 1

In Part 1, all squares have horizontal and vertical sides.

We can start by finding two points, A and B, on the same row. The distance between their columns tells us the length of the square's side `side_len`.

Since we know the side length, we can determine where the other two corners should be:

- C is directly below B, by `side_len` rows.
- D is directly below A, by `side_len` rows.

We then check whether both expected positions contain a `#`. If they do, we have found a valid square. This means we only need to find two corners first and calculate the positions of the remaining two.

## Part 2

In Part 2, squares can be rotated, so their sides are no longer necessarily horizontal or vertical. We can still start with two points, A and B, but now they can be on different rows.

To avoid checking the same square multiple times, we always choose A as the upper-left point and B as the point to its right. In other words:

- `rB >= rA`
- `cB > cA`

Next, we calculate how far apart A and B are in both directions:

- `diff_row = rB - rA`
- `diff_col = cB - cA`

These two differences tell us how the square is tilted.

To find the remaining corners, we can use the same two distances, but move in a different direction:

- Starting from B, move down by `diff_col` rows and left by `diff_row` columns to find C.
- Starting from A, make the same move to find D.

Therefore, their expected coordinates are:

- `C(rB + diff_col, cB - diff_row)`
- `D(rA + diff_col, cA - diff_row)`

Finally, we check whether both positions contain a `#`. If they do, all four corners are present, and we have found a valid square.

## Additional Notes

Both parts need to work with the positions of all `#` characters in the grid.

To avoid repeatedly accessing the grid, we collect all these positions into a set before checking for squares. This also makes it easier to check whether an expected corner exists: we simply check whether its coordinates are in the set.