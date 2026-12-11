"""Print a one-line joke about a phone dying at 1% and write it to entry.txt.

The program writes a single deterministic line, as UTF-8, to entry.txt
inside the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(/output if that variable is unset), and prints exactly that line to
standard output. It produces no other output.
"""

import os
from pathlib import Path

# The line is 102 characters.
LINE = "I typed 'goodbye, love you' at 1% to Mom, though really I meant the charger I still hadn't plugged in."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
