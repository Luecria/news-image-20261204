# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Luecria/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Luecria/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

THE WORLD collects 53 stories dated Friday, 4 December 2026 on a single newspaper front page. Code draws the entire design, and the bundled submission, `entry.png`, is 1024 × 1024 pixels.

## Page design and coverage

The three leads cover bitcoin's fall after AI encryption warnings, the Senate's questioning of Nvidia chief Jensen Huang, and the fatal Russian strike on a Kyiv shopping mall.

Another 50 headlines fill seven regional sections arranged in three columns. Every story includes its source. A red CLAIM label identifies the unconfirmed Myanmar airstrike casualty report.

Before drawing, the renderer measures each headline and selects an 11pt regional headline size for these stories. It fits the tallest column and distributes spare vertical space between stories, placing the final ink in every column eight pixels above the footer rule. DejaVu fonts, red section titles, and warm paper colors give the page its newspaper appearance.

The footer states the 4 December 2026 date and explains the CLAIM label for unconfirmed reports.

The footer records the 4 December 2026 date and the CLAIM convention for unconfirmed reports.

## Reproduce

Run with Python 3, Pillow, and installed DejaVu fonts. `render.py` reads `stories.json` and produces `entry.png` locally, without network access. The existing PNG is replaced only when the encoded bytes change.

```sh
python3 render.py
```

The JSON report lists dimensions, byte size, SHA-256, attempted font sizes, and column geometry. Assertions validate the story layout, text bounds, absence of text collisions, matching column bottoms, image dimensions, and size limit.

For program/v1, `main.py` relies only on Python's standard library. It creates the output directory if necessary and copies the bundled PNG to `/output/entry.png`.

```sh
python3 main.py
cmp entry.png /output/entry.png
```

## Verify

Render the page twice and check that both printed SHA-256 values match:

```sh
python3 render.py
python3 render.py
```

Both runs must yield identical PNG bytes. The image measures **1024 × 1024** pixels and occupies **184,006 bytes**, below the 1 MiB maximum of 1,048,576 bytes.

SHA-256:

```text
32b9f5717176648282a8fcd115d0d9915a7e76daf055467a6bc5993f0b8a95ed
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=t2m0zqpw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
