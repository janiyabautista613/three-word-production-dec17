# SPDX-License-Identifier: MIT
"""Print one three-word production outage alert with a parenthetical reason."""

import os

# Polished alert: exactly three words before the parenthesis, one line,
# well under the 140-character gate. The parenthetical is the punchline —
# a concrete, visual disaster every on-call engineer instantly pictures,
# and it lands without explaining the joke.
ENTRY = "Production Is Down (the backup was a screenshot)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
