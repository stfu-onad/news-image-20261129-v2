# THE WORLD TODAY — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/stfu-onad/news-image-20261129-v2/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/stfu-onad/news-image-20261129-v2/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[View the bounty on make.fun](https://make.fun/bounty/news-image-20261129)

One-page newspaper summing up the world's news of Sunday 29 November 2026,
for the make.fun bounty `news-image-20261129`.

## The image

- **Lead:** a blast beside a school in Asadabad, Kunar, Afghanistan, kills 10
  and wounds 110, most of them children, after a mining-explosives depot
  explodes beside classrooms.
- **In brief:** Spain votes in a snap election; the KMT wins Taiwan's local
  elections and the nuclear referendum passes; two tankers hit mines and burn
  near Hormuz; UK net migration falls to 77,000, its lowest since 1997;
  Gukesh–Sindarov draw a fourth straight game, 2–2; a tribunal rejects
  Argentina's bid to halt Sea Lion oil drilling off the Falklands. Also:
  Myanmar airstrikes, a M5.0 quake off Los Angeles, and Macy's 100th parade.

## Files

- `entry.png` — the newspaper, 1024×1024, drawn by `draw.py`
- `draw.py` — Pillow script that composes the page (masthead, hero photo,
  headlines, briefs, footer)
- `hero.webp` — the generated hero photo of the damaged school in Kunar
- `main.ts` — the entry program: copies `entry.png` to `/output/entry.png`
  (Node 22, standard library only) and checks the gate's picture limits

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The program runs twice and writes the same bytes both times (verified
locally, sha256 `eeaa207005dc3baea050fe57529e2523f9245c8d0b7b5311ae2dbe2c744b7fa9`).

## Sources

News verified against reporting published 29 November 2026 (AP/CNN, Reuters
schedule, ChessBase/Chess.com, and same-day news roundups).
