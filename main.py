"""Write one funny excuse for forgetting a birthday to entry.txt.

The bounty gate wants exactly one line of at most 200 characters in
/output/entry.txt, so the line is checked before it is written and the
output directory can be overridden with MAKEFUN_OUTPUT_DIR for local runs.
"""

import os
from pathlib import Path

# Three reminders, one cake, zero excuses left: the confession is the joke.
LINE = (
    "My phone reminded me three times; I dismissed the third while "
    "holding your cake, then ate a slice trying to remember whose it was."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
