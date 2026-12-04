# Day 2: Fulminating Farmland — Part 2

https://adventofcode.com/2026/day/2

**Input:** (`../input.txt`) the same program as Part 1.

**Task:** rearrange the letters of the program so that every move is as long as possible, then find the total distance travelled.

**Rules / details:**

- Same track and movement rules as Part 1 (`roygbv` repeating, start on red, same colour = 6).
- You can't add or remove letters. You can only change their order.
- Before each move, the robot uses the remaining letter that gives the **longest** move from where it is standing.
- If that letter has run out, it uses the next-longest one, and so on.

**Question:** "Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?"

## Example

```
rybryb
```

Rearranged into `rrbbyy`:

| Robot on | Letters left | Options | Picks | Distance |
|---|---|---|---|---|
| red (start) | r r y y b b | r 6, y 2, b 4 | r | 6 |
| red | r y y b b | r 6, y 2, b 4 | r | 6 |
| red | y y b b | y 2, b 4 | b | 4 |
| blue | y y b | b 6, y 4 | b | 6 |
| blue | y y | y 4 | y | 4 |
| yellow | y | y 6 | y | 6 |

Total: **32**.

More examples:

- `vrvbvg` → rearranged into `rvvvbg`, total **33**
- `groovyyoyo` → **55**
- `roygbvroygbvroygbv` → **103**
