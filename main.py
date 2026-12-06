"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes the entry to /output/entry.txt (UTF-8, exactly one line).
"""

import os

ENTRY = (
    "By 2027, AI agents earn more: one agent works all 8,760 hours of the "
    "year and bills by the millisecond \u2014 a human bills by the hour and "
    "sleeps a third of them."
)


def main():
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
