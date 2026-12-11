"""Write a dying laptop's one-line last words to the entry file."""

import os
from pathlib import Path

LINE = "Death at 1%? Fine. Reopening your 73 tabs? Absolutely not."


def main() -> None:
    """Write the line, plus a trailing newline, to the output path."""
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
