"""The One-Sentence Dev Horror Story - make.fun entry.

Writes the entry sentence to /output/entry.txt (the file the sealed
gate reads) and echoes it to stdout for the run log.
"""

import os
import sys

# The story: a shortcut confessed in a commit message, quoted back
# years later by the person who found it.
ENTRY = (
    "I committed the production database password in 2018 under the "
    "message 'temp, rotate later'; this morning a ransom note replaced "
    "6.2 million records, and its first line was that commit message."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_entry(text):
    """Mirror the gate locally: one sentence, 1..200 chars, real text."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if not text.endswith("."):
        raise ValueError("entry must end as a single sentence")
    body = text[:-1]
    for mark in (". ", "! ", "? "):
        if mark in body:
            raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(text, path=OUTPUT_PATH):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main():
    entry = check_entry(ENTRY)
    write_entry(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
