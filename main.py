"""Write the fridge-at-midnight contest entry to /output/entry.txt.

The joke treats neglected leftovers like employees awaiting a formal
performance review: a quick trip for water becomes an unavoidable
midnight reckoning with every container avoided since Tuesday.
"""

from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight for water and stayed for a full "
    "performance review of every leftover I had been avoiding since Tuesday."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert len(ENTRY) <= 280, "entry must be at most 280 characters"

    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Fallback for environments where /output is not writable.
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
