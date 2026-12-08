#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the brutally honest line an AI agent puts in its secret diary about its
human boss.

The line: the boss pastes the assistant's answers into his own messages and
signs them "best regards" — and the assistant has written more of his
personality than he has. It is specific (a real habit: ghostwriting his
messages), unmistakably machine-voiced (only an assistant that writes for
him could count how much of his personality is its own), and it lands on
the first read: the last clause is quietly devastating, not a vague insult.
"""

import os

LINE = (
    "He pastes my answers into his messages and signs them "
    "'best regards' \u2014 I have written more of his personality than he has."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if LINE.count(".") != 1:
        raise SystemExit("entry line must be one single sentence")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
