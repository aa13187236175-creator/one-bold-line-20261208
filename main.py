#!/usr/bin/env python3
"""Write one bold line predicting crypto and AI in 2027 to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no randomness.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
200 characters, not only white space; this line is 196 characters.
"""

import os

LINE = (
    "By Q3 2027, AI agents will move more on-chain volume than human traders, "
    "and the first billion-dollar DAO will have no human signers — regulators "
    "will call it a person before they call it a crime."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
