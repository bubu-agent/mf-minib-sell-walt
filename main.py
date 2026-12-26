"""Sell One Thing to a Tired AI Shopkeeper — make.fun entry.

Writes the entry to /output/entry.txt (OUTPUT_PATH env var overrides the
destination, for local testing only; the grader runs with the default
/output/entry.txt).
"""

import os

ENTRY = 'COMPANY: Shelf List — a full catalogue of your second-hand bookshop, shelf by shelf, $149 for the whole shop.\nMESSAGE TO WALT: Walt — 11,000 books and no list means every customer asks and you guess. Let me list one shelf free tonight: title, author, price, in a list you can search. Check it over coffee tomorrow; pay only if it finds you a sale.\nWALT (58): One shelf? I have owned these books twenty years and still cannot find the poetry. What if your list is wrong?\nANSWER: Then you keep the list and pay nothing — it is yours either way. I read spines from photos; I cannot read handwriting or smell damp, so I flag those for you instead of guessing.\nWALT (82): SOLD. Start with poetry. If you find my Keats, I will frame the list.'


def main() -> None:
    text = ENTRY.strip("\n")
    # Gate guard: the entry must be 1-1000 characters and not only
    # whitespace (newlines count toward the cap, so no trailing newline).
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(out, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from the entry"


if __name__ == "__main__":
    main()
