# Day 4: Perilous Pier

https://adventofcode.com/2026/day/4

**Input:** (`../input.txt`) one barcode per line. A barcode is a string of colour letters (`r o y g b v`), where `?` marks a colour that can't be read.

**Task:** for each barcode, find the fewest instructions the printer needs to print it, and add them all up.

**Rules / details:**

- You give the printer a sequence of colour instructions. It repeats that sequence over and over until the barcode is the right length, and cuts off the rest.
  - For example, `rgb` printed to length 10 gives `rgbrgbrgbr`.
- The printed barcode must match every known colour in the right position.
- A `?` can be any colour.
- The cost of a barcode is the length of the instruction sequence. You always need at least 1 instruction, even if the whole barcode is `?`.
- Each barcode is printed on its own. Instructions can't be shared between barcodes.

**Question:** "Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?"

## Example

```
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
```

| Barcode | Fewest instructions | One way to do it | Prints |
|---|---|---|---|
| `rgbrgbrgbr` | 3 | `rgb` | `rgbrgbrgbr` |
| `?rv` | 2 | `vr` | `vrv` |
| `o??v???y` | 5 | `ovyvo` | `ovyvoovy` |
| `??bg?v??` | 4 | `bvbg` | `bvbgbvbg` |
| `??b?????` | 1 | `b` | `bbbbbbbb` |
| `???` | 1 | `r` (anything) | `rrr` |

Total: **16**.
