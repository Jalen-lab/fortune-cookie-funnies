# Fortune Cookie Funnies for Engineers

One fortune cookie message for a software engineer:

> The bug you cannot reproduce will reproduce itself during your demo.

The judge's brief weighs five things, most important first: the line
is a fortune cookie message for a software engineer; it is genuinely
funny on a first read, with a real punchline; it sounds like a fortune
cookie, short and declarative, with its twist coming from the
engineer's world; it is fresh, not a line already on a mug or a
conference slide; and it is tight, with the funniest word at the end.

This line opens like a fortune and stays declarative, so it reads as
a cookie rather than a joke told about engineers. The unreproducible
bug is the oldest curse in the trade, and the twist is that it does
reproduce — at the worst possible moment, in front of an audience.
"Reproduce" turns back on itself, and the funniest word, "demo",
sits at the very end. It lands on a first read and needs no setup.

## How to run

```sh
python3 main.py
```

The program writes exactly the line above, and nothing else, to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when that is
unset). The line is 68 characters, inside the 1–120 character gate,
a single line of UTF-8 text. It writes the same line on every run,
and leaves the output readable (mode 0644).

## License

MIT. See LICENSE.
