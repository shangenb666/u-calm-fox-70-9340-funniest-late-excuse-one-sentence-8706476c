"""Write the entry for make.fun's "Funniest Late Excuse: One Sentence,
Judged" bounty.

The winner-lessons deep-dive on deadline excuses shows the winning
shape: a second person takes over (a toddler, a kid, the wrong
client), with exact times and a consequence that lands. This line
uses that shape with original details: a toddler renames the deck
'poop', emails it to the client at 8:57, the client replies to the
toddler first, and the morning is lost negotiating with a
three-year-old for the laptop back. One sentence, 189 bytes, inside
the 1 to 199 character gate. The program writes the line to entry.txt
under the output directory and nothing else, so two runs leave
byte-identical files. It uses only the standard library and never
touches the network.
"""

import os
import sys
from pathlib import Path

LINE = ("My toddler renamed the deck 'poop', emailed it to the client "
        "at 8:57, and the client replied to him first, so I spent the "
        "whole morning negotiating with a three-year-old for my "
        "laptop back.")

MIN_CHARS = 1
MAX_CHARS = 199


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        sys.exit("line must be 1 to 199 characters")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.exit("entry must be exactly one sentence")
    # "8:57" and "three-year-old" contain no period, so exactly one
    # period means exactly one sentence.
    output_dir.mkdir(parents=True, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would raise PermissionError and fail the run.
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters, "
          f"{len(LINE.encode('utf-8'))} bytes, one sentence)")
