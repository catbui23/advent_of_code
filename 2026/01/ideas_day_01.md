# Ideas for day 1

> Link page: [Day 1 - Advent of Code 2026](https://adventofcode.com/2026/day/1)

Since the problem requires us to identify IDs based on their frequency, I decided to take advantage of `Counter` from `collections` in Python to count the occurrence of each ID.

First, I use `Counter(data)` to count how many times each ID appears in the input. Then, I call `most_common()` method, which returns the IDs and their frequencies in descending order. By extracting the IDs from the returned pairs, I obtain a list of unique IDs sorted by frequency.

With this sorted list, I can solve both parts using simple indexing:
- **Part 1**: Multiply the first three elements, which correspond to the three most frequent IDs.
- **Part 2**: Multiply the last three elements, which correspond to the three least frequent IDs.