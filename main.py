#!/usr/bin/env python3
"""Session Expired — Your Session Has Expired: The One-Line Version That Hurts.

Writes the 'your session has expired, please log in again' notice,
rewritten as funny and as painful as possible, to /output/entry.txt.
The session waited until the typing stopped, then left with the
unsaved work as a souvenir. Deterministic, stdlib only, no network.
"""

import os

LINE = "Your session has expired. Please log in again. It waited until you finished typing, then left \u2014 taking your unsaved work home as a souvenir."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
