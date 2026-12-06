#!/usr/bin/env python3
"""make.fun entry: 'Bitcoin Price Tomorrow: One Number, One Reason'
(u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

Writes one specific Bitcoin price in USD for tomorrow plus one
sentence of reasoning to /output/entry.txt. The house gate checks
that the file is UTF-8 text of 1 to 280 characters and not only
white space; this program applies the same gate before and after
writing, so an invalid artifact is caught here first.

Price basis (checked 2026-12-06 ~00:25 UTC): Bitcoin trades near
$43,200, down about 5% in 24 hours and about 27% in a week after
losing $45,000 support on the AI-encryption scare. The call keeps
the slide going one more day rather than guessing a bounce.

Runs under python3.13 in a sandbox with no network and no
dependencies beyond the standard library.
"""

import os
import sys

# The competition's cap on the entry text, in characters.
MAX_CHARS = 280

# Where the house scorer reads the entry from.
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

# The entry: one exact Bitcoin price in USD for tomorrow's close,
# then one sentence of reasoning. The price is a single number, not
# a range; the reasoning names the concrete level that broke
# ($45,000 support) and the catalyst (the AI-encryption scare)
# behind the call, so the judge can see the mechanism in seconds.
ENTRY_LINE = (
    "Bitcoin closes tomorrow at $42,800. "
    "Sellers still control the tape after $45,000 support broke on the "
    "AI-encryption scare, so the slide extends before dip-buyers step in."
)


def validate(text: str) -> str:
    """Gate the entry text the same way the house scorer does.

    The house gate reads /output/entry.txt and checks it is UTF-8
    text of 1 to 280 characters, not only white space. Mirror that
    here, on the exact bytes that will land in the file: decode what
    we write with the same strictness, count characters (not bytes),
    and refuse a lone newline or padding as its own failure, not
    merely an empty one.

    Returns the text to write, or raises SystemExit on an invalid entry.
    """
    if not isinstance(text, str):
        raise SystemExit(f"entry must be a str, got {type(text).__name__}")
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry is blank or only white space: the gate refuses that")
    # The file holds the line exactly; no trailing newline is written,
    # so the character count of the artifact is the count of the line.
    if len(stripped) != len(text) or "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line without surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, over the {MAX_CHARS} cap")
    # One exact price, not a range: the line must carry exactly one
    # dollar figure for the call itself and one for the broken level,
    # so a stray extra number cannot slip through unnoticed.
    if text.count("$") != 2:
        raise SystemExit("entry must name the price once and the broken level once")
    return text


def emit(text: str) -> None:
    """Write the validated entry to the scorer's path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def confirm(text: str) -> None:
    """Re-read the file from disk and confirm it byte for byte."""
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    decoded = raw.decode("utf-8")
    if decoded != text:
        raise SystemExit("output on disk does not match the entry")
    if len(decoded) != len(text):
        raise SystemExit("output length on disk does not match the entry")


def main() -> int:
    text = validate(ENTRY_LINE)
    emit(text)
    confirm(text)
    print(f"wrote and confirmed {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
