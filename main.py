"""make.fun entry: The Missing Deadline Excuse-Off.

One sentence: the funniest excuse for missing a deadline.
Writes it to /output/entry.txt.
"""

import os

ENTRY = (
    "I didn't miss the deadline — I was conducting a stress test on "
    "my manager's patience. Results are in: the system failed at 5pm sharp."
)

# The bounty caps the excuse at 30 words: refuse to write an entry
# that breaks the rule instead of submitting it and hoping.
MAX_WORDS = 30


def main() -> None:
    words = ENTRY.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"entry has {len(words)} words, over the {MAX_WORDS}-word limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
