"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in
2027 to /output/entry.txt and prints it to stdout.
"""

import os

LINE = (
    "Bitcoin closes 2027 above $250,000, and AI agents settle more "
    "value on-chain in one December day than the Lightning Network "
    "moved in all of 2026."
)


def main():
    # Gate: the entry must be 1-180 characters of UTF-8 text, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
