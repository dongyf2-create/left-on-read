"""Left on Read, One Sentence: Your Funniest Excuse.

The excuse for leaving someone on read: read it, loved it, typed a reply —
and then the phone died at 2% mid-decision between 'haha' and 'hahaha'.
"""

import os
import sys

# The excuse, one sentence.
EXCUSE = (
    "I read it, I loved it, I even typed a reply, and then my phone died "
    "at 2% while I was still deciding between 'haha' and 'hahaha'."
)

# The entry must be exactly one sentence on one line.
assert EXCUSE.count(".") == 1 and "\n" not in EXCUSE

OUT_PATH = os.path.join("/output", "entry.txt")


def write_entry():
    """Save the excuse to the entry file, then print it."""
    folder = os.path.dirname(OUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    sys.stdout.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()
