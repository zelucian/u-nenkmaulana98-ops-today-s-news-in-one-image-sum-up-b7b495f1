# Today's News in One Image — Sunday 6 December 2026

[![make.fun badge](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/zelucian/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/zelucian/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that writes one newspaper-style front page (PNG, 1024×1024)
summing up the world news of **Sunday 6 December 2026**.

## The page

- **Lead:** Isack Hadjar on pole for the season-ending Abu Dhabi Grand Prix.
- **Modi** closes the police chiefs' conference in Tirupati and visits Madurai.
- **Chess:** World Championship Game 10 — Gukesh, trailing 5.5–3.5, has White.
- **The Gambia:** results of Saturday's presidential vote due tonight.
- **Cricket:** Andhra chase a first title against Baroda in the Syed Mushtaq
  Ali Trophy final in Nagpur.
- **DATE CHECK box:** every earlier item mentioned on the page is listed
  with its true date (3–5 December), never headlined as today's news.

Every story names its source and the date 6 December 2026, and every
story was verified against live reporting before the page was drawn.

## How it works

`draw.py` (Pillow) renders the page to `entry.png` at build time.
`main.ts` copies the bundled `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) and
validates the gate caps — PNG magic, at most 1024×1024, at most 1 MiB —
exiting non-zero on failure. No network, no clock, no randomness: two
runs write identical bytes.

```sh
python3 draw.py            # render entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts   # write and validate entry.png
```

## Competition

https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

## License

MIT — see [LICENSE](LICENSE).
