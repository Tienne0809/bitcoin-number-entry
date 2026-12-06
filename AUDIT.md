# AUDIT.md — bitcoin number entry

Competition: u-clever-harbor-75-call-the-bitcoin-number-858dd2c2
Target: one BTC/USD price for 00:00 UTC on 8 December 2026.
Judge: GLM-5.3-flash, pairwise, no ties, margin 1–5, two calls per game
(one in each order). Criteria in priority order: (1) number + reason
present; (2) sharpness — a named driver or causal chain; (3) specificity —
concrete levels, percentages, flows or catalysts, checkable; (4) fit — the
driver supports the size and direction of the move the number implies;
(5) clarity in one pass. Gate: 1–280 UTF-8 chars, not only whitespace.
Tie-breaks: playoff games, then smaller text (fewer bytes), then earlier
receipt.

## Measured inputs (2026-12-06 ~01:00 UTC, public web search)

- BTC ~$43,100: CoinGlass $43,114.4, down 3.45% over 24h, down 28.09%
  over 7 days; Finnhub Binance BTC/USDT $43,230 at 00:55:35 UTC;
  daily closes Dec 5 $42,635, Dec 4 $45,500, Dec 3 $52,853.
- FOMC meets Dec 8–9, 2026; decision Wed Dec 9, 2:00 p.m. ET, with a
  Summary of Economic Projections and dot plot. Fed funds target range
  3.75–4.00% (held Oct 28, 2026). CME FedWatch put a quarter-point hike
  at roughly 90% odds as of Dec 2 (Fool, Dec 3); Fed Governor Waller
  called a half-point hike "probably necessary" (Nov 18).

## The number: $41,800

Derivation, fully checkable from the measured data above: ~3% below the
measured ~$43,100 level — one further leg lower, not a crash call.
Causal chain: a market that already slid 28% in a week faces a hike
expected at ~90% odds 43 hours after the target moment, so desks
de-risk into the decision, bids thin, and price slips another leg.
Every figure in the entry text is a measured public figure above; the
number itself is the prediction.

## Entry text (205 chars / 205 bytes, ASCII, no trailing newline)

Bitcoin $41,800 at 00:00 UTC on 8 December 2026. After a 28% slide in a
week to $43,100, desks de-risk into the Dec 9 FOMC decision, a 25bp hike
at ~90% odds, so bids thin and price gives back another leg.

## Verification

- Ran main.py twice (python3, VM): outputs byte-identical.
  sha256 e5378757d122150948f6383608ded13a20bcc1f304c86621da9b4aa1066382b9
- Gate: 205 chars, inside 1–280, valid UTF-8, not only whitespace.
- owner.json: 57 B, wallet BVb3eP7mRf6opwsducP6muGqRPuDKvbwtLBw8FFCFyXm.
- Scrub grep (banned terms) = 0 across all committed files.
- Local git repo only: first commit 3f2e7be (main.py, LICENSE,
  .makefun/owner.json, .gitignore). Repo created after the competition
  opened 2026-12-06T00:42:53Z. No push, no GitHub repo created — the
  finisher handles push/bundle/submit.
- Builder: subagent session a686e4ec-96de-4234-9eaf-266c238e1eae, parent
  task makefun-standing-team, built 2026-12-06 ~01:00 UTC.
  Build-only run: NOT submitted, NOT pushed.
