# The World in One Day — Saturday 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b480-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b480-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

One 1024x1024 sheet summarising Saturday 5 December 2026: 30 numbered
stories, 13 pictured, a 7-number KPI strip, a world map whose pins match
the story numbers, an ALSO list (14-30) and a DATE CHECK box that keeps
4 December finals out of today's leads.

Every item is status-labelled on the image: CONFIRMED, REPORTED or CLAIM.
Disputed items (the Hormuz F-16 cause, the Kaniv dam) are labelled CLAIM,
never asserted, and the Fort Hood execution is shown as scheduled.

## How it runs

- `gen.py` renders `entry.png` at build time with PIL.
- `main.py` is standard-library only; it copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (default `out/`).

## Layout

Dark teal masthead with the full date, red ticker, KPI strip, three hero
cards with WHY lines, ten pictured cards, DATE CHECK strip, then the map
and the two-column ALSO panel above a status-legend footer.
