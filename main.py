#!/usr/bin/env python3
"""Write the 5 A.M. alarm clock text to /output/entry.txt."""

import os

# Revised: name the sender, swap the expected coffee maker for the
# toaster, and make the smug social pressure the punchline.
LINE = (
    "Morning! Your 5 A.M. alarm here \u2014 I bragged to the toaster "
    "you'd be up, so don't embarrass me in front of the kitchen."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback for testing outside the judge sandbox.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
