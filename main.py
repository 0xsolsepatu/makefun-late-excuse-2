"""Funniest One-Line Excuse for Being Late.

Writes a single excuse for being late to /output/entry.txt.

The line: a traffic excuse turned inside out. The listener expects the
usual jam, then the jam turns out to be a funeral procession -- for the
speaker's own punctuality. It is an excuse (stuck behind a procession),
it is unexpected (no traffic, alarm or cat anywhere in it), it is tight
at 63 characters with no explanation, and it is built to be retold:
one image, one twist, done.
"""

from pathlib import Path

LINE = "I got stuck behind a funeral procession for my own punctuality."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Competition gate: entry.txt must be UTF-8 text of 1 to 200 chars,
    # not only white space, and a single line.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry is {len(LINE)} chars, outside the 1-200 gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be one non-blank line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
