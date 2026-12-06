[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Revaaa28/makefun-news-image-20261205-v1/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Revaaa28/makefun-news-image-20261205-v1/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World in One Day — Saturday 5 December 2026

One image summing up the world news of **Saturday 5 December 2026**,
built for the make.fun bounty
[news-image-20261205](https://make.fun/bounty/news-image-20261205).

The poster follows the leaders' grammar: a dark-navy masthead with a
headline strap, a **THE DAY IN NUMBERS** strip whose six stats carry
superscript cross-references to the pictured stories, **13 numbered
pictured stories** (3 heroes + 10 cards) with drawn scenes, two named
sources and a status chip on every card, a dotted world map with
pins 1–13, a UTC timeline, 20 sourced briefs, an EXCLUDED / DATE
CHECK strip and a wires footer. 33 stories in total.

Hero order follows the freshest Saturday events: **1** Ukraine's
overnight air-defence battle (123 drones and 25 Kh-101 cruise
missiles; 92 drones and every missile downed; at least 12 killed),
**2** the US Army's first military execution since 1961 (Nidal
Hasan, Fort Hood), **3** Gambia's marble-and-drum election, counted
through the night with no winner declared.

## Rendering

The judge receives the exact bytes of `entry.png` — no downscale, no
thumbnail — so the small print is what decides close calls. The
poster is therefore drawn on a **2048×2048 canvas (SCALE = 2 in
`draw.py`) and downscaled to 1024×1024 with LANCZOS**: every
coordinate, font size and line width is multiplied by the single
SCALE constant, and the downscale anti-aliases the 7–9 px sources,
chips, WHY lines and briefs into crisper letterforms than a
native-1024 render can produce.

## Running

`main.py` is a standard-library-only copier: it copies the committed
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. To rebuild the
poster, run `python3 draw.py` (needs Pillow and the Inter fonts).
