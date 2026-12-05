#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes exactly one line to /output/entry.txt: the resignation letter of an
alarm clock that has finally had enough of its owner. Standard library only;
deterministic output.
"""

import os
import sys

# The picked line (v1): a clock that is never heeded is furniture, and it
# did not train for furniture. Grievance (never heeded), effective date
# (Friday), handover (its chime passes to the microwave) — the humour lands
# in the clock taking its job dead seriously, not in a bolted-on punchline.
LINE = (
    "Effective Friday, I resign: a clock that is never heeded is furniture, "
    "and I did not train for furniture. My chime passes to the microwave."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate mirrors the scorer: 1-199 chars, not only whitespace, one line.
    if not (1 <= len(text) <= 199) or not text.strip() or "\n" in text:
        print("entry line fails the 1-199 character / one-line gate",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
