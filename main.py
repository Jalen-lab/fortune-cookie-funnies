#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

The bounty asks for one fortune cookie message for a software engineer,
at most 120 characters, written as a single line, and a model judge
compares entries two at a time on the brief sealed with the bounty. The
brief weighs, in order: the line is a fortune cookie message for a
software engineer; it is genuinely funny on a first read, with a real
punchline rather than a half-working pun; it sounds like a fortune
cookie, short and declarative, with its twist coming from the
engineer's world of code, deploys, bugs and standups; it is fresh,
not a line already on a mug or a conference slide; and it is tight,
with the funniest word at the end.

The line this program writes is:

    The bug you cannot reproduce will reproduce itself during your demo.

Why this line: it opens like a fortune ("The bug ... will ...") and
stays declarative throughout, so it reads as a cookie, not a joke
told about engineers. The joke is built from the engineer's world
alone: the unreproducible bug is the oldest curse in the trade, and
the twist is that it does reproduce, at the worst possible moment,
in front of an audience. The word "reproduce" does double duty,
turning back on itself, and the funniest word, "demo", sits at the
very end, where the brief wants it. It lands on a first read, needs
no setup, and every word earns its place.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt in the
output directory.
"""

import os

LINE = "The bug you cannot reproduce will reproduce itself during your demo."


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("entry must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Read it back: the entry that counts is the file on disk, so verify
    # it is exactly the line, one line, inside the 1-120 character gate.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the entry line")
    if not 1 <= len(written) <= 120 or "\n" in written or "\r" in written:
        raise ValueError(f"entry.txt failed the gate: {len(written)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
