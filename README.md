# Advent of Code 2026

Puzzle drawings: [Excalidraw presentation](https://app.excalidraw.com/s/30je1wOlVQw/4YoLnZR8BiQ), with one slide per puzzle part.

## Cheat sheet

Tricks learned along the way, by day.

### Day 2: wrap around with modulo

- To treat a short list as if it repeats forever, use `% len(list)` on the index. Then you never need to build the endless list.
- Distance forward from `a` to `b` in a cycle of length `n` is `(index(b) - index(a)) % n`. The order matters: target minus current. The other way round counts backwards.
- `%` in Python always gives a result from `0` to `n - 1`, even when the difference is negative: `-1 % 6 == 5`.
- Same position gives `0`. If the puzzle says "the *next* one", that case has to be a full lap (`n`).
