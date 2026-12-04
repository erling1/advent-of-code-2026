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

## Excalidraw drawings (applies to every puzzle part)

Every puzzle part also gets a slide in one Excalidraw+ presentation, the scene **Advent of Code 2026**: https://app.excalidraw.com/s/30je1wOlVQw/4YoLnZR8BiQ (scene id `4YoLnZR8BiQ`, collection Main).

- When you fetch a puzzle part, add one slide for it at the end of the deck, named `Day N · Part P: <title>`, so the slides stay in day and part order.
- The slide holds a drawing of the task plus a short explanation: the title, a one-line task, a drawing of the example (grid, track, rows of colour cells, bars, and so on), a rules box and the example answer.
- Keep the look of the existing slides: 854 × 480, title in Lilita One, colour letters drawn in their own colour.
- Same rule as the summaries: show the task and the example, never a hint at how to solve it.
- Keep the link above and in `README.md` up to date if the scene ever moves.

## Puzzle input

- Each day's input goes in `dayNN/input.txt`, shared by both parts. It is git-ignored: AoC asks that inputs are not published.
