"""Funniest Late Excuse: One Sentence, Judged.

Writes the winning excuse to /output/entry.txt.
Pure stdlib (os only). The sentence is a single-sentence excuse for arriving
late to a meeting: the GPS itself confesses, reroutes through a year, and
bills the meeting — the size of the leap is the joke, twist lands on the
last words.
"""

import os

ENTRY = "The GPS confessed to Dave: it rerouted me through 2027 and charged meeting tolls."
OUTPUT_PATH = "/output/entry.txt"

# Tie-break is fewer bytes, then earlier receipt: keep the entry tight.
MAX_BYTES = 84


def validate_entry(text):
    """Gate: one sentence, 1-199 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= 199:
        return False
    if len(text.encode("utf-8")) > MAX_BYTES:
        return False
    if text.count(".") > 1 or "!" in text or "?" in text:
        return False
    return text.strip().endswith(".")


def _write_entry(text, path):
    """Write the validated entry as UTF-8, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if not validate_entry(ENTRY):
        raise ValueError("entry failed validation")
    _write_entry(ENTRY, OUTPUT_PATH)


if __name__ == "__main__":
    main()
