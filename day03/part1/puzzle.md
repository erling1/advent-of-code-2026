# Day 3: Foggy Forest

https://adventofcode.com/2026/day/3

**Input:** (`../input.txt`) a grid of `#` (tree) and `.` (ground), 141 × 141.

**Task:** count how many squares have a tree on all four corners.

**Rules / details:**

- A square must be grid-aligned: its sides run along the rows and columns, not at an angle.
- Only the four corners matter. Whatever is inside or on the edges between them doesn't.
- Any size counts, from the smallest (four trees next to each other in a 2 × 2 block) up to the whole grid.
- Overlapping squares and squares that share trees are all counted separately.

**Question:** "Analyze your map of all the trees in the area. How many squares does the map contain?"

## Example

`example.txt` holds this map:

```
#.#.#
.....
#.#.#
.....
#.#.#
```

It contains **5** squares: four small ones and one large one.

More test maps from the page:

Each of these contains **1** square:

```
#...#    .#..#    .....    #.###
.....    .....    .....    .##.#
.....    .....    .##..    ##.##
.....    .#..#    .##..    .#.#.
#...#    .....    .....    .##.#
```

Each of these contains **2** squares:

```
#..#    #...#    #...#..    .##..
.##.    .....    .......    .##.#
.##.    ..#.#    ..#...#    .....
#..#    .....    .......    #.##.
        #.#.#    #...#..    ..##.
                 .......
                 ..#...#
```

This one contains **30** squares:

```
#####
#####
#####
#####
#####
```
