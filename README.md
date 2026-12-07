## Advent of Code 2026

### Summary of Puzzles

#### Day01 (python)

- **Part 1:** Multiply three most occurring IDs from a list of IDs
- **Part 2:** Multiply three least occurring IDs from the same list
  - _Approach:_ Used pandas `sort_values()` and `value_counts()`

#### Day02 (python)

- **Part 1:** Total distance travelled by robot following the input program to traverse `roygbv...` waypoints
  - _Approach:_ Defined a hashmap from `roygbv` to integers, and summed modulo 6 of distance travelled at each step
- **Part 2:** To reaarange/sort the waypoints in program and calculate the total distance travelled now
  - _Approach:_ Assumed all characters in program to be `r` and then subtracted the transitions (change of color)

#### Day03 (python)

- **Part 1:** To find total number of squares formed by trees (`#`) in the given forest
  - _Approach:_ Iterated over all rows, and then `.find()` tree in each row, and then find another tree in the same row, and check for corresponding tree3 and tree4 in lower rows
- **Part 2:** To find total number of squares (including rotated) in the same forest
  - _Approach:_ Did the same as part1 but added new restrictions to check for 2nd tree and corresponding tree3 and tree4

#### Day04 (python)

- **Part 1:** To find the minimum number of instructions to print each barcode (per line) given in the input
  - _Approach:_ Note all the indices of all the colors known, and check from no. of unique colors to length of the stripped barcode (stripped '?') and analyse the moduli. If all distinct colors have different moduli, then that is the min. no. of instructions required.
- **Part 2:** To find the minimum number of instructions to print the whole barcode given in the input (consider all lines as one single barcode)
  - _Approach:_ Same as part 1, just by merging all the lines
