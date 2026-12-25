"""One Percent, One Last Line.

Writes a single dramatic, funny final line from a smartphone at 1 percent
battery to /output/entry.txt. The output is a fixed constant, so every run
produces byte-identical text.
"""

from pathlib import Path

LINE = "I'm not dying; at 1%, I'm finally enforcing your screen-time limit."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: UTF-8 text of 1 to 159 characters, not only whitespace.
    assert 1 <= len(LINE) <= 159
    assert LINE.strip() == LINE and "\n" not in LINE
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
