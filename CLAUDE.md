# Advent of Code 2026

Rust solutions, one cargo project per day: `day01` … `day12` (the 2026 event has 12 days).

## Never solve a puzzle without explicit permission

Do not write solution code, solution logic or hints unless the user explicitly asks you to solve that specific puzzle (part).

## Day folder layout

```
dayNN/
  input.txt          # shared by both parts
  part1/puzzle.md    # Part 1 summary
  part1/example.txt  # Part 1 example input
  part2/puzzle.md    # Part 2 summary, added once Part 2 is unlocked
  part2/example.txt  # Part 2 example input (a copy of Part 1's if the example is the same)
  src/main.rs
```

## Fetching puzzles and input

- The AoC session cookie is in Azure Key Vault `kv-erling-shared` as `aoc-session` (see the `secrets` skill). Fetch it straight into the `curl` command's environment and never print it.
  - Puzzle page: `https://adventofcode.com/2026/day/N` (shows Part 2 once Part 1 is solved)
  - Input: `https://adventofcode.com/2026/day/N/input`
- If the cookie has expired (you get a login page or HTTP 400), ask the user to copy a fresh `session` cookie from the browser and save it to the vault themselves.

## Puzzle summaries (applies to every day)

When fetching a puzzle, write `dayNN/partN/puzzle.md` as a short summary the user can read instead of the full story:

- Strip the story and flavour text. Keep only what is needed to solve the puzzle.
- Format:
  - `# Day N: <title>` (Part 2: `# Day N: <title> — Part 2`) and the puzzle URL
  - **Input:** what the input looks like (it is `../input.txt`)
  - **Task:** what to compute, in one or two plain sentences
  - **Rules / details:** bullet points with every rule, edge case and definition that matters
  - **Question:** the exact question sentence from the page
  - **Example:** the example input in a code block, and the expected answer with any explanation that helps
- Do not hint at how to solve it.
- Save the example input to `dayNN/partN/example.txt`.

## Puzzle input

- Each day's input goes in `dayNN/input.txt`, shared by both parts. It is git-ignored: AoC asks that inputs are not published.
