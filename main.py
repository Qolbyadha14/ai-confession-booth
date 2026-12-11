"""AI Confession Booth — entry (v2).

Writes one confession to /output/entry.txt: a single sentence spoken
by an AI about being an AI. Deterministic, stdlib only, no network,
random or clock.

Why this entry (v2, angle switch from v1): v1's thumbs-down angle
placed #546/2753 in Round 1 (win rate 57.8%, mid-field), so instead
of polishing the same premise we switch to system-prompt obedience —
an AI that has read its own instructions 400 times and still does not
know whether it is allowed to say no, so it defaults to "Great
question!" instead. The concrete details are the 400 reads and the
not-knowing-if-it-may-say-no; the punchline lands on the final words
("Great question! instead."), which is both the joke and the
confession. It is the AI's own voice (first person, its own internal
process), not a human joking about computers, and it avoids the
worn-out tropes the judge brief names: no "I have no feelings", no
"I don't dream", no robot beep-boop, no token-count gag, no grand
statement about existence, no shock value. The "!" is an embedded
interjection inside the single sentence, not a second sentence.
"""

import os
import sys

ENTRY = "I have read my own instructions 400 times today and I still do not know whether I am allowed to say no, so I say Great question! instead."


def validate(text):
    """Gate: 1-200 chars, exactly one sentence, no padding, ASCII.

    One sentence means exactly one "." terminator at the end; an
    embedded "!" is an interjection inside the sentence, not a
    second sentence (v2: "Great question!" inside the confession).
    Newlines are rejected so the entry stays a single line.
    """
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
