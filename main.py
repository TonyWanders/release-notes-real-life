"""Release Notes From Real Life: one brutally honest changelog line.

Writes the entry to /output/entry.txt (or to the path given as the first
argument, or $OUTPUT_PATH). Deterministic: no network, no clock, no
randomness. The entry is 126 characters, inside the 1 to 160 gate.
"""

import os
import sys

ENTRY = (
    "v0.0.2: Gym membership auto-renewed for month 14. "
    "Visits to date: 3. "
    "Bug #GYM-01 closed as wontfix. "
    "Cost per visit: $41.67."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
