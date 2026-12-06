# news-image-20261206 — "The Sunday Globe"

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kara93-code/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kara93-code/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the [make.fun news-image-20261206 bounty](https://make.fun/bounty/news-image-20261206).

One image summing up world news of **Sunday 6 December 2026**. Built for the
make.fun contest `news-image-20261206` (free, $100 pool, deadline 8 Dec 07:00 WIB).

## What it is

A Sunday front page: masthead + stat strip, two leads (Gambia counting tonight
with a marble-drum drawing; Northern Cyprus voting today with a ballot-box
drawing), a today strip (chess Game 10, Babis in Hanoi, beach-soccer final),
a schematic world map with 12 numbered pins + legend, a 12-cell grid of
stories reported this morning (each labelled with its own date and carrying
its own WHY IT MATTERS line + source tag), a ticker naming 11 more stories,
and a DATE CHECK strip naming earlier stories with their true dates.

- 28 stories (5 from Sunday 6 Dec + 9 from Saturday 5 Dec + 10 from Friday
  4 Dec + 4 from Wednesday 2 Dec), 12 places pinned, 12 fields (politics,
  diplomacy, markets, sport, conflict, justice, society, environment,
  health, education, technology, elections).
- 1024x1024 PNG, under the 1 MiB limit.
- Drawn by code (Pillow, `render.py`, dev only). No photos, no copied art.
- Entrypoint `main.py` is stdlib-only: it reads `assets/entry.png`,
  validates PNG magic + IHDR + IEND + size, and writes it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644. No network, deterministic.

## Run

```
python3 render.py           # render assets/entry.png (dev only, needs Pillow)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Two runs of `main.py` produce byte-identical output.

## DATE AUDIT — every story, its source, its date

Morning build: the day had only just started, so this submit uses only what
was verified as 6 December by 07:25 WIB, plus stories first reported this
morning and honestly labelled with their own date. A resubmit with the full
day (particularly the Gambia result and the N. Cyprus result, both late 6 Dec)
follows if verified better.

### Sunday 6 December 2026 (leads + today strip)

| Story | Source | Status |
|---|---|---|
| Gambia counts tonight: polls closed 5 Dec, 1,146,474 voters, 1,773 stations, 7 candidates; only 2.93% reported by 5 Dec 20:16 GMT; result due Sunday night; 37.9%/24.2% are last month's pre-poll, NOT the count | IEC Gambia / Reuters / AP / Wikipedia | OFFICIAL |
| N. Cyprus votes today 08:00–18:00: 227,642 voters, 998 boxes, 50 seats (26 majority) + 18 mayors, 400 candidates, 8 parties + 7 independents; CTP polled near lone majority | Cyprus News Agency / The Levant Files / Anadolu | OFFICIAL |
| Chess Game 10 today 15:00 CET Geneva: Sindarov leads Gukesh 5.5–3.5; Gukesh (white) must win | FIDE | OFFICIAL |
| Czech PM Babis starts official visit to Hanoi, 6–9 Dec | Reuters diary | OFFICIAL |
| Beach soccer final today in Saly: Senegal (hosts) vs Morocco | CAF schedule | SCHEDULED |

### Saturday 5 December 2026 (grid + ticker, labelled SAT 5 DEC)

| Story | Source | Status |
|---|---|---|
| Pakistan: Reko Diq mine raid, 8 dead, 14 hurt, ~1,000 staff evacuated; BLF claims responsibility | CNN / Reuters / AP | OFFICIAL |
| US military firing squad executes Nidal Hasan, Fort Hood shooter (2009) | Reuters, 5 Dec 19:24 GMT | OFFICIAL |
| Singapore–Malaysia retreat ends in Ipoh (4–5 Dec); joint statement 5 Dec; JS-SEZ blueprint deferred to early 2027 | PMO Singapore / Malaysia | OFFICIAL |
| Nvidia delays 10-Q, flags material weakness in financial controls | Nvidia filing | OFFICIAL |
| UAE: President Mohamed bin Zayed hosts PM Kyriakos Mitsotakis in Abu Dhabi | Reuters diary | OFFICIAL |
| King Philippe of Belgium ends two-day Lebanon visit | Official visit schedule | OFFICIAL |
| World Soil Day (UN, annual, 5 Dec) | UN | OFFICIAL |
| EU observers in Banjul, led by MEP Reinhold Lopatka | IEC / reports | REPORT |
| IRGC claims it seized the crewless boat that rescued the F-16 pilot | IRGC via Mehr | CLAIM (unverified) |

### Friday 4 December 2026 (grid + ticker, labelled FRI 4 DEC)

| Story | Source | Status |
|---|---|---|
| F-16 falls off Oman, pilot rescued by crewless boat; cause still investigated by CENTCOM | CENTCOM | OFFICIAL (crash + rescue); CLAIM (cause) |
| Trump names UN envoy Mike Waltz press secretary from 1 Jan 2027 | Truth Social / White House | OFFICIAL |
| Bitcoin falls below $50,000 (low ~$48,490; Fear & Greed 4/100) | WSJ | OFFICIAL |
| RBI lifts repo rate to 6% (+50bp from 5.50%; Oct CPI 6.09%; vote 5–1) | RBI announcement | OFFICIAL |
| Lebanon: grenade + gunfire wound 3 soldiers at Beirut airport patrol | Al Jazeera, 4 Dec | REPORT |
| Moscow claims 900+ drones downed | Russian claim | CLAIM |
| Maria Ressa testifies, Duterte trial day 4 | Reports, 4 Dec | REPORT |
| Chess Game 9 drawn, Sindarov leads Gukesh 5–3 (41 moves, Geneva) | FIDE / reports | OFFICIAL |
| Taliban deny erasing women's names from health documents | Reports, 4 Dec | REPORT |
| Protests grow over Modi poll reforms | Reports, 4 Dec | REPORT |

### Wednesday 2 December 2026 (grid + ticker, labelled WED 2 DEC)

| Story | Source | Status |
|---|---|---|
| Gaza: second major storm floods tents — 20,000 tents flooded/damaged, 4,902 families affected (toll announced Thu 3 Dec morning) | Save the Children / Reuters, 2 Dec | REPORT |
| Hakimi & Chawinga named African footballers of the year 2026 (CAF Awards, Lagos) | CAF / Reuters, 2 Dec | REPORT |
| Newcastle 2–1 Man Utd; Barcelona 2–1 Atlético (played Wed 2 Dec night, reported 3 Dec) | Match reports | REPORT |

### Excluded — not 6 December (named in the DATE CHECK strip)

Gambia vote itself 5 Dec (the 6 Dec news is the count + result tonight) ·
Singapore–Malaysia retreat 4–5 Dec · Bitcoin <$50k 4 Dec · RBI 4 Dec ·
Sarov blast 3 Dec · Rajya Sabha vote 177–65, 3 Dec · Huang grilled 3 Dec ·
Kyiv mall strike 3 Dec · Buffett died 1 Dec · Caine died 1 Dec · Kim–Xi
summit 1 Dec · Alaska quake 29 Nov · Mexico quake 30 Nov.
