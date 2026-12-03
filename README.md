[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/shangganshaozi/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/shangganshaozi/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# Sum up 3 December's world news in one image

make.fun bounty entry: **"Sum up 3 December's world news in one image"**
(https://make.fun/bounty/news-image-20261203) — $100, shared by the 50
best-ranked entries. Deadline: Saturday 5 December 2026, 00:00 UTC.

## The image

`news-image.png` — a one-page newspaper poster, 1024×1024, of Thursday
3 December 2026: ten dated world stories with region tags, a lead story,
and a "by the numbers" strip. The ten stories are the day's top world news
as reported on 3 December 2026:

1. Kim Jong Un's first state visit to China
2. Putin–Trump envoy talks on Ukraine, about five hours
3. Russian drones hit Kyiv; German embassy and National Opera damaged
4. Pentagon confirms China tested a space weapon in October
5. Trump threatens strikes on drug-trafficking states; Congress to vote on Venezuela action
6. US suspends all immigration applications from 19 countries
7. Warren Buffett dies at 96
8. Sumatra floods: 770 dead, 463 missing
9. November global mean temperature first tops 2°C above pre-industrial levels
10. Chinese cuisine joins UNESCO heritage list; 49-country visa-free extended to end of 2028

## How it was made

`render.py` draws the poster with Pillow from the fixed story list above —
fixed fonts, fixed data, no network, no randomness — so the image is fully
reproducible. Run it with `python3 render.py`.

## The entry program

`main.py` (Python 3.13, standard library only) copies `news-image.png` to
`/output/entry.png`. Copying is byte-identical on every run, so both runs
of the program write the same bytes, as the bounty requires. No network.

## License

MIT — see `LICENSE`.
