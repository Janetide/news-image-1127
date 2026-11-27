# The World in One Page — 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Janetide/news-image-1127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Janetide/news-image-1127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up Friday 27 November 2026: 43 stories — 3 illustrated
headlines, 10 illustrated cards, a numbered world map, region stats, a
numbers bar, a UTC timeline, a date check and 30 briefs — drawn with a
deterministic Python script and handed in by a small Node program.

## Why one page

A reader who missed the day should be able to tell what happened from the
image alone. The front page leads with the day's three biggest stories —
the Thanksgiving storm that cancelled 400 US flights, Zelensky's warning of
a new mass strike, and Musk's $18bn gift of SpaceX shares to every American
child — then spreads the rest across regions and fields, from Britain's
100,000 reservists to a tanker sunk off Ibiza and gold's rebound from a
one-year low. Every story carries the outlet that reported it.

## What's in here

- `entry.png` — the front page, 1024×1024, drawn by `draw27.py`
- `main.ts` — validates the PNG (magic, 1024×1024, ≤1 MiB) and copies it
  to `/output/entry.png`; run it twice and the bytes match
- `draw27.py` — the drawing script, fixed seed, no clock, no network
- `make_ad.py` + `ad.png` — the referral ad for the page
- `index.html` — the page that shows the image and the ad

## Run it

```sh
python3 draw27.py        # redraws entry.png, byte-identical every time
npx tsc main.ts          # or run with a TypeScript runner
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```
