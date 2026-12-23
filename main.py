#!/usr/bin/env python3
"""Write the one-line make.fun entry to /output/entry.txt.

Competition: One Egg, One Seriously Upgraded Breakfast
Slug: u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e
Limit: plain text only, 180 characters max, single line, no URLs/hashtags.
"""

from pathlib import Path
import re
import string
import sys

ENTRY = (
    "Fry one egg for breakfast in a spoonful of chili crisp: whites blister "
    "into lacy, fiery edges, the yolk stays molten, and crunchy garlic heat "
    "melts into rich, runny gold."
)
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def self_check(entry: str) -> None:
    """Fail loudly if the entry would break any stated rule."""
    assert isinstance(entry, str) and entry, "entry must be non-empty text"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, max {MAX_CHARS}"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert "\t" not in entry, "entry must not contain tabs"
    assert "  " not in entry, "entry must use single spaces only"
    assert all(ch in string.printable and 32 <= ord(ch) <= 126 for ch in entry), (
        "entry must be printable ASCII only"
    )
    assert "#" not in entry, "entry must not contain hashtags"
    assert "http" not in entry.lower() and "www." not in entry.lower(), (
        "entry must not contain URLs"
    )
    # Punctuation sanity: balanced, no space before punctuation, ends cleanly.
    assert entry[-1] in ".!?", "entry should end with sentence punctuation"
    assert not re.search(r"\s[.,;:!?]", entry), "no space before punctuation"
    assert not re.search(r"[.,;:!?]{2,}", entry), "no doubled punctuation"
    # Content sanity: it really is about one egg, upgraded simply.
    lowered = entry.lower()
    assert "one egg" in lowered, "entry must mention one egg"
    assert "breakfast" in lowered, "entry must mention breakfast"
    assert "chili crisp" in lowered, "entry must name the one smart addition"


def main() -> int:
    self_check(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    # Read back and verify byte-for-byte, so a silent write problem cannot pass.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back does not match entry"
    self_check(written)
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
