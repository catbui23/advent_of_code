# Ideas for problem day 2

> Problem: [Day 2 - Advent of Code 2026](https://adventofcode.com/2026/day/2)

## Setup

The problem defines the pattern as "roygbv". We set up a few constants before implementing the algorithms:
- `PATTERN2POS`: a dictionary mapping each color to its position in the pattern.
- `PATTERN_LENGTH`: the length of pattern (to avoid **magic number**).

## Part 1

We follow the robot's program by iterating through the string. There are two cases:
1. The next position is after the current position in the pattern. We add the difference between these positions to the total distance.
2. The next position is before the current position based on pattern. The robot must move to the end of the pattern, which requires `PATTERN_LENGTH - cur_pos`. Then, it is back the the begining and moves to the next position, so we add the `next_pos` to the total distance.

## Part 2

Notice that the furthest position of each color is the same color because the robot must travel through the entire pattern to reach that same color again. In this case, we only need to multiply PATTERN_LENGTH by the number of occurrences of that color in the program.

The next color to consider is the one immediately before it in the pattern, since the robot must move to the end of pattern, then that color. For example, the furthest color from blue is green, which comes immediately before blue in the pattern.

However, the program may not have every color, so we still need `cur_pos` to keep track of the robot's current position. Therefore, whenever the robot needs to move to the next color, we calculate the travel distance in the same way as in Part 1: the robot must move to the end of the pattern and then wrap around to the next position.

Based on these observations, I came up with the following approach:
1. Use `Counter` from `collections` to count every position in the program.
1. Since the robot always starts at the red, we can initialize `dist` with value `PATTERN_LENGTH * pos_count[0]`, where 0 is the position of color red.
1. The furthest color from the red is violet whose position is 5, so we can initialize `next_pos` to 5.
1. Since we process the colors in reverse order, and red has already been handled during initialization, we can stop when `next_pos` reaches 0. Therefore, we use a loop to iterate over the values of `next_pos`.
1. Inside the loop, we calculate the distance needed to reach the next color. Since the robot must reach that color at least once before we can account for its remaining occurrences, we calculate the travel distance first and then multiply `PATTERN_LENGTH` by the number of remaining occurrences.
