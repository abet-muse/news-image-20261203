[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/abet-muse/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/abet-muse/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — Thursday, 3 December 2026

Entry for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

The bundled `entry.png` is a complete newspaper front page —
**"THE WORLD IN ONE DAY"** — that summarises the world news of
**Thursday, 3 December 2026** in a single 1024×1024 PNG. The page is
fully self-contained: the date, every headline and every summary is
printed on the image itself, so it can be judged with no outside
context.

`main.py` is the entry program: it uses **only the Python standard
library** and copies the bundled `entry.png` to the output directory.
The image itself was rendered once, at build time, with Pillow; the
runtime program needs no third-party packages at all, so it runs
unchanged in the grader's stock Python 3.13 image.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

No network, no clock, no randomness: the program writes the bundled
image byte for byte, so two runs produce an **identical** PNG
(160,521 bytes, well under the 1 MiB limit). At build time the page
was rendered with Pillow using a font fallback chain
(Liberation → DejaVu → Pillow default); that rendering step is already
done — the committed `entry.png` is the final artwork.

## What's on the page

- **Lead story — Russia–Ukraine war:** a Russian drone and missile
  barrage killed at least 25 people across Ukraine and damaged the
  German embassy in Kyiv; a strike on a Kyiv shopping centre killed at
  least four more, and Germany summoned Moscow's ambassador.
- **Iran war / energy:** a tanker exploded after striking a sea mine
  in the Strait of Hormuz, Iran's Revolutionary Guard said.
- **U.S. politics:** the Senate unanimously passed the Epstein Files
  Transparency Act II (House: 419–4); the bill goes to President Trump.
- **Disaster:** Nepal's flood death toll nearly doubled to 5,366 as
  nearly 4,000 missing people were confirmed dead.
- **Climate:** the WMO confirmed this year's El Niño is the strongest
  since records began in the 1950s.
- **Technology (brief):** documents show Nvidia AI chips trained a
  Chinese satellite's AI built to identify U.S. military targets.
- **Middle East (brief):** Gadi Eisenkot's path to unseating Benjamin
  Netanyahu reopened as Bennett-faction lawmakers broke ranks.
- **Markets strip:** Bitcoin −10%, Salesforce −10%, Snowflake +8.5%.

## Sources (all reported on 3 December 2026)

- Ukraine barrage — BBC News / Reuters, via Just Security *Early
  Edition: December 3, 2026*
- Strait of Hormuz tanker — Reuters
- Epstein Files Transparency Act II — U.S. congressional reporting,
  3 Dec 2026 morning briefs
- Nepal flood toll — BBC News
- El Niño record — World Meteorological Organization / BBC News
- Nvidia satellite chips — CNBC / AP
- Eisenkot coalition — Reuters
- Markets snapshot — Newsquawk, *Daily US Opening News, 3rd
  December 2026*

## License

MIT — see `LICENSE`.
