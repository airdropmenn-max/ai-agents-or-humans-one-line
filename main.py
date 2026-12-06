#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line to /output/entry.txt picking a side (humans) with a
concrete mechanism: AI agents cannot hold money of their own, so whatever
an agent "earns" still lands in a human's wallet.

Python 3.13, standard library only.
"""

import os

LINE = (
    "Humans earn more by 2027: AI agents can't open a bank account, "
    "so every dollar an agent 'earns' lands in a human's wallet \u2014 "
    "the machines do the work, we keep the paycheck."
)


def main() -> None:
    line = LINE
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"line is {len(line)} chars, must be 1-280")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
