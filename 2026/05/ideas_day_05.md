# Ideas for Advent of Code 2026 - Day 5

> Problem: [Day 5 - Advent of Code 2026](https://adventofcode.com/2026/day/5)

## Setup

To keep the code clean, I first need a function that converts each button command (a string) into the corresponding function and its arguments. I created `parse_command()` to do this. It returns the function that should be called and the arguments needed for that function. This way, I can prepare all the commands before using them in Part 1 and Part 2.

## Part 1

Since the maximum number of button presses is 3, I can use `product()` to generate all possible combinations of 3 button presses from the list of commands.

For each combination, I start with the number `"0"` and apply the commands one by one. After each button press, I add the resulting number to a set called `unique_nums`. Using a set helps me avoid storing the same number more than once. Finally, I return the sum of all unique numbers.

## Part 2

In Part 2, there is no longer a limit on the number of button presses.

To explore all possible results, I use a queue (`deque`) to keep track of the numbers that still need to be processed. For each number taken from the queue, I try every available command and get the resulting number. If the resulting number has more than 4 digits, I skip it. Otherwise, I check whether it is already in `unique_nums`. If it is not in the set, I add it to both `unique_nums` and the queue so that I can process it later. This way, I can explore all reachable numbers without adding the same number to the queue more than once. Finally, I return the sum of all unique numbers.
