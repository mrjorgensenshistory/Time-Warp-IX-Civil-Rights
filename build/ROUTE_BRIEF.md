# Time Warp IX: Civil Rights (1957–1984) — route-writer brief (2026-12-24)

You are writing ONE route of a five-route history game for 11th-grade US History at ACE (write "ACE"). Never fetch athletic.net.
The student IS the real person, in strict first person, present tense. Wrong choice = GAME OVER with a meme, and the life
restarts from slide 0. Finishing a route posts a completion row to a tracker. The graded work is a paper worksheet.
The class watches an integration-of-football documentary (likely "Against the Tide," 2013) this unit: Jackson's route must NOT replay the Sept 12, 1970 game; he watches it from the stands in one story slide and the route is about recruiting, 1971–73 and the locker room.

## Mike's three rules (every slide, no exceptions)
1. DECISIONS. Exactly 7 `decision` slides per route, about one every 2–3 slides, real forks the person really faced. Each decision has
   2–3 buttons. At least one button is `good=True` (what really happened). 1–2 forks per route may be "both good" (two things that both
   really happened or were both defensible) — name them in your header comment. Every wrong button targets a `gameover` slide.
2. PICTURES. A real period photograph (`photo=`) on EVERY slide including intro, review, end (game-overs inherit the decision's photo;
   you may still give them one). Public domain only (LoC, NARA/NHHC, DoD, Commons PD). Download them yourself into `images/` as
   `<routeid>_<slug>.jpg`, max width 1600 px, JPEG quality ~82 (use Pillow). Also make `images/card_<routeid>.jpg`, a 700×700 square
   crop of the person (or a documented scene from their life if no PD portrait exists; say so). Log EVERY file in
   `images/CREDITS_<routeid>.md`: file, what it shows, source, catalog ID, URL, rights.
3. ALL TRUE. Real documented events only. Dialogue only from the person's recorded words: wrap verbatim recorded speech in `<q>…</q>`
   and their own written/memoir words in `<em>…</em>`. Never put invented words in quotes. Anything not confirmed against a primary
   source gets `<!-- VERIFY -->` in the route file header list AND the slide's `lines` stay factual-hedged ("the record says…").
   Do not re-argue the atomic-bomb decision (a separate Weigh the Evidence does that); do not re-litigate "what Washington knew" about
   Pearl Harbor (a separate History Mystery does that). Keep it personal.

4. (Civil Rights only, Mike's rule) GAME-OVERS come only from the player's own strategy mistakes (answering back, quitting, breaking nonviolent discipline, taking the easy school, stopping the race), NEVER from violence done to the player, and no violence is played for laughs. The player is never anyone enforcing segregation. Slurs shouted at the person are referenced ("the word they shout"), never printed.

## Your source
The research memo for your figure is in `research/<figure>.md`. Read it fully and read `THEME_*.md` in the repo root. Use them. You may fetch more from the same sources if you need a photo or a line.

## Route file: `build/routes/<routeid>.py` — copy the exact shape of `build/ROUTE_EXAMPLE.py` (Time Warp VI's Henderson route)
```python
ROUTE = dict(id="<routeid>", name="<Full Name>", short="<SURNAME>", color="<from engine.ROUTE_COLORS>", music="<titans.mp3|price.mp3>",
             role="<where · one-line hook>", years="<start>–<end>", portrait="card_<routeid>.jpg")
S=[]; add=lambda **k: S.append(k)   # then add(...) per slide; SLIDES = S at the end
```
Slide keys: `id` (prefix with the route letter: green g0,g1…, game-overs gg1…; lewis l…/lg…; wallace p…/pg…; jackson j…/jg…; switzer z…/zg…),
`type` (intro|story|decision|gameover|review|end), `year` (kicker text, e.g. "DECEMBER 7, 1941 · 7:55 A.M."), `title`, `photo`,
`lines` (3–5 short lines; strict first person present; no analogies; these words are banned: imagine, it's like, just like,
similar to, the lesson is, as you can see, historians believe), `terms` (≤2 `("TERM","plain definition")`), `tick` (a TIMELINE id
below), `sfx` (one of wind|bank|camera|pen|whistle, use sparingly), `log` (the chronicle line the slide adds), `buttons`
(`dict(text=,target=,good=True,log=)`; game-over buttons are `dict(text="Try Again (Back to Start)", target="BACK")`),
game-over only: `cut` (one of brass|panic|paper|gavel|clock|blank|tackle|broke|dust), `back` (the decision id), `fact`
("What really happened: …" one or two sentences, factual).

Shape: ~27–29 non-gameover slides: intro → stories/decisions → `review` slide (id ends the chronicle; `buttons=[dict(text="What really
happened →", target="<end id>")]`) → `end` slide. The END slide's FIRST line must be exactly of the form
"Your route ends here: <YEAR>." then 2–3 lines of later biography, then `buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")]`.
Route-end years: Green 1958 (graduation; Lost Year, Michigan State, Labor Dept, Gold Medal in the end slide), Lewis 1966 (leaves SNCC chair; Congress, Medal of Freedom, 2020 in the end slide), Wallace 1970 (Senior Day and the Tennessean interview; law professor, 2004 jersey, 2017 in the end slide), Jackson 1973 (national title; NFL, Super Bowl in the end slide), Switzer 1984 (the Los Angeles Olympic women's marathon; 2017 Boston at 70 in the end slide). Every route must `tick` the shared `all` crossings that fall inside its own years (read engine.TIMELINE) and all of its own route-owned ticks.

TIMELINE ids: see `TIMELINE` in build/engine.py (read it; use only ids that exist there).

Test content anchors (where your route touches one, match it): Brown v. Board 1954 overturned separate but equal; Little Rock 1957: Faubus's Guard, Eisenhower's 101st Airborne; Montgomery boycott 1955–56; sit-ins Feb 1960 nonviolent direct action; Freedom Rides 1961 tested bus desegregation; Birmingham 1963; March on Washington Aug 28, 1963; Civil Rights Act July 2, 1964; Selma Mar 7, 1965 → Voting Rights Act Aug 6, 1965; Black Power 1966; MLK Apr 4, 1968; Title IX June 23, 1972.

Tone: facts, no editorial, no slurs (period slurs in quotes get cut with "..." and a header note). Deaths and burns stated plainly.
Comedy lives only in game-overs (the meme does it; the game-over lines stay dry).

## Difficulty (Mike, 12/24: the VII routes "feel tons easier" than his PowerPoints)
Wrong buttons must be PLAUSIBLE: a thing a sensible person in that spot might really do (a documented alternative, what a comrade did,
what the rules said to do), not the obviously cowardly or passive option. Never make the right answer the only brave-sounding button.
Put at least two decisions per route where the historically right choice reads as the cautious or unglamorous one. Button order is
shuffled by the engine; keep button lengths similar so length is not a tell.

## Check your work
`python build/build.py --only <routeid>` must print 0 errors for your route (targets, reachability, ticks, cuts, photos exist, voice
lint). It writes `<routeid>.html` and `content/<routeid>_route.md`; leave both. Do not edit engine.py or build.py. Do not touch other
routes' files. Do not write images/CREDITS.md (the integrator merges the per-route files).

## Report back (end of your reply)
Decision list (7) with the both-good forks named; game-over count; slide count; the VERIFY list; the photo count and any photo you
could not find PD (and what you used instead); any quote you used that is WORDING UNVERIFIED.
