#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt.

The rule targets the most expensive debugging trap: a bug that
fails only sometimes. It hands over a concrete, same-day move:
reset to clean state, replay the exact inputs, then bisect them
until the smallest failing case names the trigger.
"""

import os

RULE = (
    "If it fails only sometimes, it's state, not luck: "
    "reset to clean state first, replay the exact inputs, "
    "then halve them until the smallest failing case names the trigger."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
