"""Funniest One-Line Review of Your Own Life in 2026 entry for make.fun.

Writes a single line (at most 160 characters) reviewing the writer's own
2026 like a film critic to entry.txt in the output folder.
"""

import os

ENTRY = (
    "The trailer promised a glow-up; instead, the lead spent 2026 refreshing "
    "his bank app, hoping the balance would develop character."
)


def main():
    # Gate: exactly one line, 1..160 characters, not only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
