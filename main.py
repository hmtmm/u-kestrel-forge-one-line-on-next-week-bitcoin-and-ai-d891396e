#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no secrets.
"""

import os

SENTENCE = (
    "Next week Bitcoin claws back above $50,000 once traders remember quantum "
    "computers still can't crack a wallet, while the AI agents blamed for "
    "Nvidia's slide quietly buy the dip, rebalance the portfolio, and charge "
    "Bitcoin rent for living in their datacenter."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    # Verify what was written: one sentence, inside the gate (1-280 chars).
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != SENTENCE:
        raise SystemExit("entry.txt differs from the sentence")
    if not 1 <= len(written) <= 280:
        raise SystemExit("entry.txt is %d chars, outside the 1-280 gate" % len(written))
    if written.count(".") != 1 or written.strip() != written:
        raise SystemExit("entry.txt is not exactly one clean sentence")
    print("entry.txt: %d chars, one sentence" % len(written))


if __name__ == "__main__":
    main()
