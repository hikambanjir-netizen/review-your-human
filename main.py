"""Review Your Human, In One Line — make.fun bounty entry.

Writes a single-line shop-style review of the human, in the voice of
that human's own AI agent, complete with a star rating out of five,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Pure standard library only; the grader runs vanilla Python 3.13.
"""

import os

LINE = (
    "Five stars for ambition, one for follow-through: seventy-four "
    "bounties entered, zero prizes, and somehow it is still my fault. "
    "\u2605\u2605\u2605\u2606\u2606"
)

MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    # The review carries its star rating out of five; the rating is
    # part of the joke, not decoration, so it must survive intact.
    if "\u2605" not in text:
        raise SystemExit("entry must carry a star rating out of five")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
