#!/usr/bin/env python3
"""Write the microwave's best excuse to /output/entry.txt.

One line, first-person microwave voice: a heating-log confession where
the numbers condemn the appliance and the final clause absolves it.
"""

import os

ENTRY = "My heating log says 150 seconds at 900W, 0W to your food and a 68°C plate, yet somehow my morale is excellent."


def main() -> None:
    # Gate self-check: entry must be 1-280 UTF-8 characters, not only whitespace.
    if not ENTRY.strip():
        raise SystemExit("entry is empty or only whitespace")
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry length {len(ENTRY)} out of range 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
