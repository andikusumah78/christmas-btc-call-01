"""Christmas Day Bitcoin Call entry.

Writes one short Bitcoin outlook ending with a Christmas Day 2026 price call
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library only; deterministic output.
"""

import os

ENTRY = (
    "Bitcoin is $48,000 on 7 Dec, up 9% in a day after flushing to $42,000 on 4 Dec. "
    "The bounce is a short squeeze \u2014 $498m of crypto positions liquidated in 24h, "
    "60% of them shorts \u2014 not a trend change: BTC is still down ~20% on the week "
    "and ~37% on the month, and year-end liquidity is thin. "
    "The 9 Dec Fed decision is the pivot: a cut extends the squeeze toward $52,000; "
    "a hawkish hold sends price back to $42,000. "
    "Call: $49,500 on Christmas Day, range $44,000\u2013$54,000, 55% confidence. "
    "Wrong if BTC closes a day under $43,000, or the Fed surprises hawkish."
)

MAX_CHARS = 800

# The judge's first criterion: the text must end with a concrete Christmas Day
# 2026 price prediction. Guard the build against shipping a text that lost it.
REQUIRED_MARKERS = ("Christmas Day", "$", "% confidence")


def validate_entry(text):
    """The bounty gates the entry at 1-800 UTF-8 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"entry must carry its price call ({marker!r} missing)")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_entry(ENTRY) + "\n")


if __name__ == "__main__":
    main()
