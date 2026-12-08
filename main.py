#!/usr/bin/env python3
"""Write the 2027 prediction: the first billion-dollar DAO passes a proposal no human reads.

One sharp line that commits to a concrete outcome where crypto and AI
compound: an agent, not a fund, becomes the biggest market-maker
on-chain. The entry is assembled from short fragments and checked
against the sealed scorer's gate before anything is written, so a bad
build fails loudly here instead of silently scoring zero.

Gate: /output/entry.txt must hold UTF-8 text of 1 to 200 characters
that is not only white space. This entry is 195 characters.
"""

import os
import sys

# Short fragments, one idea each, joined into the single entry line.
FRAGMENTS = [
    "In 2027 the biggest market-maker on-chain won’t be a fund, it’ll be ",
    "an agent — and the first billion-dollar DAO will pass a proposal no ",
    "human ever read, passed by wallets no human controls."
]

LIMIT = 200


def build_entry() -> str:
    """Join the fragments into the final entry text."""
    return " ".join(part.strip() for part in FRAGMENTS)


def check_entry(text: str) -> None:
    """Fail loudly if the text would not pass the sealed gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")


def write_entry(text: str, out_dir: str) -> str:
    """Write text to entry.txt inside out_dir and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    try:
        text = build_entry()
        check_entry(text)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
