#!/usr/bin/env python3
"""The Robots Moved In — one single-line joke about robots quietly taking
over everyday life. Writes the joke to /output/entry.txt. Deterministic:
no input, no network, same bytes on every run.
"""

import os

LINE = (
    "The vacuum has started leaving passive-aggressive notes about the crumbs, "
    "and the kettle now sighs before it boils \u2014 the robots are not taking "
    "over, they are just disappointed in us."
)


def main() -> None:
    # The sealed scorer accepts 1 to 240 characters; guard the line at runtime.
    assert 1 <= len(LINE) <= 240, "entry line must be 1-240 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
