# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Trungtran1945/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Trungtran1945/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Sum up Saturday 5 December 2026's world news in one image. An offline, deterministic program writes one PNG to `/output/entry.png`. The image is a careful, sourced summary of the day's world news; facts are taken from verified reporting and not invented. No network is used; two runs write identical bytes. The image is at most 1 MiB and 1024x1024.

## Run it

```sh
python main.py
```

The program reads the committed `news.png` next to `main.py` and writes `/output/entry.png`. Set `OUTPUT_DIR` to write elsewhere (default `/output`).

## Rebuild the image (optional, build-time only)

Rendering needs Python + Pillow and a system font; not needed to run the entry.

```sh
python tools/build_news_image.py
```

## Tests

```sh
python -m unittest test_main
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=mbgn3z4m&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
