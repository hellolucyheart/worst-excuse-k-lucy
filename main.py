"""The Worst Excuse for Replying 'k' — entry program.

Writes exactly one line to /output/entry.txt: the funniest excuse for
replying "k" to a three-paragraph message.

The joke: the sender did the work — read all three paragraphs twice,
drafted a reply so thoughtful it made them cry — and then the cat sat
on the keyboard and sent "k" with her butt. Specific (three paragraphs,
twice, a drafted reply), vivid (cat on the keyboard), punchline in the
last beat.
"""

import os
import sys

MAX_CHARS = 280

LINE = (
    "I read all three paragraphs twice, drafted a reply so thoughtful "
    "it made me cry, and then my cat sat on the keyboard and sent "
    "'k' with her butt."
)
# The punchline lands on the last beat: the cat, not the sender, sent it.


def validate(text: str) -> str:
    """Return the entry line, or raise if it breaks the gate's limits."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
