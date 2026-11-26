"""Write the competition entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Entry: a code comment a developer left above fragile production code.
Pure Python standard library only; output is byte-identical on repeat runs.
"""

import os
from pathlib import Path

ENTRY = "// Do not 'fix' the typo in the variable name. The database expects it. So does production."
# 91 characters, within the 1-200 gate.


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
