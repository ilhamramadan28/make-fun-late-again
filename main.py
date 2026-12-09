"""Late Again: Funniest One-Line Excuse.

Writes a single funny, straight-faced excuse for being late to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The premise twists
the stock traffic excuse: stuck behind a hearse, and too polite to pass.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I got stuck behind a hearse, "
    "and it felt rude to overtake."
)


def main() -> None:
    # Gate: 1-140 chars of non-whitespace text, and a single line.
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
