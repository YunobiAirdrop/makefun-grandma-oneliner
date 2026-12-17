#!/usr/bin/env python3
"""Grandma's one-liner: one deterministic line to /output/entry.txt."""

import os

# Grandma reports, she does not explain: three mints, one priest, and a
# blessing bestowed on an organ that was only breathing.
LINE = (
    "Darling, Father Mike ate 3 of your 'mints' at bingo "
    "and just blessed the organ because it's breathing."
)

MAX_CHARS = 120


def render() -> str:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, cap {MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("one-liner must be one line")
    if "Father Mike" not in LINE or "3 of your" not in LINE:
        raise ValueError("the named victim and mint count must survive")
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
