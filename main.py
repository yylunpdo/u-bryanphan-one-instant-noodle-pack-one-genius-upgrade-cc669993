"""One Instant Noodle Pack, One Genius Upgrade.

Writes one line: the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl.
"""

import os
import sys

LINE = (
    # The upgrade: peanut butter melts into the broth for body and
    # richness, the soft egg adds silk and protein, chilli oil and
    # spring onions bring heat, colour and crunch — all from a pantry.
    "Whisk a spoonful of peanut butter and a soft egg into the steaming "
    "broth, then crown it with chilli oil and spring onions \u2014 a cheap "
    "packet becomes a restaurant bowl."
)

MAX_CHARS = 180


def validate(text):
    """Gate: 1-180 characters, not only whitespace, a single line.

    The gate counts characters, not bytes: the em dash in the line is
    one character, so the 165-character line is inside the cap.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One trailing newline: the file holds the line plus its terminator,
    # and the gate reads the text back without the newline. The entry
    # itself stays exactly 165 characters, one line, plain English.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
