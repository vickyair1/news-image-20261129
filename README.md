# The World in One Image — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/vickyair1/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/vickyair1/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

Sum up 29 November's world news in one image — a newspaper front page for
Sunday 29 November 2026: Spain votes in a snap election, the Davis Cup final
in Bologna, day three of the Christchurch Test, chess game 5 in Geneva, and
the Netanyahu–Eisenkot talks, plus 28 briefs, a numbers strip, a region
tally and the day's clock. 40 stories, every one dated to 29 November;
Saturday's news is named in the DATE CHECK box instead of being carried.

Bounty: [Sum up 29 November's world news in one image](https://make.fun/c/news-image-20261129)

## The entry

- `entry.png` — the front page, 1024×1024, drawn in code (no photos, no network)
- `main.ts` — the program: copies `entry.png` to `/output/entry.png` (Node 22, standard library only)
- `draw_frontpage.py` + `data29.py` — the generator: the 40 stories, the layout, and the drawing code

Run it locally: `python3 draw_frontpage.py entry.png`, then
`mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.
