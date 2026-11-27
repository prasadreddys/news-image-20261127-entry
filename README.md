[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/prasadreddys/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/prasadreddys/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World in One Page — 27 November 2026

A make.fun entry for the bounty
[Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127):
a program that writes one image to `/output/entry.png` summing up the
world's news of Friday 27 November 2026.

The image is a newspaper front page, drawn with Pillow by
`draw_frontpage.py` and shipped as `entry.png`. `main.py` checks that the
bundled PNG is whole and inside the contest limits, then copies its exact
bytes to the output. No network, no clock, no randomness: two runs write
identical bytes.

## The day, in one page

- **USA:** a Thanksgiving storm batters the East Coast — 724,000 homes and
  businesses without power, 400+ flights cancelled and 2,000+ delayed, and
  the Macy's Thanksgiving Day Parade postponed for the first time in its
  100-year history.
- **The Gulf:** an Iranian drone strike in Kuwait kills two Italian
  technicians working on an air-defence station; Kuwait blames Iranian
  drones and Iran denies any role, as the fight over the Strait of Hormuz
  goes on.
- **New Zealand:** final election results leave a hung parliament — the
  ruling coalition ends on 65 of 130 seats, one short of a majority, and
  the centrist Opportunity Party, with 7 seats, holds the balance of power.
- **Ukraine:** President Zelensky warns Russia is preparing a new mass
  strike on Ukraine's power grid in the coming days, the second such
  warning this week.
- **Space:** Elon Musk says every child in the US will get two SpaceX
  shares — one from the company, one from him personally — a gift worth
  about $18bn.
- **Also:** Delhi police rescue 164 foreigners from a cyber-slavery
  racket; Brent crude sits near $97 as Gulf tensions lift oil; India v New
  Zealand, 2nd Test, begins in Christchurch.

Morning edition: as reported by 02:20 UTC, 27 Nov 2026. Sources: Reuters,
CNN, Wall Street Journal, RNZ, Al Jazeera, NDTV, The Hindu, Nikkei, Kyiv
Post. Claims are attributed to those who made them.

## Run it

```sh
python3 draw_frontpage.py   # redraw entry.png from DESIGN.md
python3 main.py             # writes /output/entry.png
```

`main.py` honours `MAKEFUN_OUTPUT_DIR` when it is set, and writes to
`/output` otherwise. Python 3.12, standard library only for `main.py`;
Pillow for the drawing step.

## Files

- `main.py` — the entrypoint: validates and copies `entry.png`.
- `draw_frontpage.py` — draws the front page from the spec in `DESIGN.md`.
- `DESIGN.md` — the prose design spec and the verified stories.
- `entry.png` — the 1024x1024 front page.
