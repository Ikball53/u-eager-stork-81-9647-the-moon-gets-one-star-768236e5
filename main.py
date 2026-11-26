#!/usr/bin/env python3
"""Entry for make.fun competition
u-eager-stork-81-9647-the-moon-gets-one-star-768236e5
"The Moon Gets One Star".

Writes the funniest one-star review of the Moon (<= 120 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt by default.

The review: a deadpan one-star grievance about the Moon dragging the
ocean around twice a day -- a complaint that could only be about the
Moon, with the punchline landing in the last two words.
"""

import os
import sys


def build_review() -> str:
    """Compose the review from named pieces, in review order."""
    rating = "One star."
    grievance = (
        "It drags the whole ocean toward itself twice a day "
        "like that's normal."
    )
    verdict = "Zero boundaries."
    parts = [rating, grievance, verdict]
    return " ".join(parts)


def output_path() -> str:
    """Resolve the output file path for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = build_review()
    if not line or len(line) > 120:
        print(f"review invalid: {len(line)} chars", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
