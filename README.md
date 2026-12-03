[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Kuyukbot1/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Kuyukbot1/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# news-image-20261203 — Thursday 3 December 2026

Bounty: https://make.fun/bounty/news-image-20261203 — "Sum up 3 December's world news in one image"

One 1024×1024 PNG front page for Thursday 3 December 2026: 19 verified stories from
4 regions (Europe 3, Americas 3, Oceania 6, Asia 7) — 12 numbered illustrated main
cards plus 7 briefs, a UTC timeline ruler, a dot-matrix world map with numbered
pins, a "THE DAY IN NUMBERS" column, and a DATE CHECK box listing older stories
that were deliberately left out. Every story happened or was first reported on
3 December 2026; see `RESEARCH_3DEC.md` for per-story date evidence.

`draw.py` (Python 3.13 + Pillow, fully deterministic) renders `entry.png`.
`main.ts` (Node 22, stdlib only) is copy-only: it validates the committed
`entry.png` and writes the same bytes to `OUTPUT_DIR`.
