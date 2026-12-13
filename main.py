#!/usr/bin/env python3
"""Bitcoin next Friday: one number, one reason.

Judge criteria, in order:
1. One exact BTC USD number for next Friday -- a point call, not a range.
2. A single concrete market reason (flows, liquidity, positioning, or a
   dated catalyst).
3. Clarity -- the date and the level are unambiguous.
4. Signal over hype -- reasoning a trader could check, no moon talk.

Market facts used (2026-12-13): BTC ~ $47,680; nine straight weekly
losses; a Sunday close above $46,492 ends the streak; Dec 10 breakdown
from $50,432 to $46,920; price ~11% below the 20-day average ($53,655);
Fear & Greed at 7 (extreme fear). Next Friday is Dec 18, 2026.

Candidates considered:
- "$52,000 -- oversold bounce to the 20-day average" (4/10): the
  average is $53,655, so the target undershoots its own anchor and
  ignores the $50,432 breakdown shelf overhead.
- "$46,500 -- the nine-week slide extends" (4/10): copies the
  streak-end trigger ($46,492) as the target and gives no reason;
  pure momentum.
- "$55,000 -- extreme fear means a capitulation bounce" (3/10): F&G 7
  argues for bounce potential, but +15% through two resistance shelves
  in five sessions is hype, not signal.
- "$48,000 -- weekend relief, then chop" (5/10): two reasons, no dated
  catalyst, and "chop" is not checkable.
- "$50,432 -- retest of the breakdown level" (5/10): a retest is a
  scenario, not a Friday close call; exact-to-the-dollar is false
  precision.
- "$47,680 -- unchanged, range holds" (3/10): parrots spot; a no-call
  dressed as a call.
- WINNER (8/10): Sunday's close above $46,492 ends the nine-week slide
  -- a dated, binary catalyst this weekend -- and the relief it
  triggers runs into the $50,432 Dec 10 breakdown zone, which caps the
  bounce while spot demand stays thin (F&G 7, price 11% under the
  20-day average). So: a bounce that stalls just under the shelf,
  $49,850. One number, one reason (streak-ending relief capped by
  breakdown supply), checkable at both ends.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    "BTC $49,850 next Friday, Dec 18: Sunday's close ends the "
    "nine-week slide, but the $50,432 Dec 10 breakdown zone caps "
    "relief while spot demand stays thin."
)

MAX_CHARS = 160
AMOUNT = re.compile(r"\$\d{1,3}(?:,\d{3})+")
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
HYPE = re.compile(r"\b(?:moon|guaranteed|guarantee|explode|explodes|rocket)\b", re.I)


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if text.count(".") != 1 or not text.endswith(".") or "!" in text or "?" in text:
        raise ValueError("exactly one sentence, ending with a single period")
    if text.count("$") != 2:
        raise ValueError("exactly two dollar amounts: the call and the cap")
    amounts = AMOUNT.findall(text)
    if amounts != ["$49,850", "$50,432"]:
        raise ValueError(f"amounts must be the $49,850 call and $50,432 cap, got {amounts}")
    if "next Friday" not in text:
        raise ValueError('must contain "next Friday"')
    if "Dec 18" not in text:
        raise ValueError('must contain "Dec 18"')
    if re.search(r"\bbetween\b", text, re.I) or re.search(r"\bto\s+\$", text):
        raise ValueError("no ranges: one exact number only")
    if HYPE.search(text):
        raise ValueError("no hype words (moon/guaranteed/explode/...)")
    if "%" in text or re.search(r"\b(?:percent|pct)\b", text, re.I):
        raise ValueError("no percentages: the call must be one exact dollar figure")
    if re.search(r"\b(?:around|about|roughly|near|approximately)\s+\$", text, re.I):
        raise ValueError("no hedged amounts: state the exact figure")
    if re.search(r"\b(?:could|might|maybe|perhaps)\b", text, re.I):
        raise ValueError("no two-direction hedging: commit to the one reason")
    return True


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
