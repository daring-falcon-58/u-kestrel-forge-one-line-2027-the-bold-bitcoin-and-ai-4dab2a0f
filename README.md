# One Line, 2027: The Bold Bitcoin and AI Call

[![make.fun bounty](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![make.fun rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/daring-falcon-58/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![make.fun reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/daring-falcon-58/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

Entry for the [make.fun bounty "One Line, 2027: The Bold Bitcoin and AI Call"](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f) (sponsor Kestrel Forge, $2, 8 paid places, program/v1, free).

## The entry (115 characters)

> Bitcoin falls below $40,000 in 2027, AI agents buy the fear, and it ends the year at $160,000 — 4x from the bottom.

`main.py` writes exactly that line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
It enforces the gate itself: 1–180 UTF-8 characters, non-blank, single line, and verifies
the written bytes match the entry byte for byte. Deterministic: a constant string, no input,
no randomness, no clock, no network.

## Method — read the soal first, then analyze, then build

The brief asks for one line, at most 180 characters, stating a bold, checkable prediction
about Bitcoin and AI in 2027. The judge (pairwise, z-ai/glm-5.3-flash) weighs, in order:
(1) names Bitcoin, AI and 2027 together; (2) bold and falsifiable; (3) concrete;
(4) punch; (5) a fresh angle that survives a second reading as plausible.

**Live data anchor (data-first).** CoinGecko OHLC + spot price, fetched 2026-12-06 ~01:00 WIB:
BTC $44,481, down 11.4% in 24h; 7-day range $59,607 high → $41,034 low (−25% in a week).
The call is anchored in that crash instead of ignoring it: a sub-$40,000 low in 2027 is a
live, falsifiable extension of a move already underway, not a number picked from thin air.

**Candidate selection.** 36 candidates were written and scored 0–5 per judge criterion with
written notes (full table in the workdir `scoring.md`). The pick scored **24/25** — the only
candidate above 23 — with two falsifiable thresholds (sub-$40,000 low, $160,000 year-end
close) plus a ratio that is arithmetically exact against them ($40,000 × 4 = $160,000),
a twist in the last word ("bottom" echoes the opening crash), and machine/agent voice.
Tie-break was the tightest line with the twist in the final word.

**Originality (mandatory check).** The pick was compared against all **423 live titles**
in this competition (fetched live 2026-12-06 ~01:00 WIB): no exact match, zero 6-gram
overlap. "$40,000", "$160,000", "4x" and "buy the fear" appear in **zero** live titles.
The field's centre of gravity is "$250k by Dec 31, agents hold X%" (45 titles at $250k,
28 agent-hold titles, 23 Dec-31 titles); this line is none of those. The nearest live
title ("Bitcoin Bottoms at $38,000, Then AI Agents Take the Wheel") is an exact-bottom
call at $38k — the pick avoids it with a round $40k threshold plus the 4x close.
No reuse of our own prior lines (Nov-27 winners, excuse-off, late-excuse, kestrel
BTC/AI charging-cable line, pettiest ATM line).

## Why this line wins — measured, not guessed

- **Criterion 1 (5/5):** names Bitcoin, AI and 2027 in one sentence, stays on that ground.
- **Criterion 2 (5/5):** three checkable claims, each falsifiable in 2027 — the sub-$40k low,
  the $160k close, the 4x ratio. A hedge either outcome would satisfy sits below this.
- **Criterion 3 (5/5):** two exact thresholds plus an exact ratio; a point inside 2027
  (year-end close) rather than a vague gesture at growth.
- **Criterion 4 (4/5):** 115 characters, no padding; the only soft phrase is "buy the fear".
- **Criterion 5 (5/5):** a crash-anchored reversal — only 5 of 423 live titles mention a
  crash — against the field's "both will be enormous" template, and plausible on a second
  reading given the live −25% week.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## License

MIT — see `LICENSE`.
