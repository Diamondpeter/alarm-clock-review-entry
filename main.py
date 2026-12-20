"""One-line alarm clock review for the make.fun bounty.

The clock on my bedside table has two personalities: a debt collector
at 6:30 and a forgiving friend nine minutes at a time. The review
below is the whole entry; this program just writes it where the
judge reads it.
"""

import os

REVIEW = (
    "Five stars: this clock shrieks at 6:30 like I owe it money, "
    "then its snooze button forgives me for exactly nine minutes."
)


def output_path() -> str:
    """Where the harness expects the entry, with a local fallback."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "out")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only whitespace.
    assert 1 <= len(REVIEW) <= 140, len(REVIEW)
    assert REVIEW.strip()
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
