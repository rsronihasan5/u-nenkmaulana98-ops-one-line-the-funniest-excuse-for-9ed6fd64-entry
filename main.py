#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt.

Standard library only, no network, no input. Deterministic.
Gate: UTF-8 text, 1-200 characters, one line, not only whitespace.
"""
import os
import sys

LINE = (
    "Sorry I'm late \u2014 a goose stole my left shoe at the bus stop, "
    "and negotiations took 40 minutes and my sandwich."
)


def validate(text):
    if not (1 <= len(text) <= 200):
        raise ValueError(f"length {len(text)} outside 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # raises if not encodable


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents, never the output directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, out_path)
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("written entry differs from intended line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
