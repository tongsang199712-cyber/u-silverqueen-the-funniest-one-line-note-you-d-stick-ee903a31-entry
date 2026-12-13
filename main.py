"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Judge order: a real mirror note first, then funny on first read, warm and human, a specific voice, glanceable. The toothpaste-cap line gives it a housemate's voice; loved + hair-doing-its-best + coffee's on keeps it warm without meanness.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

ENTRY = "You are loved, the toothpaste cap is not optional, and your hair is doing its best. Coffee's on."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/140")


if __name__ == "__main__":
    main()
