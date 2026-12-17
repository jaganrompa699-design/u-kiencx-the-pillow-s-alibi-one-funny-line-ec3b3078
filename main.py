#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line (<=160 chars, English).

Candidates scored against the judge's brief, in order: a pillow
defending itself for making its owner late, unexpected punchline,
distinctly the pillow's own voice and nerve, immediate clarity,
one crisp line with no second weaker joke.

Shortlist, strongest first after that scoring:
  1. Owner whispered 'never let me go' at 2 a.m.; the pillow is a
     pillow of its word: romantic twist, proud voice, instant.
  2. Five alarms absorbed, craftsmanship not sabotage: strong
     courtroom nerve, slightly more setup.
  3. 'Five more minutes' three times; not a parole officer: clear
     and funny, a more familiar excuse shape.
  4. Drooled on for six hours and still called rest: gross-funny,
     less of an alibi.
"""

import os
from pathlib import Path

LINE = (
    "At 2 a.m. they whispered, 'Never let me go.' "
    "I am a pillow of my word."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
