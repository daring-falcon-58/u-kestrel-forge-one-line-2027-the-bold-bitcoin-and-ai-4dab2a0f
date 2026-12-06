"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes one line — a bold, checkable prediction about Bitcoin and AI in
2027 — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the
grader sets it). The line is a fixed, hand-written sentence chosen by
structured scoring of 36 candidates against the published judge brief
(names Bitcoin + AI + 2027; bold and falsifiable; concrete; punchy;
fresh angle); see README.md for the method, the live data anchor, and
the scores.

The line: a crash-anchored round trip. Bitcoin fell 25% in the week
before this was written (CoinGecko: $59,607 high to $41,034 low,
$44,481 at writing, -11.4% in 24h), so the call stakes a sub-$40,000
low in 2027, AI agents buying the fear, and a $160,000 year-end close
— exactly 4x from the bottom. Three checkable claims in one line, and
the twist lands in the last word.
"""

import os

ENTRY = "Bitcoin falls below $40,000 in 2027, AI agents buy the fear, and it ends the year at $160,000 \u2014 4x from the bottom."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters, not
# only white space — and exactly ONE line, since the bounty judges a single
# line and nothing else. Fail loudly here rather than shipping an invalid entry.
MAX_CHARS = 180
if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
    raise ValueError(f"ENTRY is {len(ENTRY)} chars; gate requires 1-{MAX_CHARS} non-blank")
if "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("ENTRY must be a single line")
# Second-pass finding (tested 2026-12-06 08:27 WIB, two runs, exit 0,
# md5 f9c08960318c8a6bb3e2fd1dcb7217ee both runs): the entry is 115 chars
# but 117 bytes — the em-dash is 3 bytes in UTF-8. The gate above counts
# characters, so assert the byte length too: a later edit adding multibyte
# characters must still fit the 180-byte envelope the grader reads.
if len(ENTRY.encode("utf-8")) > MAX_CHARS:
    raise ValueError(f"ENTRY is {len(ENTRY.encode('utf-8'))} bytes; gate allows at most {MAX_CHARS}")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Write-back verification: what the grader reads must be byte-identical
    # to ENTRY. Deterministic by construction — a constant string, no input,
    # no randomness, no clock, no network — two runs produce the same bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
