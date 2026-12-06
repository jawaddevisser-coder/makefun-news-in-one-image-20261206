# The World in One Day — Sunday 6 December 2026 (37 stories, 9 regions)

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/jawaddevisser-coder/makefun-news-in-one-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/jawaddevisser-coder/makefun-news-in-one-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that writes ONE image (PNG, 1024×1024) summing up the world news
of Sunday 6 December 2026, like a newspaper front page: the day's biggest
stories, each with a short headline, a sentence or two of sourced fact, and
a small drawn scene.

## The page

- **Lead story:** a US F-16 down near the Strait of Hormuz, with the
  Pentagon probing friendly fire — reported 6 Dec 2026.
- **37 stories across 9 regions** (Middle East, Europe + Ukraine, North
  America, South Asia, East Asia, Southeast Asia, Africa, Sport,
  Markets + Tech), each with a specific number wherever the reporting
  gives one: 15 killed in Kyiv in two days, 600,000+ Russian troops
  killed per MI6, 26 dead in a Fujian tunnel fire, 1.1M Gambia voters,
  Bitcoin below $42,000.
- **A numbers strip** of the day's six biggest figures, a UTC timeline,
  a **DATE CHECK** box that honestly labels the six big stories carried
  from 4–5 Dec and names three older stories deliberately left out, and
  a **HOW SURE** legend (Confirmed / Reported / Claimed) so the reader
  can tell verified fact from an unverified claim.
- Every story is sourced and dated; the full source list is in
  `SOURCES.md`.

## Run it

```sh
python3 main.py
```

Stdlib only — no Pillow, no network, no timestamps, no randomness.
`main.py` renders the poster with a hand-written 5×7 bitmap font and a
small PNG encoder in `render.py`, and writes `out/entry.png`
(or `/output/entry.png` when `/output` exists). Re-running produces
byte-identical output (verified: three runs, same sha256).

## Files

- `main.py` — entry point, writes `entry.png`
- `render.py` — poster data, bitmap font, canvas, PNG encoder
- `entry.png` — the rendered page (1024×1024, RGB PNG)
- `SOURCES.md` — per-story source, date and confidence
- `ANALYSIS.md` — competitor analysis that decided this build
- `CHECK.md` — local verification results

## Bounty

[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
