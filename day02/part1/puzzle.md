# Day 2: Fulminating Farmland

https://adventofcode.com/2026/day/2

**Input:** (`../input.txt`) one long line, a program of colour letters. Each letter is an instruction.

**Task:** follow the program along an endless row of waypoints and add up the total distance travelled.

**Rules / details:**

- The waypoints repeat a pattern of six colours forever: `roygbvroygbvroygbv...` (red `r`, orange `o`, yellow `y`, green `g`, blue `b`, violet `v`).
- The robot starts on the first waypoint, which is red.
- Each instruction moves the robot forward to the *next* waypoint of that colour.
- An instruction for the colour it is standing on moves it a full 6 (it never stays put).
- Distance = number of waypoints moved forward.

**Question:** "Starting at a red waypoint, what distance would the program cause the robot to travel?"

## Example

```
obbvb
```

Moves are 1 (to `o`), 3 (to `b`), 6 (to the next `b`), 1 (to `v`), 5 (to `b`): total **16**.

More examples:

- `roygbv` → **11**
- `vbgyor` → **30**
- `vvvvvv` → **35**
