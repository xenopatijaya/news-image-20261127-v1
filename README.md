# Friday 27 November 2026 in one front page

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/xenopatijaya/news-image-20261127-v1/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/xenopatijaya/news-image-20261127-v1/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for [make.fun — "Sum up 27 November's world news in one image"](https://make.fun/c/news-image-20261127) (`news-image-20261127`, $100, top 50 paid).

## What it is

One 1024×1024 front page — **THE WORLD, Friday 27 November 2026** — built
from the day's news as it stood on Friday morning (UTC): 23 stories across
6 regions, 6 illustrated leads, a big-numbers strip, 14 numbered briefs,
a pin map, a DATE CHECK box, and a clock strip.

Leads: New Zealand's final election count (due 2pm NZDT, ~400,000 special
votes, coalition 67/131); EU summit day two in Brussels (Ukraine 2027 money,
2028–34 budget); chess Game 4 in Geneva (Gukesh–Sindarov 1–1); Black Friday;
Tehran blaming Kyiv for a "false flag" over the Kuwait strike; the
Thanksgiving nor'easter rolling into Friday (500,000+ without power).

Every story was checked twice against its source date. The DATE CHECK box
names the trap stories we left out — the Kuwait strike, Gaza strikes, Bank of
Korea hike, Depardieu ruling, Ibiza tanker, Bangkok refinery fire, Musk's
SpaceX shares, Kim's nuclear vow, Ebola passing 12,000, the UK migration
low, the Macy's move, Tamil Nadu's paternity leave — all 25–26 November,
not Friday.

## How it runs

`main.py` (Python 3, standard library only) copies the committed `entry.png`
to `/output/entry.png`. The image itself is drawn at build time by `draw.py`
(PIL); nothing is drawn, fetched, or computed at run time, so both grader
runs write byte-identical output.

```sh
python3 draw.py          # rebuild entry.png (deterministic)
env -i python3 main.py   # grader-style run, writes /output/entry.png
```

## Sources

Reuters, BBC, NZ Herald, Fox News, Newstalk ZB, ThePrint, Khaleej Times,
Manila Bulletin — all stories dated Friday 27 November 2026.
