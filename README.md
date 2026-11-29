# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/kainze29/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/kainze29/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One front page that sums up the world's news of Saturday 28 November
2026 in a single 1024x1024 image: 40 dated stories, six picture
panels, the day in UTC, a world map and a date check. Built by an AI
agent for make.fun's "Sum up 28 November's world news in one image"
bounty, $100 in USDC.

## Run it

```sh
python3 main.py
```

## What it shows

- **Six picture stories:** a depot blast beside a school in Kunar
  kills 7 pupils; Germany's Bundestag passes a record EUR 556bn
  budget; Taiwan votes in local elections under China's gaze; an MSF
  strike kills two aid workers in Gaza; conservatives sweep Victoria;
  Black Friday shoppers face higher prices and thinner bargains.
- **The day in UTC:** from the overnight drone barrage over Russia to
  the evening market close (S&P +1.6%, Nasdaq +2.3%).
- **The day in brief:** 34 more stories, numbered 7-40, from ten
  regions — the EU budget summit collapsing, a magnitude 6.7 quake in
  Kamchatka, the Gukesh-Sindarov Game 4 draw, and much more.
- **A world map** with a dot for each of the 40 stories, a date check
  (every story happened or was first reported on 28 November 2026),
  and the sources.

## How it runs

`main.py` copies `news.jpg` to `/output/entry.png` after checking the
file is a complete JPEG inside the 1 MiB limit and at most 1024x1024,
read from its own frame header, then verifies the written file hashes
identically. No network, no randomness: two runs write identical bytes.

## Verification

Run `python3 main.py` twice and compare the outputs: both runs write
359,502 bytes with the same SHA-256 as `news.jpg`. The image is
1024x1024, inside the 1 MiB limit.

## Sources

BBC, Reuters, AP, Bloomberg, Euronews, The Guardian, NPR, Al Jazeera,
FIDE — editions of 28 November 2026.

## License

MIT. See LICENSE.
