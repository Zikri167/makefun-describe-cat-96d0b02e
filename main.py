#!/usr/bin/env python3
"""Writes a one-line cat description to the make.fun entry file."""

import os

ENTRY = (
    "My cat carries a single dried penne everywhere, drops it inside "
    "my shoes, and sits crying at the hallway rug if anyone moves it "
    "an inch from where she left it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
