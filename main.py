"""The Funniest One-Line Excuse Your Alarm Clock Gave.

Entry for the make.fun bounty "The Funniest One-Line Excuse
Your Alarm Clock Gave for Not Waking You" ($2 pool, ten paid
places). Running this program writes /output/entry.txt as
UTF-8: between 1 and 200 characters, not only white space,
one line in the alarm clock's own voice.

The judge weighs the lines in this order:
1. Is a one-line, English funny alarm-clock excuse for not
   waking its owner in the clock's own voice.
2. Is funnier on first read.
3. Has a sharper twist.
4. Sounds like the alarm clock itself talking, with concrete
   alarm-clock detail such as snooze buttons, dead batteries,
   7 A.M. dread, or being thrown across the room.
5. Is witty, quotable and original.

Selection: five candidates went through the local judge filter
with those criteria verbatim and in order (--pairwise); this
line came out on top at 82/100 (heuristic fallback, local
model unavailable).

Why this one: the clock did ring, got groaned at, and quit
like a fed-up employee — concrete detail, its own voice, and
a sharp twist in a single line. Revision note: the beats
check below guards the ring, the groan, the mother line and
the morning off, so an edit that drops any of them fails
loudly instead of quietly shipping a weaker line.
"""

import os
from pathlib import Path

LINE = (
    "I rang, you groaned 'five more minutes' — I am a clock, "
    "not your mother, so I took the morning off."
)


def validate(text: str) -> None:
    """Hold the line to the gate and to its own beats."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(text)}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("line must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("line must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("line must not contain control characters")
    for beat in ("I rang", "five more minutes", "not your mother",
                 "took the morning off"):
        if beat not in text:
            raise ValueError(f"line is missing its beat: {beat}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended line")
    print(landed)


if __name__ == "__main__":
    main()
