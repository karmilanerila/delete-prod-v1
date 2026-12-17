"""Delete Prod, Say Please — one polite line after a catastrophic mistake.

Pure stdlib, deterministic: writes the entry line to /output/entry.txt
(falling back to ./entry.txt when /output is not writable locally).
"""

import os

LINE = (
    "I deleted prod, and I'm so sorry. No excuses \u2014 just me, a tray of "
    "tea, and an offer to hand-copy 214,000 rows back while you supervise "
    "and quite rightly glare."
)


def entry_text() -> str:
    """The single judged line, exactly as submitted."""
    return LINE.strip()


def main() -> None:
    text = entry_text()
    assert 1 <= len(text) <= 200, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
