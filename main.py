"""One sentence that fixes coding agents.

Writes a single sentence (1-200 characters) to
/output/entry.txt, just as the competition requires.
"""

import os

ENTRY = (
    "Fix bugs by deleting first: remove 400 unused lines, rerun the "
    "failing tests, and keep only the smallest version that passes."
)


def main():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(base, exist_ok=True)
    dest = os.path.join(base, "entry.txt")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
