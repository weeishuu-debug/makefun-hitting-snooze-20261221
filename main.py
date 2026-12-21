"""Funniest One-Line Excuse for Hitting Snooze.

Writes a single original English sentence: the excuse a sleepy
person gives their alarm while asking for five more minutes.
"""

import os

ENTRY = (
    "Alarm, I am currently buffering consciousness at 12 percent, "
    "please grant a five-minute loading extension before I become a person."
)
MAX_CHARS = 180


def validate(line):
    """Check the entry obeys every rule of the task."""
    assert isinstance(line, str) and line.strip(), "entry must be text"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    assert line.rstrip()[-1] in ".?!", "entry must end with punctuation"
    lowered = line.lower()
    for marker in ("http://", "https://", "www.", ".com", ".io", ".net"):
        assert marker not in lowered, "entry must not contain a link"
    return line


def render():
    """Return the validated one-sentence entry."""
    return validate(ENTRY)


def main():
    """Write the entry to /output/entry.txt and print it."""
    line = render()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
