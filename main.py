"""The Office One-Liner Open entry.

Writes a single office joke to /output/entry.txt.
Stdlib only, deterministic, no network access.
"""

import os

LINE = (
    "I sent \"sounds good\" with a period in Slack and spent the next hour "
    "wondering if I've ever been that cold to anyone in person."
)

MAX_CHARS = 280


def validate_line(text):
    """Gate: one non-blank line, 1-280 characters, no line breaks."""
    if not text or text != text.strip():
        raise SystemExit("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry exceeds 280 characters")


def write_entry(text, out_dir):
    """Write the validated line to <out_dir>/entry.txt, no trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    validate_line(LINE)
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
