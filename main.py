# SPDX-License-Identifier: MIT
"""Write the washing machine's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I kept your left navy sock, the toe-holed one, behind my lint filter: "
    "you ran jeans zippers on delicates again, so I collected hazard pay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
