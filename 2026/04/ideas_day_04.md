# Ideas for Advent of Code 2026 - Day 4

> Problem: [Day 4 - Advent of Code 2026](https://adventofcode.com/2026/day/4)

## Part 1

**Observation:** Given an instruction length `n`, characters at positions `i`, `i + n`, `i + 2n`, and so on must either be `?` or have the same color.

To check this condition, we use a list called `instruction` with `n` elements, initially filled with `?` since `?` can represent any color. Each element stores the expected color for its corresponding position in the instruction.

As we iterate through the barcode, we use `i % n` to find the corresponding position in `instruction`:
- If the current character is `?`, we skip it.
- If the corresponding element in `instruction` is `?`, we update it with the current character.
- If the two characters are different, the current instruction length is invalid.

Therefore, we only need one loop to try increasing values of `n`. For each `n`, we check whether the characters satisfy the condition.

Finally, we repeat this process for each barcode, calculate the total instruction length, and return the result.

## Part 2

For Part 2, we can simply concatenate all barcodes into a single barcode and reuse the same approach.
