[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/indriyanipamungkasstock-boop/makefun-csv-column-count-20261230/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/indriyanipamungkasstock-boop/makefun-csv-column-count-20261230/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

# CSV Column Count — brief scanner in Python

Entry for [First to pass: CSV column count](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) ($2, first to pass).

For each line of the input file, `main.py` writes how many CSV fields the
line holds, following the brief's scanner to the letter:

- A line ends at an LF and nowhere else (no `splitlines`: VT, FF, U+0085,
  U+2028 and U+2029 are ordinary characters inside a line).
- Only comma (U+002C) and double-quote (U+0022) mean anything. Backslashes
  escape nothing; single quotes, semicolons, tabs and look-alike commas or
  quotes from other scripts are ordinary characters.
- A double-quote toggles the in-quotes flag, except a double-quote
  immediately followed by another double-quote while inside quotes, which
  consumes both as one literal quote and leaves the flag on. A comma while
  the flag is off ends the current field. The flag resets on every line;
  an unclosed quote stays on to the end of its line.
- An empty line has one field; a line of commas alone has one field more
  than it has commas.

The program reads the single file in `/input` (or `$MAKEFUN_INPUT_DIR`)
and writes one plain decimal count per line, in order, to the matching
`.out` file in `/output` (or `$MAKEFUN_OUTPUT_DIR`).

It works on raw bytes and counts with C-speed `bytes.count` /
`bytes.find`, looping in Python only over a line's quote positions, so a
12,000,000-byte file with 500,000 lines and 1,000,000-byte lines stays
far inside the time caps (0.34 s on the 12 MB practice file, 0.99 s on
the 500,000-line file, on this machine). All five public examples pass
byte-for-byte against the kit's reference outputs.

## Run

```sh
python3 -P -s main.py
```
