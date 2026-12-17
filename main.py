# SPDX-License-Identifier: MIT
"""Late to work: the duck family got a standing ovation from the driver."""
# Ridiculous but sayable to a manager: a train, ducks, applause.
# The driver's applause is the twist that makes the delay feel witnessed.
# Ducklings in single file are the one delay nobody can argue with.
# A manager can picture the tracks, the train and the tiny parade.
# Sorry comes first so the joke lands as apology, not performance.
import os
from pathlib import Path
TEXT = (
    "Sorry I'm late: my train stopped for a duck family crossing "
    "the tracks, and the driver applauded them all the way over."
)
def main():
    assert 1 <= len(TEXT) <= 280 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
