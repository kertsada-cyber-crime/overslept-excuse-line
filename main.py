"""The Funniest Excuse You Overslept With.

Writes a single original one-line excuse for oversleeping to
/output/entry.txt (gate: UTF-8 text, 1-120 characters, not only whitespace).
"""

import os

ENTRY = "My alarm rang, but my dreams filed for overtime and kept me clocked in until noon."
# 82 characters: setup (alarm rang) -> twist (dreams filed for overtime) -> punch (clocked in until noon).


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
