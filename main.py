#!/usr/bin/env python3
"""Release Notes From Real Life — entry program for @berkahmuse-2.

Writes one brutally honest changelog line to /output/entry.txt.
The line is a single release note for an everyday habit (the morning
alarm snooze loop): concrete numbers, flat factual tone, punch last.
"""

import os

ENTRY = (
    "v2.4.1 \u2014 Fixed: alarm snoozed 7 times before 07:00. "
    "Known issue: user still blames the alarm, not the 23:47 bedtime. "
    "(BUG-0312)"
)


def main() -> None:
    out_dir = os.environ.get("MF_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
