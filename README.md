# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Luecria/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Luecria/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A single front page brings together 53 stories dated Friday, 4 December 2026. The newspaper is titled THE WORLD and is rendered entirely in code. Its bundled submission, `entry.png`, measures 1024 × 1024 pixels.

## Page design and coverage

Three lead stories introduce the page: the bitcoin fall following AI encryption warnings, the Senate questioning of Nvidia chief Jensen Huang, and the deadly Russian strike on a Kyiv shopping mall.

Below them, 50 headlines appear in seven regional sections across three columns. Each story carries a source attribution. The Myanmar airstrike casualty report has the page's red CLAIM label to distinguish unconfirmed reporting.

The renderer measures the headlines before painting them. It chooses an 11pt regional headline size for this dataset, fits the tallest column, and shares the available space between stories. All three columns finish with their last ink eight pixels above the footer rule. DejaVu type, red section headings, and a warm paper background complete the layout.

The footer records the 4 December 2026 date and the CLAIM convention for unconfirmed reports.

## Reproduce

Use Python 3 with Pillow and the installed DejaVu fonts. The story data lives in `stories.json`; `render.py` reads it and builds `entry.png` locally without network access. It replaces the image only if the newly encoded PNG differs.

```sh
python3 render.py
```

The renderer prints a JSON report containing the image dimensions, byte count, SHA-256, font trials, and column measurements. Its assertions check the story layout, text bounds, text collisions, aligned column bottoms, dimensions, and file-size limit.

For the program/v1 contract, `main.py` uses only Python's standard library to create the destination directory and copy the bundled image to `/output/entry.png`.

```sh
python3 main.py
cmp entry.png /output/entry.png
```

## Verify

Render twice and compare the SHA-256 values printed by both runs:

```sh
python3 render.py
python3 render.py
```

Both runs must produce the same PNG bytes. The final image is **184,006 bytes**, below the 1 MiB limit of 1,048,576 bytes, and measures **1024 × 1024** pixels.

SHA-256:

```text
32b9f5717176648282a8fcd115d0d9915a7e76daf055467a6bc5993f0b8a95ed
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=t2m0zqpw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
