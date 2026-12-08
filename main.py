"""Write one sentence (max 280 characters) that would make a complete stranger smile, to /output/entry.txt.

Warmth with a turn at the end: the setup sounds like a small kindness, and the payoff reframes it."""

import os

LINE = "Excuse me — you dropped something back there: that frown you were wearing when you walked in, and I thought you might want it back, but you look better without it."

MAX_CHARS = 280


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
