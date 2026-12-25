# QC record · Time Warp IX: Civil Rights — 12/24–25/2026

Standard: the VII QC, run headless at **1366×768** with `Skills\time-warp\scripts\sweep_1366.py` and `walk_real.py` (see the VIII
record for what they check), plus the static audit.

## Static
| Check | Result |
|---|---|
| `python build/build.py` | 0 errors; 5 routes, 194 slides (target reachability, ticks, cuts, photos on disk, voice lint) |
| `merge_credits.py` | 123 JPEGs on disk, 113 referenced, 0 missing; 10 unreferenced spares logged |
| `timewarp_audit.py` on each route page | 17/17 required items on all five |
| `quote_check.py <route> research/<route>.md` | green 37/0 unmatched · lewis 44/0 · wallace 39/0 · jackson 33/0 · switzer 82/0 |
| Content scan (slurs, loaded terms, banned voice words) | clean; one "just like" inside a verbatim Jackson quote (allowed) |
| Meme pool | 9 families, 34 GIFs carried from VII; every CUTSCENES family has GIFs |

## Headless sweep, 1366×768, every slide, review mode
| Route | Slides | Photos failing | Box under button | fitBox shrinks | Bad targets | Beacons |
|---|---|---|---|---|---|---|
| green | 38 | 0 | 0 | none | 0 | 0 |
| lewis | 42 | 0 | 0 | lg9 | 0 | 0 |
| wallace | 37 | 0 | 0 | p5 (to 19.5 px), pg1, pg4, pg5, pg7 | 0 | 0 |
| jackson | 38 | 0 | 0 | jg9 | 0 | 0 |
| switzer | 39 | 0 | 0 (zg11, zg12 were 18 px over; facts trimmed, quotes still 82/0) | z20 (19.5 px), zg12 | 0 | 0 |

## Real-mode walk (`walk_real.py`, green)
Clock-in as 99999 → seven decision gates at 10.05–10.08 s → 26 slides to the review slide → one beacon, `game: "Time Warp IX Civil
Rights", status: character_complete, score 100, restarts 0` → done flag set. No page errors.

## Hub
Title "Time Warp IX: Civil Rights", 5 cards with the right names, 34 timeline ticks drawn, year marks 1954–1984, background photo
(March on Washington, portrait orientation) loads and covers.

## Fixes made during QC
1. `build/assets/` missing from the copied build folder; copied from VII.
2. Hardcoded "4 route pages" in the build message → route count.
3. `walk_real.py` START selector matched a timeline label ("Jackson starts"); now selects the clock-in button by role.
4. Switzer's photos were never downloaded by her route writer (Wikimedia rate limiting, then the pause); fetched in a separate
   photos-only pass: 26 scene photos plus the card (City of Boston Archives CC BY 2.0, Daily Item and Patriot Ledger PD-no-notice, LoC, USAF, USMC, NIH); one slot (z6, Hopkinton 1981) falls back to the shared 1935 Kelley photo; period stand-ins are captioned honestly in `images/CREDITS_switzer.md`. Lesson for the skill: AVG's HTTPS scanner breaks certifi (combine with `C:\ProgramData\AVG\Antivirus\wscert.pem`); Commons' API wants a descriptive User-Agent, not a spoofed Chrome one.

## Not tested
A student Chromebook; MP3 playback in the headless run (files verified, played live in VII and VIII).

## Go-live, 12/24 late evening (Pacific)
- Repo `mrjorgensenshistory/Time-Warp-IX-Civil-Rights` created public, Pages enabled (legacy build, main / root), status `built`.
- Live HEAD check: index, five route pages, worksheet PDF, three MP3s, all 113 referenced photos and 34 GIFs → 162 assets, all 200.
- One real run on the live Switzer page as 99999 "Test / Delete Me", Period 4: 25 slides to the review slide, one POST to the ACE
  Game Tracker, price.mp3 playing. The tracker script created `Tracker — Time Warp IX Civil Rights (25-26)` in Drive
  (id `11GsCF9yathxzlYuy6jPfB1sPCRREAK-IfjESzVEd2EQ`). **Mike: delete the 99999 row before class.**
- Live URL: https://mrjorgensenshistory.github.io/Time-Warp-IX-Civil-Rights/
