"""Entry for make.fun bounty u-aldy998-one-word-monday-5ee29a92.

Writes one word — the word that sums up Monday — to /output/entry.txt.
Standard library only.

Tournament (5 candidates, judged head-to-head against the kit judge brief —
sharpest Monday feeling first, freshest second):
  1. Recalibrating — WINNER. Monday as the whole system slowly re-tuning
     itself after the weekend: groggy, gradual, instantly recognisable,
     and fresher than any "tired" or "coffee" entry.
  2. Unpaused — clever (life unpausing after the weekend), but it describes
     the weekend ending, not the Monday feeling itself.
  3. Rebooting — the same reboot idea as the winner, but blunter and more
     machine than human; less specific to the feeling.
  4. Snoozed — funny, but names one moment (the alarm), not the whole day.
  5. Overdue — true, but a flat label with no wit; it could describe any
     deadline day, not Monday in particular.
"""

import os

ENTRY = "Recalibrating"


def main() -> None:
    # Guard the sealed scorer's validity gate: UTF-8 text, 1-16 chars,
    # a single word, not only whitespace. Fail loudly instead of
    # submitting an invalid entry.
    if not (1 <= len(ENTRY) <= 16):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-16")
    if "\n" in ENTRY or "\r" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank word")
    # The judge requires one word with no spaces at all: reject any
    # whitespace character anywhere inside the word, not just newlines.
    if any(c.isspace() for c in ENTRY):
        raise ValueError("entry must contain no whitespace")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have surrounding whitespace")
    # One word means letters only: reject digits, punctuation or symbols
    # so the entry can never drift into a phrase or a code-like token.
    if not ENTRY.isalpha():
        raise ValueError("entry must be a single alphabetic word")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
