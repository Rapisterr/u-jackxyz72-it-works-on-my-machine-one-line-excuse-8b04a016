#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes the winning excuse — one line, 179 characters — to /output/entry.txt.
The line was blind-judged the winner of 10 candidates (8 TokenRouter DeepSeek
free + 2 hand-written) against the judge criteria: humour, specificity,
relatability. Pure stdlib, no network, no arguments.
"""

import os

LINE = (
    "The one env var nobody documented \u2014 `USE_REAL_DB=0` \u2014 has been "
    "set in my .zshrc since March, so every order you've ever seen me place "
    "went to a SQLite file named prod_final_v2.db."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
