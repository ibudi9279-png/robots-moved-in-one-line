#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-240
characters, not only whitespace. This program writes exactly one line.
"""
import os
import sys

JOKE = ("My smart doorbell has started vetting my visitors and told "
        "my mother-in-law I'm 'not emotionally available on Tuesdays.'")


MAX_CHARS = 240  # sealed scorer: entry.txt must be 1-240 chars, not blank


def gate_check(text: str) -> None:
    """Refuse to write a line the sealed scorer would reject as invalid."""
    if not text.strip():
        raise SystemExit("gate: joke is blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"gate: joke is {len(text)} chars, over {MAX_CHARS}")
    if text.count("\n") > 1 or (text.count("\n") == 1 and not text.endswith("\n")):
        raise SystemExit("gate: joke must be a single line")


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--self-test"]:
        gate_check(JOKE + "\n")
        print(f"self-test ok: {len(JOKE)} chars, single line")
        return 0
    if argv:
        raise SystemExit(f"usage: {sys.argv[0]} [--self-test]")
    gate_check(JOKE + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
