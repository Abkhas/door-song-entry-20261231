# SPDX-License-Identifier: MIT
"""Door Open, Feelings Hurt — one-line apology from a smart fridge.

Priced lanes considered while writing this line:
  Lane A, nagging appliance: the fridge scolds about warm air and
    wasted electricity. Clear, but every entrant can write it; the
    laugh is priced low because the voice is a warning label.
  Lane B, wounded appliance: the fridge treats the open door as a
    personal slight and apologises for having feelings at all. The
    reversal earns more, but feelings alone stay abstract.
  Lane C, witness appliance (chosen): the fridge apologises for its
    one concrete act — beeping for 47 minutes — and reports what the
    food inside did about it. The milk first negotiates, asking for a
    shorter song, then stops asking. That silence is the priced loss:
    something in the cold gave up while the beeping went on, and the
    fridge, not the human, says sorry for the length of the song.
    A number (47), a named witness (the milk), a request, then no
    request: the joke lands as a tiny story the appliance itself
    could tell, in 90 of the 160 characters allowed.

The program writes exactly that single line, UTF-8, to
/output/entry.txt, after validating length and shape.

Revision note (31 Dec 2026, pre-fire verification): re-ran main.py
in a second session and byte-checked /output/entry.txt — 91 bytes,
the 90-character line plus one newline, exact match. Git HEAD,
main, and master agreed, README badges and MIT LICENSE confirmed
present, and the entry line itself was left unchanged.
"""

import os

ENTRY = (
    "Sorry I beeped for 47 minutes. "
    "The milk asked for a shorter song. "
    "Then she stopped asking."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Return text if it is a legal entry, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    line = validate(ENTRY)
    assert len(line) == 90, len(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
