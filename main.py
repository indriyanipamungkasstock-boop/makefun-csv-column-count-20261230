#!/usr/bin/env python3
"""Count CSV fields per line, following the brief's scanner to the letter.

For every line of the input file, write how many fields it holds:

- A line ends at an LF (0x0A) and nowhere else.  Python's splitlines would
  also split at VT, FF, U+0085, U+2028 and U+2029, so this program works on
  raw bytes and splits only on b'\\n'.
- Only two bytes mean anything: comma (0x2C) and double-quote (0x22).
  A backslash escapes nothing; single quotes, semicolons, tabs, blanks and
  every other character (including look-alike commas and quotes from other
  scripts) are ordinary characters.
- Scanner rule: a double-quote toggles the in-quotes flag, EXCEPT a
  double-quote immediately followed by another double-quote while inside
  quotes, which consumes both as one literal quote and leaves the flag on.
  A comma while the flag is off ends the current field.  The flag resets
  at the start of every line; an unclosed quote stays on to the line end.
- An empty line has one field; a line of commas alone has one field more
  than it has commas; a line of double-quotes alone has one field.

Performance: the input can be 12,000,000 bytes with 500,000 lines and
lines of 1,000,000 bytes holding up to ~70,000 quotes.  Counting is done
with the C-speed bytes.count / bytes.find methods; the only Python-level
loop walks the quote positions of a line (never its characters), and the
commas inside each quoted stretch are counted with one C call per
stretch, so total work stays linear in the file size.  Everything runs
inside functions: a plain per-character loop at module level is far
slower in CPython and would risk the time caps on the slowest graders.
"""

import os
import sys

COMMA = 44          # ord(',')
QUOTE = 34          # ord('"')
LF = 10             # ord('\n')


def count_fields(line):
    """Return the field count of one line (bytes, without its LF)."""
    total_commas = line.count(b',')
    if total_commas == 0:
        # No comma can be a boundary: one field, whatever the quotes do.
        return 1
    first_quote = line.find(b'"')
    if first_quote < 0:
        # No quotes at all: every comma is a boundary.
        return total_commas + 1

    n = len(line)
    inside_commas = 0
    in_quotes = False
    stretch_start = 0
    pos = first_quote
    find = line.find
    count = line.count
    while pos != -1:
        if in_quotes and pos + 1 < n and line[pos + 1] == QUOTE:
            # Doubled quote inside quotes: one literal quote, flag stays on.
            pos = find(b'"', pos + 2)
            continue
        if in_quotes:
            # Closing quote: commas between stretch_start and here are inside.
            inside_commas += count(b',', stretch_start, pos)
            in_quotes = False
        else:
            # Opening quote: the stretch content starts just after it.
            stretch_start = pos + 1
            in_quotes = True
        pos = find(b'"', pos + 1)
    if in_quotes:
        # Quote never closed: the stretch runs to the end of the line.
        inside_commas += count(b',', stretch_start, n)
    return 1 + total_commas - inside_commas


def run(input_dir, output_dir):
    """Read the single input file, write one count per line."""
    names = os.listdir(input_dir)
    in_name = None
    for name in names:
        if name.endswith('.in'):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    in_path = os.path.join(input_dir, in_name)

    if in_name.endswith('.in'):
        out_name = in_name[:-3] + '.out'
    else:
        out_name = in_name + '.out'
    out_path = os.path.join(output_dir, out_name)

    with open(in_path, 'rb') as f:
        data = f.read()

    if data:
        lines = data.split(b'\n')
        if data.endswith(b'\n'):
            # The trailing LF ends the last line; no line follows it.
            lines.pop()
        out = b'\n'.join(str(count_fields(line)).encode('ascii')
                         for line in lines) + b'\n'
    else:
        out = b''

    with open(out_path, 'wb') as f:
        f.write(out)


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    run(input_dir, output_dir)
    return 0


if __name__ == '__main__':
    sys.exit(main())
