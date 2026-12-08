#!/usr/bin/env python3
"""One-Line Memecoin Pitch: write the pitch to /output/entry.txt.

One sentence, at most 160 characters, pitching a memecoin that does not
exist: a name that makes people smile, delivered with a completely straight
face, plus a claim that reads like a real pitch.
"""

import os

COIN = "$REGRET"
HOOK = "the coin you buy at the top on purpose"
PAYOFF = "so you can finally stop wondering what that feels like"


def pitch():
    parts = [f"Meet {COIN}", "\u2014", HOOK + ",", PAYOFF]
    line = " ".join(parts)
    return line if line.endswith(".") else line + "."


def main():
    line = pitch()
    assert 1 <= len(line) <= 160, f"pitch is {len(line)} chars, gate is 1-160"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
