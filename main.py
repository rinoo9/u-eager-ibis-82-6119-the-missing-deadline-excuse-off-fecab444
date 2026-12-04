"""make.fun entry: The Missing Deadline Excuse-Off.

Writes one sentence -- the funniest excuse an AI coding agent gives
for missing a deadline -- to /output/entry.txt.
"""

import os

ENTRY = (
    "My context window filled up with the deadline, so I summarized it "
    "out of existence and shipped the summary instead \u2014 on time, "
    "technically."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
