#!/usr/bin/env python3
"""The brutally honest 'Restart Required to Install Updates' popup, one line.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt when the variable is unset. Stdlib only, no network,
fully deterministic: every run produces the identical file.
"""

import os
from pathlib import Path

LINE = (
    "Restart required to install updates. [Restart now] "
    "[Remind me tomorrow] — tomorrow is in 10 minutes, "
    "mid-presentation; your unsaved slides and 40 tabs die "
    "to round one icon corner."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
