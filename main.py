"""make.fun entry: The Missing Deadline Excuse-Off.

One sentence: the funniest excuse for missing a deadline.
Writes it to /output/entry.txt.
"""

import os

ENTRY = (
    "The dog ate my deadline, which is impressive, because I work "
    "from home, I have no dog, and the deadline was digital."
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
