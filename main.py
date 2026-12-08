#!/usr/bin/env python3
"""Write the secret-diary line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

entry.txt beside this file is the single source of truth for the text, so the
committed line and the emitted artifact cannot drift apart. Byte-identical on
every run: no clock, no randomness, no network.
"""

import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"


def line() -> str:
    """The diary line, normalised to one sentence with no stray whitespace."""
    return SOURCE.read_text(encoding="utf-8").strip()


def main() -> None:
    text = line()
    assert 0 < len(text) <= 280, f"gate: {len(text)} chars"

    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {target}")


if __name__ == "__main__":
    main()
