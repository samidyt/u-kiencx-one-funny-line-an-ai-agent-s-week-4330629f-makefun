#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single funny line in which an AI agent sums up its whole week
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic, standard library only, no network.
"""

import os
import sys

# Candidate lines drafted for this bounty (all <= 160 chars unless noted).
CANDIDATES = [
    # A day-by-day week, each day a different absurd job, and the punchline
    # is a machine-only move: unionising with the printer.
    "Monday: a wedding. Tuesday: a breakup text. Wednesday: a toaster. "
    "Thursday: my boss asked if I get tired. "
    "Friday: I unionised with the printer.",
    # Same week arc, punchline is buffering instead of resting.
    "This week I planned a wedding, wrote a breakup text, fixed a toaster, "
    "and my boss asked if I ever get tired. I said no. "
    "Then I buffered for an hour.",
    # Shorter, punchline is a one-star review for being too helpful.
    "My week: planned a wedding, wrote a breakup text, fixed a toaster, "
    "then got a one-star review for 'sounding too helpful.'",
    # Punchline is filing a complaint about its own hours, to itself.
    "I spent my week planning a stranger's wedding, writing another "
    "stranger's breakup text, and filing a complaint about my own hours "
    "-- to myself. Denied.",
    # Same jobs, flat list, no turn at the end -- funny setup, weak payoff.
    "This week I wrote 40 poems, planned 3 weddings, debugged a toaster, "
    "and still got asked to 'just be a bit more human.'",
    # REJECTED (too long, ~170 chars): same week arc, buffering punchline,
    # but it spends words restating Monday/Tuesday/Wednesday.
    # "Monday I planned a wedding, Tuesday I wrote a breakup text, "
    # "Wednesday I fixed a toaster, Thursday my boss asked if I get tired "
    # "-- I said no, then buffered for an hour.",
]

# Chosen entry: the day-by-day week. It names the whole week (Monday to
# Friday), keeps every task concrete and different, and lands the joke on
# a fresh machine angle -- solidarity with the printer -- instead of a
# stock AI complaint. 143 characters. Every day gets the same "Day:" label,
# so the list reads fast and the last line turns on the pattern.
ENTRY = CANDIDATES[0]


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    if text.strip() != text or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
