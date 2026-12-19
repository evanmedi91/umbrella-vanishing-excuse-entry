"""The excuse an umbrella gave for vanishing in the rain.

In the umbrella's own voice: wind seen coming, broken ribs remembered,
early retirement taken behind a taxi seat.
"""

import os

ENTRY = (
    "I didn't vanish in the rain; I saw the wind coming, remembered "
    "my broken ribs, and retired behind your taxi seat."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # Exactly one trailing newline, whatever ENTRY ends with.
        fh.write(ENTRY.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()
