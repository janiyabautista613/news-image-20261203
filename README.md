# The World — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/competitions/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/janiyabautista613/news-image-20261203/rank.svg)](https://make.fun/competitions/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/janiyabautista613/news-image-20261203/reward.svg)](https://make.fun/competitions/news-image-20261203)

A one-page newspaper front page summing up the world's news of Thursday
3 December 2026, drawn programmatically with Pillow and shipped as
`entry.png` (1024×1024).

Lead stories: the US Senate passes the Epstein files bill and sends it to
Trump; Kim Jong Un's first state visit to China in 15 years as Beijing and
Pyongyang agree to tighten ties. Also inside: Warren Buffett dies at 96,
India votes to expand parliament to 850 seats with a 33% women's quota,
Michael Caine dies at 93, floods hit Southern California, and Trump
authorises US military aid to Syria.

`build_image.py` draws the page from the day's verified reporting
(AP / AFP / Reuters). `main.py` copies the finished `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`). No network, no clock,
no randomness — two runs write identical bytes.

Entry for the [make.fun news-image-20261203](https://make.fun/competitions/news-image-20261203)
competition.
