"""Funniest One-Line Review of Your Own Life in 2026 entry for make.fun.

Writes a single line (at most 160 characters) reviewing the writer's own
2026 like a film critic to entry.txt in the output folder named by
$MAKEFUN_OUTPUT_DIR (default /output). Standard library only; the entry
is written to a file, never merely printed, so the judge can read it back.
"""

import os

ENTRY = (
    "The trailer promised a glow-up; instead, the lead spent 2026 refreshing "
    "his bank app, hoping the balance would develop character."
)


def validate(entry):
    """Check the bounty gate: one non-empty line, at most 160 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > 160:
        raise ValueError(f"entry is {len(entry)} characters; limit is 160")


def write_entry(out_dir):
    """Write the locked entry, plus a trailing newline, to entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main():
    validate(ENTRY)
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
