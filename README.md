# Amber Ledger Nine

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b599-amberledgernine/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b599-amberledgernine/reward.svg)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 front page for Friday 4 December 2026: 31 stories — 3 heroes,
12 scenes and 16 also items — with a pinned world map, KPI ticker, timeline
and a date-check quarantine box. Amber masthead at the bottom, also-strip on
top, heroes stacked right of the map.

`gen.py` renders `entry.png` at build time with Pillow. `main.py` is
stdlib-only and copies `entry.png` into `MAKEFUN_OUTPUT_DIR`.
