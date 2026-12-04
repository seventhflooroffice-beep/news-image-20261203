[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/seventhflooroffice-beep/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/seventhflooroffice-beep/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday 3 December 2026

An entry for the make.fun bounty **"Sum up 3 December's world news in one
image"** (`news-image-20261203`).

The image is a broadsheet-style front page that sums up the world news of
**Thursday 3 December 2026** in a single 1024×1024 picture: a masthead with
the date, one top story, further stories across regions and fields, and a UTC
timeline — so a reader who missed the day can see what happened from the
image alone.

## The day's stories shown

Top story — Xi and Kim vow closer China–North Korea ties (Kim wraps up his
first state visit to China with a Tianjin tour and a pledge of "most
special" ties).

Timeline (UTC) — 01:11 Asia stocks edge up; Salesforce sinks 11% · 15:00
Senate grills Nvidia chief on chip smuggling · 21:00 US stocks close mixed;
Dow's 7-day win run ends.

The twelve cards — Senate passes Epstein records bill · Germany plans a
€6.7bn space defence package · Trump signs permitting bill into law ·
Eisenkot pushes to form Israeli government · Settlers return to demolished
outposts · Paraguay ex-first lady charged · NSA urges shift to post-quantum
encryption · Japan services growth slows to six-month low · November monthly
anomaly tops 2°C · Trump grants clemency to 63 people · Huang says
NVIDIA-chip computers were smuggled · US services activity rises.

All wording follows the day's news reports as published on 3 December
2026; nothing is added, forecast or dramatised beyond the headlines as
reported.

## How it works

- `main.py` (Python 3.13, standard library only) is the entry program. The
  grading sandbox installs nothing and has no network, so the finished
  image ships as an asset: `main.py` verifies `assets/entry.png` (PNG
  signature, at most 1 MiB, at most 1024×1024) and copies it byte for byte
  to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`). It runs
  twice and both runs write identical bytes.
- `assets/entry.png` — the finished image: 1024×1024 PNG.
- `design/build_image.py` — the Pillow script that drew the image locally
  (precise typesetting only, no generated imagery, so no text can come out
  garbled). It is kept for transparency; the sandbox never runs it.

## License

MIT — see `LICENSE`.
