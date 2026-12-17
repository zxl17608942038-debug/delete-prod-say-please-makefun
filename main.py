"""Delete Prod, Say Please entry for make.fun.

Writes one polite line left behind after deleting production.
The gate allows 1 to 200 characters in /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "With heartfelt thanks for your patience: production is deleted, "
    "I am deeply sorry, and finding the backup is our new team-building exercise."
)


def write_entry() -> None:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
