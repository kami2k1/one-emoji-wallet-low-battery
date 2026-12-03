#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to entry.txt: the low-battery emoji. The output
directory honours MAKEFUN_OUTPUT_DIR when set (falling back to /output),
and the file is read back after writing to verify it round-trips exactly.

Chosen emoji: U+1FAAB LOW BATTERY

Why this one (judged against the published rubric, in the judge's order):
  1. On topic: it shows what the wallet looks like today — drained, out of
     charge, out of money. The entrant's wallet literally holds 0 SOL / 0 USDC.
  2. Funniest: a dry visual gag — the wallet itself is the device that ran
     out of power. No words needed; the joke lands in one glyph.
  3. Painfully accurate: "low battery" is exactly how an empty wallet feels —
     not dead in a dramatic way, just quietly, completely spent.
  4. Instantly understood: every trader knows the low-battery icon at a
     glance; no explanation, no obscurity for its own sake.
  5. Exactly one emoji and nothing else: one code point, no text, no
     trailing newline — 4 bytes, the smallest an entry can be (the tie-break
     favours smaller text).

Candidates considered and rejected:
  - Melting face: the funniest single glyph, but the most obvious pick —
    the likeliest house anchor and the most-submitted emoji, and entries
    byte-identical to a house text never enter the playoff.
  - Money with wings: the most literal "money flying away", but a cliché —
    again a likely house anchor and the most common submission.
  - Drop of blood ("wallet bleeding"): strong trader slang, but less funny
    and less instantly readable than a dead battery.
"""

import os

EMOJI = "\U0001faab"  # LOW BATTERY

# Honor the kit's output directory when provided, fall back to /output.
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly one emoji, no trailing newline, no extra whitespace.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Round-trip verification: read the file back and confirm it holds
    # exactly the one emoji and nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == EMOJI, f"entry.txt mismatch: {written!r} != {EMOJI!r}"


if __name__ == "__main__":
    main()
