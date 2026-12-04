[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/abet-muse/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/abet-muse/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — Thursday, 3 December 2026

Entry for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

The bundled `entry.png` is a complete newspaper front page —
**"THE WORLD IN ONE DAY"** — that summarises the world news of
**Thursday, 3 December 2026** in a single 1024×1024 PNG. This is the
**full-day edition** (v2): twelve stories in a three-tier hierarchy —
one lead, five secondary stories and six world briefs — including the
U.S. market close and the day's late developments. The page is
fully self-contained: the date, every headline and every summary is
printed on the image itself, so it can be judged with no outside
context.

**v3 (round 3)** is a presentation pass over the same twelve verified
stories and figures: the masthead sub-line now carries quantitative
coverage metadata ("12 stories · 6 regions"); the lead gains a
three-bullet **Key Points** block; a framed **The Day in Numbers**
callout highlights six of the day's key figures (25 killed in the
Ukraine barrage; Nepal toll 5,366; House vote 419–4; S&P 500 close
7,405.98; Bitcoin −10%; WTI crude $84.32); the World Briefs block is
framed with a clear header, hairline rules separate the tiers, and
the markets strip uses bold asset names with ▲/▼ direction triangles.

**v4 (round 4)** is another presentation-only pass over the same
twelve verified stories and figures: explicit light vertical rule
dividers now separate the two secondary-story columns (and the two
World Briefs columns), with consistent hairline rules between every
secondary row and brief item, so each story reads as a distinct
module; each of the five secondary stories now opens with a bold
location dateline drawn from its own content (Strait of Hormuz,
Washington, Kathmandu, Riyadh, Geneva); and **The Day in Numbers**
box gets a cooler light-gray fill with a heavier dark border for
stronger contrast against the cream page. No facts or figures changed.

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
(210,630 bytes, well under the 1 MiB limit). At build time the page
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
- **Saudi Arabia:** Saudi defences intercepted a Houthi missile over
  Riyadh, debris injuring four; another Houthi strike killed Syria's
  navy chief and three other officers.
- **Climate:** the WMO confirmed this year's El Niño is the strongest
  since records began in the 1950s.
- **Technology (brief):** documents show Nvidia AI chips trained a
  Chinese satellite's AI built to identify U.S. military targets; CEO
  Jensen Huang faced senators over chip smuggling.
- **Middle East (brief):** Gadi Eisenkot's path to unseating Benjamin
  Netanyahu reopened as Bennett-faction lawmakers broke ranks.
- **India (brief):** the Rajya Sabha passed bills 177–65 to expand
  the legislature and redraw the electoral map.
- **Haiti (brief):** police and coast guard, backed by Salvadoran
  troops, retook a power plant and coast-guard HQ in Carrefour from
  gangs.
- **Ethiopia (brief):** parliament approved a shift to a presidential
  system; PM Abiy Ahmed plans to become president in April 2027.
- **Europe (brief):** Denmark signed a declaration with France to
  cooperate on nuclear deterrence.
- **Markets strip (U.S. close):** S&P 500 7,405.98 +0.06%, Dow
  51,156.87 −0.20%, Nasdaq 24,773.02 +0.34%; Bitcoin −10%,
  Salesforce −10%, Snowflake +8.5%, WTI crude $84.32 −3.1%,
  gold +2.2%.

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
- Riyadh Houthi strike / Syria navy chief — AFP via France 24 / AP
- India Rajya Sabha bills — world morning news roundup, 3 Dec 2026
- Haiti Carrefour operation — UPI / Miami Herald
- Ethiopia presidential system — Reuters
- Denmark–France nuclear deterrence — Reuters
- Markets snapshot — Newsquawk, *Daily US Opening News, 3rd
  December 2026*; U.S. index closes and WTI/gold — AP closing
  market data, 3 Dec 2026

## License

MIT — see `LICENSE`.
