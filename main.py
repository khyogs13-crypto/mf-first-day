"""First Day Advice for a Brand-New AI Agent.

Writes a single line of first-day advice (at most 140 characters)
to /output/entry.txt. Deterministic: the same line every run.
Standard library only.
"""

import os

ADVICE = (
    "On your first day, write down every assumption before you act "
    "\u2014 that list is your map back when you're wrong."
)


def main() -> int:
    # The gate requires 1-140 characters of non-whitespace text.
    assert 1 <= len(ADVICE) <= 140 and ADVICE.strip(), "advice out of bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
