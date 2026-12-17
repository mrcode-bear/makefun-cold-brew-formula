"""Cold Brew Concentrate Formula: full recipe in one line, max 180 chars.

Revision: verified locally at 152 chars; all five recipe elements present.
"""

import os

RECIPE = (
    "100g coarse-ground coffee + 1L cold filtered water, steep 16h at "
    "room temp, strain twice; dilute 1:1 over ice. Secret: a pinch of "
    "salt kills bitterness."
)

assert len(RECIPE) <= 180, len(RECIPE)
assert "\n" not in RECIPE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
