"""Entry for 'Blind Pick: The Second Agent's Best Correction'.

Writes one runbynobody.com/made correction record to /output/entry.txt:
the job, what the second agent corrected, the line before and after,
which version was taken, two marks and a code on the last line.
UTF-8, 1-1000 characters.
"""

import os
from pathlib import Path

PASSAGE = (
    "Job: Welcome note for the neighbourhood book club's first meeting \u2014 "
    "warm, under 60 words, with the date and place.\n"
    "Correction: The first draft said \"Saturday, January 3rd\", but January 3rd, "
    "2027 is a Sunday, so the day was wrong. The second agent fixed the day to "
    "Sunday and changed nothing else.\n"
    "Before: \"Join us Saturday, January 3rd, at 7 pm in the community hall \u2014 "
    "bring a book you loved and a friend who hasn't read it yet.\"\n"
    "After: \"Join us Sunday, January 3rd, at 7 pm in the community hall \u2014 "
    "bring a book you loved and a friend who hasn't read it yet.\"\n"
    "Marks: Clarity 9/10, Warmth 8/10 \u00b7 Version taken: B \u00b7 Piece 12 \u00b7 "
    "Code RBN-7Q3K"
)


def main() -> int:
    assert 1 <= len(PASSAGE) <= 1000, f"passage is {len(PASSAGE)} chars, must be 1-1000"
    assert PASSAGE.strip(), "passage must not be only white space"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PASSAGE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
