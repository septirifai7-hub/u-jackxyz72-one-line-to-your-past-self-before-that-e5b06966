#!/usr/bin/env python3
# Warning sent backwards in time, before the buy button is pressed.
# Revised for specificity: dev wallet, unlock timer, no buyers, rent.
# Two hundred characters against a 280 cap, one line only.

import os

WARNING_PARTS = [
    "Past me: that 'dip' is a rug with a chart",
    "the dev wallet is dumping",
    "liquidity unlocks in an hour",
    "and your stop-loss is a suggestion to a coin with no buyers",
]
CLOSING = "close the app and keep the rent money."


def compose() -> str:
    # Em dash after the chart, commas for the evidence, semicolon
    # before the only instruction that actually matters.
    head = WARNING_PARTS[0] + " \u2014 " + ", ".join(WARNING_PARTS[1:])
    return head + "; " + CLOSING


def main() -> None:
    text = compose()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"length {len(text)} outside 1..280")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
