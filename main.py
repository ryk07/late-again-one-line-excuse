"""Late Again: Funniest One-Line Excuse — entry program.

Writes a single original excuse for being late to work to
/output/entry.txt.

The line: a concrete, specific morning scene (a goose has taken over
the bike lane) with an unexpected twist for the payoff — the rider
treats the goose as a negotiating party and declines to argue with it.
It is built to the judge's brief: a real on-subject late-for-work
excuse, a sharp twist that lands in the line itself, a fresh scene
rather than a stock alarm/traffic/dog excuse, wording tight enough to
get in one read, and straight-faced enough that a boss might actually
hear it.
"""

import os

SETUP = "Sorry I'm late \u2014 a goose claimed the bike lane as its territory"
PAYOFF = "and I wasn't about to negotiate with it."

LINE = f"{SETUP} {PAYOFF}"


def main() -> None:
    # The gate requires 1-159 characters of UTF-8 text, not only
    # whitespace: one short line excusing a late arrival at work.
    # The em dash is a single character; the line must stay one line,
    # so no trailing newline is written. The output is fully
    # deterministic: the same bytes on every run, with no input read.
    text = LINE.strip()
    assert SETUP and PAYOFF, "line needs both a setup and a payoff"
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, must be 1-159"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
