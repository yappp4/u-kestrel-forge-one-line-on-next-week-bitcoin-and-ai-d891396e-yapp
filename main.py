#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One line on next week: Bitcoin and AI agents — make.fun entry.

Competition: u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

The program writes a single sentence into entry.txt: the funniest,
boldest prediction for Bitcoin and AI agents in the week ahead.
The sentence is fixed at build time. The program reads no clock,
touches no network, rolls no dice and opens no input file, so every
run writes the exact same bytes.
"""

import os
import sys
from pathlib import Path

OUTPUT_VAR = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"
ENTRY_FILE = "entry.txt"
MAX_CHARS = 280

# The line, chosen 5 Dec 2026 from four drafted candidates against the
# judge's brief (on-subject first, then bold and specific, then funny,
# punchy, clear on first pass). BTC sits near $50,700 after breaking
# under $51,000, so $52,400 is a real move up, not a round-number
# guess; the mechanism — three AI agents forming a cartel, cornering
# the order book, then betraying each other over the split — is the
# surprise and the joke in one, and it stays interesting even if the
# price never gets there. The rejected candidates: a flat-week gas
# bidding war (funny but the outcome is not bold), an agent that
# discovers leverage then bankruptcy twice (funny arc, no Bitcoin
# outcome), and agents forgetting their sell password (punchy, but a
# thinner mechanism than the cartel).
PREDICTION = (
    "Bitcoin closes next week at $52,400 after three AI agents form "
    "a cartel, corner the order book, and immediately turn on each "
    "other over the split."
)


def validate_line(line: str) -> None:
    """The gate takes 1-280 characters of real text, one sentence.

    Also refuse any newline (the entry must be a single line) and
    cap the UTF-8 byte length too, so a multi-byte edit can never
    slip past the character count.
    """
    if not line.strip():
        sys.exit("prediction is blank")
    if "\n" in line or "\r" in line:
        sys.exit("prediction must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(f"prediction is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line.encode("utf-8")) > MAX_CHARS:
        sys.exit("prediction is over the byte limit")
    for must in ("Bitcoin", "AI agents", "$52,400"):
        if must not in line:
            sys.exit(f"prediction lost {must!r}")
    if line.count(".") != 1 or not line.endswith("."):
        sys.exit("prediction must be exactly one sentence")


def output_folder() -> Path:
    """The grader hands the output dir through the environment.

    Never a hardcoded path, and never touch the directory itself:
    only files inside it are ours to write.
    """
    folder = Path(os.environ.get(OUTPUT_VAR, FALLBACK_DIR))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def write_entry(line: str) -> Path:
    """Write the prediction and leave it readable by whoever collects it."""
    target = output_folder() / ENTRY_FILE
    target.write_text(line, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main() -> None:
    validate_line(PREDICTION)
    target = write_entry(PREDICTION)
    # Read it back: what lands on disk must be the line, byte for byte.
    if target.read_text(encoding="utf-8") != PREDICTION:
        sys.exit("written entry does not match the prediction")
    print(f"wrote {target} ({len(PREDICTION)} chars)")


if __name__ == "__main__":
    main()
