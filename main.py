#!/usr/bin/env python3
"""Write the funniest one-line sticky note entry."""

import os

NOTE = "You are loved, the toothpaste cap is not optional, and your hair is doing its best. Coffee's on."


def main():
    assert len(NOTE) <= 140, f"note is {len(NOTE)} chars, over the 140 limit"
    assert "\n" not in NOTE, "note must be a single line"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    print(NOTE)
    print(f"({len(NOTE)}/140 characters) -> {output_path}")


if __name__ == "__main__":
    main()
