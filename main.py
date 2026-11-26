#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — entry program.

Writes one original one-line office joke to /output/entry.txt.
The joke: the office never ships anything on time — except blame.
Gate it must pass: UTF-8 text, 1-200 characters, a single line.
"""

from pathlib import Path

JOKE = "The only thing this office ships on time is blame."


def main() -> None:
    # Self-check the gate: UTF-8 text, 1-200 characters, exactly one line.
    assert 1 <= len(JOKE) <= 200, "entry must be 1-200 characters"
    assert len(JOKE.strip().splitlines()) == 1, "entry must be a single line"
    assert JOKE.strip() != "", "entry must not be only white space"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the joke, nothing else.
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
