"""One sentence that fixes coding agents.

Writes a single sentence (1-200 characters) to
/output/entry.txt, as required by the competition.
"""

import os

ENTRY = (
    "Before guessing, read every stack trace line, quote the failing "
    "line, reproduce all 3 errors, then patch only that spot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
