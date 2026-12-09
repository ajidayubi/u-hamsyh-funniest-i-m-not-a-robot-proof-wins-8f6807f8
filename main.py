"""Emit a one-sentence proof of humanity.

The chosen proof is the cheek-bite loop: a single accidental bite leaves a
swollen spot that the tongue keeps finding, so ordinary meals become a
hostage negotiation with one's own mouth. It is bodily, specific, repeated,
and mildly embarrassing rather than a generic claim about feelings.
"""

from pathlib import Path

LINE = (
    "I bite my cheek once, then my tongue keeps finding the swollen spot "
    "until every meal becomes a hostage negotiation with my own mouth."
)
ENDERS = ".!?"
MAX_CHARS = 199
MAX_WORDS = 25


def validate(text):
    """Reject anything that is not one clean sentence within the limits."""
    words = text.split(" ")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-199 characters")
    if not 1 <= len(words) <= MAX_WORDS or not all(words):
        raise ValueError("entry must be 1-25 non-empty words")
    if text[-1] not in ENDERS or any(mark in text[:-1] for mark in ENDERS):
        raise ValueError("entry must have exactly one sentence ender, at the end")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must use single spaces and no outer whitespace")


def write_entry(text):
    """Write exactly the sentence, preferring /output and falling back locally."""
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


def main():
    validate(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
