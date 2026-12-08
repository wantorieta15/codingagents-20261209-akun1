"""One sentence that fixes coding agents.

Writes a single sentence (1-200 characters) to
/output/entry.txt, in the exact form the competition wants.
"""

import os

ENTRY = (
    "Before guessing, read every stack trace line, quote the failing "
    "line, reproduce all 3 errors, then patch only that spot."
)


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = out_dir + os.sep + "entry.txt"
    with open(entry_path, "w", encoding="utf-8") as out_file:
        out_file.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
