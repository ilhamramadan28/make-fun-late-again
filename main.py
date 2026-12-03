"""Late Again: Funniest One-Line Excuse.

Writes a single funny, straight-faced excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The premise is
deliberately one the rest of the field is unlikely to use: a neighbour's
parrot that learned the author's voice and keeps snoozing the alarm.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my voice "
    "and kept telling my alarm 'five more minutes'."
)


def main() -> None:
    # Gate: the entry must be 1-159 characters of non-whitespace text.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 159, f"entry length {len(text)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
