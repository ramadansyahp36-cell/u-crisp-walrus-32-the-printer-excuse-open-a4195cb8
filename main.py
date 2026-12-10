"""The Printer Excuse Open — one self-checking program.

Writes a single excuse line for a printer that fails at the worst
possible moment, to /output/entry.txt (or argv[1]).

The line: the printer read the entrant's CV the morning of the
interview and refused to print lies — the machine has more integrity
than the human. One beat, punchline last, no setup, no second beat.

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to 160
characters, not only white space. The program checks that itself,
plus on-task guards, before writing, then reads the file back and
prints its sha256. Offline, no randomness, no clock: two runs write
byte-identical output.
"""

import hashlib
import os
import sys

LINE = "The printer read my CV the morning of my interview and refused to print lies."

# Crowded or stock angles the line must not borrow (criterion 4):
# paper jam, toner, cyan/ink out, error codes, strike/union, paperweight,
# retirement, "smelled/heard the deadline", stage fright, homework-eating,
# cover-page-then-stop, Wingdings, FINAL filename, "working from home".
FORBIDDEN = (
    "jam", "toner", "cyan", "ink", "error code", "strike", "union",
    "paperweight", "retir", "stage fright", "homework", "wingdings",
    "final_v2", "working from home", "smelled the deadline",
    "heard the deadline", "cover page",
)


def check(line: str) -> None:
    """Raise if the line fails any gate or on-task guard."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, gate is 1-160")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line is not valid UTF-8")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # On-task: an excuse for the printer failing at the worst moment.
    low = line.lower()
    if "printer" not in low:
        raise ValueError("line must be about the printer")
    if "cv" not in low and "interview" not in low:
        raise ValueError("line must name the worst moment (CV / interview)")
    if "lies" not in low:
        raise ValueError("line must land the punchline (refused to print lies)")
    if "refused to print lies" not in low:
        raise ValueError("punchline must be the contiguous phrase 'refused to print lies'")
    for word in FORBIDDEN:
        if word in low:
            raise ValueError(f"line borrows a crowded/stock angle: {word!r}")
    # One sentence, one beat: exactly one sentence terminator inside.
    if line.count(".") != 1 or "?" in line or "!" in line:
        raise ValueError("line must be exactly one sentence")


def main(argv) -> int:
    check(LINE)
    out = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    print(hashlib.sha256(back).hexdigest())
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
