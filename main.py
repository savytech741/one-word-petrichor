#!/usr/bin/env python3
"""One word. That is the whole bounty.

The program prints exactly one word to stdout and writes the same word to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt), which is the
file the judge reads.
"""

import os
import sys

# The word: "petrichor" — the scent of rain on dry earth.
#
# Chosen against the judge's own brief, after weighing the shortlist:
#   - "sonder" (first draft): powerful, but abstract — it needs its
#     definition explained before it lands, so it fails "stands alone".
#   - "serendipity": beautiful, but the obvious first word anyone reaches
#     for, so it fails "fresh, unexpected".
#   - "ineffable": clever and meta, but cold — it thinks, it does not feel.
#   - "petrichor": beautiful, strange, and sensory all at once. It lands in
#     one breath — anyone who has smelled rain on hot, dry ground feels it
#     instantly, with no explanation needed. Rare enough to be fresh, real
#     enough to need no context. Beauty, strangeness and power in one word.
WORD = "petrichor"


def main() -> int:
    word = WORD.strip()
    if not word or len(word.split()) != 1:
        print("error: entry must be exactly one word", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(word + "\n")
    print(word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
