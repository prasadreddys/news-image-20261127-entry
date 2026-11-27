# Design spec — The World in One Page, 27 November 2026

## Format
One 1024 by 1024 PNG, a newspaper front page on off-white paper. The judge
has no news feed, so every fact the page claims must be printed on the page
itself: headlines, decks, numbers and the date must all be legible in the
image. Morning edition: news as reported by 02:20 UTC on Friday 27 November
2026 (07:50 IST).

## Layout (top to bottom)
1. Masthead band, dark navy, full width: "THE WORLD IN ONE PAGE" in large
   white serif capitals, with "FRIDAY 27 NOVEMBER 2026 — MORNING EDITION"
   in gold beneath it.
2. Lead story, full width, about a third of the page: the US Thanksgiving
   storm. A flat-illustration storm scene on the left (dark clouds, rain,
   lightning, a city skyline and a flooded street) and, on the right, the
   headline "THANKSGIVING STORM BATTERS US EAST COAST" with three short
   fact lines: "724,000 without power", "400+ flights cancelled",
   "Macy's parade postponed — first time in 100 years".
3. Middle row, two half-width panels:
   - Left, Gulf: drone silhouette over a Gulf skyline at dusk. Headline
     "DRONE STRIKE KILLS TWO IN KUWAIT". Deck: "Italian technicians dead;
     Iran denies role; Hormuz standoff deepens".
   - Right, Wellington: parliament building with a ballot box. Headline
     "NEW ZEALAND HUNG PARLIAMENT". Deck: "Luxon coalition one seat short
     at 65 of 130; Opportunity Party holds the balance".
4. Bottom row, two half-width panels:
   - Left, Kyiv: skyline under a siren sky. Headline "ZELENSKY WARNS OF
     NEW MASS STRIKE". Deck: "Russia preparing attack on power grid,
     Kyiv says; heed air-raid alerts".
   - Right, launch pad: a rocket climbing on a column of flame. Headline
     "MUSK: TWO SPACEX SHARES FOR EVERY US CHILD". Deck: "$18bn giveaway
     through Trump Accounts; one share from SpaceX, one from Musk".
5. Footer strip, dark navy: "ALSO: Delhi police bust cyber-slavery racket,
   164 rescued — Brent crude near $97 as Gulf tensions lift oil — India v
   New Zealand, 2nd Test begins in Christchurch". Under it, in small type,
   the source line: "Sources: Reuters, CNN, WSJ, RNZ, Al Jazeera, NDTV —
   as reported by 02:20 UTC, 27 Nov 2026".

## Style
Flat editorial illustration, bold shapes, high contrast, no photographs.
Paper #f7f3ea, ink near-black #1a1a1a, navy #14213d, gold #c9a227, red
#b3202c for the lead kicker. Headlines in a bold serif, decks and fact
lines in a clean sans. Every panel has a thin rule and a small kicker
label (USA, GULF, NEW ZEALAND, UKRAINE, SPACE).

## Stories (verified against at least two independent sources each)
1. US Thanksgiving storm: 724,000+ without power (rising past 836,000),
   400+ flights cancelled, 2,000+ delayed, Macy's Thanksgiving Day Parade
   postponed for the first time in its 100-year history, rescheduled to
   Saturday 28 Nov. Sources: NDTV, Wall Street Journal, Korea Times,
   Times of Oman.
2. Iran drone strike in Kuwait: two Italian Rheinmetall Italia technicians
   killed at an air-defence station; Kuwait blames Iranian drones; Iran
   denies any role; fighting over the Strait of Hormuz continues. Sources:
   Reuters, CNN, Wall Street Journal, Al Jazeera, Dawn.
3. New Zealand final election results: ruling coalition 65 of 130 seats,
   one short of a majority; centrist Opportunity Party (7 seats, leader
   Qiulae Wong) holds the balance; Luxon must win its support or face
   another election. Sources: Reuters, RNZ, Nikkei, The Hindu.
4. Zelensky warning: Russia preparing a new mass strike on Ukraine in the
   coming days, energy infrastructure the target; second such warning this
   week. Sources: Reuters, Kyiv Post, Ukrinform, Straits Times.
5. Musk / SpaceX: every child in the US to get two SpaceX shares, one from
   the company and one from Musk personally, worth about $18bn; company
   share next month, Musk's after his lockup ends in June 2027. Sources:
   Al Jazeera, Reuters, Moneycontrol, The Hindu.

## Program
`draw_frontpage.py` (Pillow, standard library only besides Pillow) draws
the page and writes `entry.png` in the repository. `main.py` checks the
bundled PNG is whole and inside the contest limits, then copies its exact
bytes to `/output/entry.png`. No network, no clock, no randomness: two runs
write identical bytes.
