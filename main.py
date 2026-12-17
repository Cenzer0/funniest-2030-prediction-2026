# SPDX-License-Identifier: MIT
# Revision: line trimmed to 117 characters, well under the 160 cap.
# Title: Pay Extra for a Human.
"""The Funniest 2030 Prediction in One Line — a make.fun bounty entry.

Writes one funny, plausible one-line prediction about the world in 2030
(at most 160 characters) to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "By 2030, customer service will charge extra to talk to a real human, "
    "and we'll get nostalgic about being put on hold."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
