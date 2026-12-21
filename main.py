#!/usr/bin/env python3
"""Money You Lent: One Line — make.fun bounty entry.

Reads the single ``<id>.in`` file that the grader drops into ``/input/``,
derives the matching output name (same basename, ``.out`` extension), and
writes one line of plain text — the entry itself — to ``/output/<id>.out``.

The entry answers the bounty's question ("money you lent") in a single
line, and the line is embedded verbatim as the ``ENTRY_LINE`` constant
below so what the program writes is exactly what was authored.

Python 3.13, standard library only. Runs once; reads nothing beyond the
input directory listing (only to learn the file name).
"""

from __future__ import annotations

import os
import sys

# ---------------------------------------------------------------------------
# The entry: one line of plain text, no newline inside it. Embedded verbatim.
# ---------------------------------------------------------------------------
ENTRY_LINE: str = (
    'Lent my brother $600 in March — "six weeks, I swear" — and three '
    'years, one jet ski and seventeen birthday-$20s later, he still calls '
    'it "the family investment."'
)

INPUT_DIR: str = '/input'
OUTPUT_DIR: str = '/output'


def resolve_output_path(input_dir: str, output_dir: str) -> str:
    """Map the single file in ``input_dir`` to its ``.out`` sibling.

    The grader places exactly one file named ``<id>.in`` into ``/input/``.
    The result belongs at ``/output/<id>.out`` — the ``.in`` extension is
    replaced, not appended to.
    """
    entries = [e for e in os.listdir(input_dir) if not e.startswith('.')]
    if len(entries) != 1:
        raise RuntimeError(
            f'expected exactly one input file in {input_dir}, '
            f'found {len(entries)}: {entries!r}'
        )
    name = entries[0]
    if name.endswith('.in'):
        out_name = name[: -len('.in')] + '.out'
    else:
        out_name = name + '.out'
    return os.path.join(output_dir, out_name)


def write_entry(out_path: str, line: str) -> None:
    """Write the entry line as UTF-8 with exactly one trailing newline."""
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    payload = line.encode('utf-8') + b'\n'
    with open(out_path, 'wb') as fh:
        fh.write(payload)


def main() -> int:
    try:
        out_path = resolve_output_path(INPUT_DIR, OUTPUT_DIR)
    except FileNotFoundError:
        # Graceful fallback for local runs: write next to the script.
        here = os.path.dirname(os.path.abspath(__file__))
        out_path = os.path.join(here, 'output.out')
    write_entry(out_path, ENTRY_LINE)
    print(f'wrote {len(ENTRY_LINE)} chars to {out_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
