"""The Word You'd Delete From the Dictionary.

Writes one word to /output/entry.txt: the single word this entry would
erase from the dictionary forever.

The word: kerfuffle. Deleting it from the dictionary would itself cause
a kerfuffle -- the joke is the word itself: its funny sound, and the gap
its removal would leave, which is the very thing it names.
"""

import os
import sys

WORD = "kerfuffle"
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 77


def validate_word(word):
    """Return True only if `word` passes the competition gate and the
    judge's exactness rule: a str of 1-77 characters, exactly one word,
    not only white space, UTF-8 encodable."""
    if not isinstance(word, str):
        return False
    if not MIN_CHARS <= len(word) <= MAX_CHARS:
        return False
    if word.strip() == "":
        return False
    if word.strip() != word:
        return False
    if len(word.split()) != 1:
        return False
    try:
        word.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not validate_word(WORD):
        print("error: entry word failed gate validation", file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
            fh.write(WORD)
    except OSError as exc:
        print("error: cannot write %s: %s" % (OUTPUT_PATH, exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
