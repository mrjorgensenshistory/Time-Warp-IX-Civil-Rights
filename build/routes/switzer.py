# -*- coding: utf-8 -*-
# Route Z — Kathrine Switzer, Syracuse → Boston bib 261 → Title IX → the 1984 Olympic women's marathon (finished the race, then rewrote who gets to run)
# Sources (see research/switzer.md): kathrineswitzer.com, "1967 Boston Marathon: The Real Story" (her memoir excerpt on her own site) =
# every <em>…</em> below; Syracuse University 'Cuse Conversations podcast, Episode 172, Dec 2, 2024, full transcript PDF
# (https://news.syr.edu/wp-content/uploads/2024/12/Kathrine-Switzer-Podcast-Transcript.pdf) = every <q>…</q> below unless noted;
# University of Lynchburg magazine, Oct 9, 2019 (her Lynchburg talk, quoted as <q>); BAA official history page (the 4:20 estimate);
# NBC Sports On Her Turf, Apr 17, 2022 (the 1972 eight and their times); Nixon Library almanac, June 23, 1972; History.com (Title IX
# sponsors, 1978 compliance); EdWeek June 12, 2012 (NFHS participation figures); marathonguide.com, Lovett, Olympic Marathon ch. 25
# (the IOC chronology); AIMS, Martin 2008 (Avon editions); Wikipedia (dates only: Gibb, Kuscsik, Semple, Avon International Marathon).
# Semple's words appear only as she quotes them (her site; the podcast). Nothing is said by anyone that is not in those two sources.
# Bobbi Gibb ran Boston first (1966, unnumbered); Switzer is "the first woman to run Boston with a number." Nina Kuscsik did the AAU
# legislative work that opened 1972; the route says so. Semple is kept human (1968 and 1974 photos; the 1973 kiss; her forgiveness).
# Rule 4: game-overs come only from her own strategy mistakes (quitting, running unnumbered, going outlaw, stopping to argue, taking
# a sponsor's money without the plan or the data), never from the grab. No slurs appear in her record of these years; none are printed.
# Decisions (7): z3 Arnie's test (prove 26 in practice / run unnumbered like Gibb / drop the marathon for the 10-milers) ·
# z5 the entry (enter under the rules as K.V. Switzer / jump in unnumbered / write to the director asking permission) ·
# z8 Semple's grab (run with the numbers / hand him the numbers and run on unnumbered / stop and argue the rule book) ·
# z10 the press truck (BOTH GOOD: "slow down, forget about time, just finish" AND "finish on my hands and knees"; wrong = step off at
# Wellesley and come back next year) · z13 the AAU (sit out the suspension and change it from inside / run outlaw / turn in the card) ·
# z20 Avon, 1977 (take the business plan to Avon / keep training for the sub-3:00 so performances prove it / take one race's sponsor
# money without the series plan) · z22 the IOC, Feb 1981 (BOTH GOOD: present the Avon participation-sponsorship-media data AND lean on the
# IAAF recommendation plus the ACSM medical statement; wrong = wait for the federations to carry it to the September session).
# Difficulty: the historically right choice reads as the cautious one at z3 (take the test instead of going now), z10 (slow down),
# z13 (sit out the suspension) and z22 (the data, not the speech); wrong buttons are documented alternatives (Gibb's unnumbered run,
# the sit-down protesters' confrontation, waiting for the federations, a one-off sponsorship).
# <!-- VERIFY --> list (not fixed by a primary source, or sources conflict):
#   z6  741 entrants in 1967 — her site only; the BAA page gives no number (the line says "about 740")
#   z7  the mile of the grab — her site "about mile four"; CBS Boston "about two miles, in Ashland"; the line says "in the first miles, near Ashland"
#   z11 Gibb's 1967 time 3:27:17 — Wikipedia (Gibb); the BAA page gives Switzer's 4:20 as her own estimate
#   z13 the AAU's grounds for her expulsion — memoir, unread; the line gives only her own loaded words ("sat out my little time")
#   z15 "Semple presented her 1972 trophy" — Wikipedia only; the line hedges ("the record says")
#   z15 the fall-1971 AAU rule change and the 10-minute separate start — Wikipedia (Kuscsik) and NBC Sports 2022 (secondary)
#   z17 Title IX statutory text — standard 20 U.S.C. §1681 wording, not re-fetched from govinfo
#   z17 participation figures 294,015 girls / 3,666,917 boys (1971–72) and 3.2 million girls (2010–11) — EdWeek 2012 quoting NFHS
#   z18 1973 as the year of the start-line kiss — Sky Sports 2021 and Newsweek 2017 agree; "six years" after 1967 fits
#   z19 the 1974 New York race date (Sept 29) and the heat — race calendar and one SI piece
#   z21 London Aug 3, 1980 "closed central London streets" — AIMS 2008 and her Sky Sports 2021 words; the first London Marathon was March 1981
#   z23 the 9–1 vote — her words (podcast) and Lovett; AIMS and the Olympic Museum give no count
#   z24 Andersen-Schiess's last lap — described only as Switzer describes it (ESPNW 2012; Yankee 2022)
#   z26 Semple's death date March 10, 1988 and her hospital visit — Wikipedia (Semple); Newsweek 2017 for her words
# Quotes marked WORDING UNVERIFIED in the memo (items 16, 60, 97; Cloney's 1967 lines; Semple's "oversight") are NOT used.

ROUTE = dict(
    id="switzer", name="Kathrine Switzer", short="SWITZER", color="#C9A0DC", music="price.mp3",
    role="Boston, bib 261 · finished the race, then rewrote who gets to run", years="1966–1984",
    portrait="card_switzer.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- Fall 1966: Syracuse
add(id="z0", type="intro", year="SYRACUSE, NEW YORK · FALL 1966", title="KATHRINE SWITZER", photo="switzer_syracuse_campus.jpg",
    lines=["I am Kathrine Switzer. I am 19 years old, a transfer student in journalism at Syracuse University. My father is an Army officer; I grew up in Virginia.",
           "At my last college, Lynchburg, the coach put me in the mile on the men's track team. I finished last, in just under six minutes, and he gave me a varsity letter.",
           "Here there is nothing to join. <q>There were no intercollegiate sports at Syracuse for women. None.</q> <q>They had 25 sports for men.</q> All of them with scholarships.",
           "I run anyway. I have run a mile a day since I was twelve years old."],
    terms=[("INTERCOLLEGIATE SPORTS", "teams that compete against other colleges; in 1966 Syracuse had 25 for men and none for women")],
    buttons=[dict(text="Begin", target="z1")])

add(id="z1", type="story", year="1959 → SPRING 1966", title="A MILE A DAY", photo="switzer_lynn_roadrace_1976.jpg",
    lines=["I wanted to be a cheerleader. My father said no: <q>life is to participate, not to spectate and you shouldn't cheer for other people, people should cheer for you.</q> He told me to run a mile a day for the new girls' field hockey team.",
           "We measured seven laps of the yard. <q>No, no, no, go slow. It's not about fast, it's about finishing the job.</q> When I did it he said, <q>Yeah, now you do it every day.</q>",
           "This spring a runner at Lynchburg told me a woman had finished the Boston Marathon. She hid in the bushes near the start and ran without a number. <q>Well, that's interesting. A woman has done it, and she ran pretty well.</q>",
           "Her name is Bobbi Gibb. The race officials say she was never in their race."],
    terms=[("MARATHON", "a 26-mile, 385-yard road race; in 1966 the Amateur Athletic Union let women race no farther than a mile and a half")],
    log="1966 — I hear a woman has run Boston without a number. Bobbi Gibb. Obviously women can do it.",
    buttons=[dict(text="Continue", target="z2")])

add(id="z2", type="story", year="FALL 1966 · DRUMLINS", title="THE MAILMAN WHO RAN BOSTON", photo="switzer_marines_1978.jpg",
    lines=["I ask the track coach if I can run with the men's cross-country team. He says it is against NCAA rules, but I may work out with them at the Drumlins golf course if I want. As I leave I hear him laugh: <q>I think I got rid of that one.</q>",
           "<q>No, I'm going to show up. He said I would be welcome, I'm going to show up.</q> The men say, <q>Wow, we'd never had a girl before, this is great.</q>",
           "The one who falls in beside me is not a student. Arnie Briggs is about 50, the university mailman, a volunteer coach, and he has run the Boston Marathon fifteen times. He runs with me every night.",
           "It is Syracuse. The nights go to thirty below. We run ten miles in sweatsuits through the blizzards, and he tells me Boston stories the whole way."],
    terms=[("NCAA", "the National Collegiate Athletic Association, the body that ran men's college sports; its rules had no place for a woman on a men's team")],
    log="Fall 1966 — The coach laughs. I show up anyway. Arnie Briggs, the mailman, runs with me every night.",
    buttons=[dict(text="Continue", target="z3")])

add(id="z3", type="decision", year="WINTER 1966–67", title="\"NO DAME EVER RAN THE BOSTON MARATHON!\"", photo="switzer_runner_1984a.jpg",
    lines=["One night I say it out loud: I want to run Boston. Arnie stops. <em>No dame ever ran the Boston Marathon!</em> I tell him a woman did, last April. He does not believe it.",
           "<em>Why not? I'm running 10 miles a night!</em> He is absolutely convinced that women are too weak and too fragile, even though we are running together every night.",
           "Then he makes an offer. <q>I'll tell you what, if you show me in practice that you can run Boston, I will take you.</q> Twenty-six miles, in training, before the race, or no race.",
           "April is three months away."],
    buttons=[dict(text="Take his test. Run the full 26 miles in practice first, then Boston.", target="z4", good=True,
                  log="Winter 1967 — Arnie's test: prove 26 miles in practice, and he will take me to Boston."),
             dict(text="Skip the test. Do what Gibb did: go to Boston and jump in from the bushes.", target="zg1"),
             dict(text="Drop the marathon. Keep the ten-mile nights; enter a women's race instead.", target="zg2")])

add(id="zg1", type="gameover", cut="tackle", back="z3",
    lines=["I go to Boston alone, hide in the forsythia, and jump into the pack. No coach, no number, no plan past the start.",
           "Hopkinton to Boston is 26 miles. Ten miles a night is not 26. The hills outside Newton make the point for me."],
    fact="What really happened: she took Arnie's test. Three weeks before the race they ran 26 miles together in practice, and she asked for five more. Gibb's unnumbered run had already been made in 1966; the officials simply said she was never in the race.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="zg2", type="gameover", cut="clock", back="z3",
    lines=["I let it go. The longest sanctioned race for a woman in 1967 is a mile and a half. I enter one. It is over in nine minutes.",
           "Arnie keeps running his Bostons. Nobody at Syracuse remembers the girl who turned up at Drumlins."],
    fact="What really happened: she did not drop it. The AAU's limit for women was 1.5 miles, so the only way to run a marathon was to run the men's one. She took the test and trained for Boston.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="z4", type="story", year="LATE WINTER 1967", title="THIRTY-ONE MILES", photo="switzer_runner_1984b.jpg",
    lines=["<em>Hot damn, I thought, I have a coach, a training partner, a plan, and a goal: the biggest race in the world—Boston.</em>",
           "Three weeks before the race we run the test: the full 26 miles, Arnie and I, on the roads outside Syracuse.",
           "<em>As we came down our home stretch, it felt too easy, so I suggested that we run another five-mile loop.</em> Thirty-one miles.",
           "<em>When we finished, I hugged him ecstatically—and he passed out cold.</em> When he comes to, he says I can go to Boston."],
    log="March 1967 — The test: 31 miles. Arnie passes out at the end. I am going to Boston.",
    buttons=[dict(text="Continue", target="z5")])

add(id="z5", type="decision", year="MARCH–APRIL 1967", title="THE ENTRY FORM", photo="switzer_caricatures_1957.jpg",
    lines=["Arnie will not take me as a stowaway. <q>You're a card-carrying member of the Athletic Federation, you've got to sign up for the race.</q>",
           "<em>We checked the rule book and entry form; there was nothing about gender in the marathon.</em> No line for it. Nothing.",
           "The fee is $3. The form wants an AAU number, a doctor's fitness certificate, and a signature. I have signed my name K.V. Switzer for years; my father misspelled it on my birth certificate, and I like the initials.",
           "Bobbi Gibb is going to run again this year, unnumbered, from the bushes."],
    terms=[("AAU", "the Amateur Athletic Union, the body that governed American amateur running and issued the cards and race numbers")],
    buttons=[dict(text="Enter under the rules: the $3, my AAU number, the certificate, signed K.V. Switzer as always.", target="z6", good=True,
                  log="April 1967 — I enter under the rules as written: $3, my AAU number, signed K.V. Switzer. Nothing on the form asks my sex."),
             dict(text="Skip the form. Run it Gibb's way, without a number, from the bushes at the start.", target="zg3"),
             dict(text="Write to the race director first, say I am a woman, and ask to be allowed in.", target="zg4")])

add(id="zg3", type="gameover", cut="blank", back="z5",
    lines=["I run without a number. I finish. The officials say what they said about Gibb: no woman was in the race.",
           "No number means no record, no rule tested, and nothing for anyone to change."],
    fact="What really happened: she entered officially. <em>I filled in my AAU number, plunked down $3 cash as entry fee, signed as I always sign my name, 'K.V. Switzer.'</em> The numbered entry is what made 1967 a test of the rule rather than a stunt the officials could deny.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="zg4", type="gameover", cut="paper", back="z5",
    lines=["I write to the Boston Athletic Association and ask permission as a woman. The answer is the answer they gave Gibb in 1966: the rules do not allow it.",
           "Now my name is on a letter saying no. Arnie takes the train to Boston without me."],
    fact="What really happened: she did not ask. In 1966 the race director had already written Gibb that women could not run and that the AAU limit was a mile and a half. Switzer's position was that the form and rule book said nothing about gender, so she filled them in as written.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- April 19, 1967
add(id="z6", type="story", year="APRIL 19, 1967 · HOPKINTON · NOON", title="BIB 261", photo="switzer_boston_1981.jpg", sfx="whistle", tick="1967-boston",
    lines=["Patriots' Day. Freezing rain, sleet, snow. <em>Oddly, the weather didn't concern me; we'd trained five months in weather like this.</em>",
           "Arnie and Tom collect our packets. Mine says 261. About 740 runners are entered. There is no qualifying time; anyone with a card and $3 is in.",
           "I keep my gray sweatsuit on over the burgundy shorts and top and <em>pinned my numbers on my sweatshirt and not my burgundy top.</em> I keep my lipstick. <em>I always wear lipstick. What's wrong with that?</em>",
           "The gun. Arnie is on one side of me, Tom Miller, my boyfriend, a hammer thrower, on the other. <em>I wasn't running Boston to prove anything; I was just a kid who wanted to run her first marathon.</em>"],
    terms=[("BIB", "the numbered cloth a runner pins on; it shows the runner is an official entrant")],
    log="April 19, 1967 — Hopkinton, sleet, bib 261 pinned to my sweatshirt. The gun.",
    buttons=[dict(text="Continue", target="z7")])

add(id="z7", type="story", year="APRIL 19, 1967 · THE FIRST MILES", title="THE PRESS TRUCK", photo="switzer_semple_1968.jpg", sfx="camera",
    lines=["A mile and a half in, the press truck finds us. Photographers lean off the back. A woman with a number. They shoot and shoot.",
           "Behind the truck is the officials' bus. On it is Jock Semple, the race manager, a Glasgow-born trainer who has run this race on a shoestring for years and has chased unofficial runners off his course before.",
           "In the first miles, near Ashland, <q>I heard these shoes behind me.</q> <q>I turned and there was Jock Semple.</q>",
           "He has me by the sweatshirt and is clawing at the numbers. <em>Get the hell out of my race and give me those numbers!</em> Arnie: <em>Leave her alone, Jock. I've trained her, she's okay, leave her alone!</em> Semple: <em>Stay out of this, Arnie!</em> He bats Arnie aside."],
    log="Mile 2 to 4 — Semple comes off the bus and grabs for my numbers. Arnie is knocked aside.",
    buttons=[dict(text="Continue", target="z8")])

add(id="z8", type="decision", year="APRIL 19, 1967 · ASHLAND", title="HE HAS THE NUMBERS IN HIS HAND", photo="switzer_kelley_semple_1969.jpg",
    lines=["The fiercest face I have ever seen is a foot from mine. I am terrified and embarrassed at the same time. The cameras are two yards away and still shooting.",
           "He wants the numbers. He is the race manager. My AAU card is in my pocket.",
           "I can give him 261 and keep running the way Gibb runs, with nothing pinned on. I can stop and tell him there is nothing about gender on his own entry form. Or I can run."],
    buttons=[dict(text="Keep the numbers on and run.", target="z9", good=True,
                  log="Ashland — I keep 261 pinned on and run."),
             dict(text="Unpin 261, hand it to him, and keep running unnumbered.", target="zg5"),
             dict(text="Stop. Show him the entry form: nothing on it asks my sex.", target="zg6")])

add(id="zg5", type="gameover", cut="blank", back="z8",
    lines=["I hand him 261. He has what he came for. I keep running, unnumbered, and finish, and the record says what it said about Gibb: no woman ran.",
           "The photographs show a woman giving up her number."],
    fact="What really happened: she kept the numbers on. <em>I wished Tom was not there, I wished I was not there</em>, but she ran. She said later that <q>if I had walked off the course, this would be a ha-ha moment</q>; the numbered finish is what could not be denied.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="zg6", type="gameover", cut="gavel", back="z8",
    lines=["I stop on the road to argue the rule book with the race manager. He is not reading. His hands are on the numbers.",
           "While I stand there making my point, he gets them. The pack goes by. The photographs show a woman standing still."],
    fact="What really happened: she did not stop. Tom Miller knocked Semple off the course, Arnie shouted <em>Run like hell!</em>, and she ran. She made the rule-book argument later, in print and to the AAU, not on the road.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="z9", type="story", year="APRIL 19, 1967 · MILES 4 TO 6", title="\"RUN LIKE HELL!\"", photo="switzer_runner_geoffsmith_1984.jpg",
    lines=["Tom hits him. A cross-body block, the hammer thrower's whole weight, and Semple goes down on the roadside. Arnie yells, <q>Run like hell!</q> I do, in tears.",
           "<em>I wished Tom was not there, I wished I was not there.</em> <em>I was not grateful for the 'save.'</em>",
           "The press truck comes alongside. <q>What are you trying to prove? When are you going to quit?</q> I say, <q>I'm not trying to prove anything, I'm just here to run.</q> They keep asking.",
           "<q>I felt like I really did want to go drop out, I just wanted to go hide, I felt so ashamed and embarrassed and they were humiliating me.</q> Then my father's voice: <q>Honey, when you start something, you better finish it.</q>"],
    log="Mile 4 — Tom flattens Semple. \"Run like hell!\" The press truck asks when I will quit.",
    buttons=[dict(text="Continue", target="z10")])

add(id="z10", type="decision", year="APRIL 19, 1967 · THE PRESS TRUCK", title="\"WHEN ARE YOU GOING TO QUIT?\"", photo="switzer_runner_1984c.jpg",
    lines=["Twenty miles to go. Sleet. The photographers will not leave. Arnie is faltering. I am sick with shame.",
           "He says, <em>Well, the first thing is to slow down! Forget about time, just finish!</em>",
           "I say, <q>I'm going to finish this race in my hands and my knees if I have to because everybody's telling women they can't do it and then they pull opportunities away from them so we can't prove otherwise.</q>",
           "The newspapers are already being written. Some will say the woman did not finish."],
    buttons=[dict(text="Slow down. Forget about time. Just finish.", target="z11", good=True,
                  log="Mile 6 — I slow down and forget about time. Just finish."),
             dict(text="Finish it, on my hands and knees if I have to.", target="z11", good=True,
                  log="Mile 6 — I will finish this race on my hands and knees if I have to."),
             dict(text="Step off at Wellesley. Come back next year, trained, with the rule settled first.", target="zg7")])

add(id="zg7", type="gameover", cut="clock", back="z10",
    lines=["I step off at the halfway mark. The papers print what they were going to print anyway: the woman did not finish.",
           "Nobody settles the rule for me over the winter. Next April the rule is the same, and so is the bus."],
    fact="What really happened: she finished, in about 4 hours 20 minutes. <em>If I quit, nobody would ever believe that women had the capability to run 26-plus miles.</em> <em>If I quit, it would set women's sports back, way back, instead of forward.</em>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="z11", type="story", year="APRIL 19, 1967 · HEARTBREAK HILL TO BOSTON", title="NOT SPECIAL, JUST LUCKY", photo="switzer_boston_finish_1984.jpg",
    lines=["The miles go by in the sleet. I am angry all the way to Heartbreak Hill. Then I am not. <q>I forgave the official someplace around 21 miles when I didn't have any emotions left, I realized he was a product of his time, that was his problem, and that I was going to have to make some changes in his attitude and other attitudes.</q>",
           "<em>I wondered why other women didn't run, thinking that they just didn't get it.</em> <em>My folks and Arnie had given me this chance, and it dawned on me that I was not special after all; just lucky.</em>",
           "<q>I realized that, if these women had the opportunity, just the opportunity, that's all they needed.</q> <q>I'm going to be a better athlete, get my credibility together here, prove myself, play by their rules, whatever they are, and change those rules.</q>",
           "I finish. One of the men says our time was about 4:20. I had no watch. Bobbi Gibb finished nearly an hour ahead of me, again without a number. <em>I've stepped into a different life, I thought.</em>"],
    log="April 19, 1967 — Mile 21: I forgive him. Finish, about 4:20. Play by their rules, then change the rules.",
    buttons=[dict(text="Continue", target="z12")])

add(id="z12", type="story", year="APRIL 19–23, 1967", title="THE PHOTOGRAPHS", photo="switzer_semple_1974.jpg", sfx="camera",
    lines=["At the finish the reporters are waiting. <em>Are you a suffragette?</em> <em>Huh? I thought we got the right to vote in 1920!</em> Will I run again? <em>I'm going to run for the rest of my life!</em>",
           "One tells me the AAU will ban our club. <em>Then we'll change the name of our club.</em>",
           "The next morning the pictures from the press truck are in the papers: an official clawing at a girl's numbers, the hammer thrower swinging. April 20, 1967, they run across the country and around the world.",
           "Some papers, the New York Times among them, print that I did not finish. I phone them. <q>Hey, you made a mistake here, how about a little reprint, just correction? I just want you to know I finished the race.</q> They print a Sunday feature. Fan mail comes. Hate mail comes. <q>I just threw away the hate mail.</q>"],
    terms=[("SUFFRAGETTE", "a woman who campaigned for the vote; American women won it in 1920, 47 years before this race")],
    log="April 20, 1967 — The photographs run worldwide. The Times says I did not finish. I phone them.",
    buttons=[dict(text="Continue", target="z13")])

# ---------------------------------------------------------------- 1967–1971: the AAU
add(id="z13", type="decision", year="1967", title="EXPELLED", photo="switzer_semple_coin_1976.jpg",
    lines=["Semple disqualifies me. The AAU expels me. The rule stands: women's sanctioned races stop at a mile and a half, and no woman runs in a men's-division race. Boston is a men's-division race.",
           "Gibb will keep running Boston unnumbered every April. One road is to tear up the card and race wherever I like; the AAU cannot ban what it does not sanction.",
           "Or I can serve the suspension, come back inside the federation, and start pushing from there, meeting by meeting."],
    terms=[("SANCTIONED RACE", "a race the AAU approved; running an unsanctioned one could cost an amateur her card")],
    buttons=[dict(text="Sit out the suspension. Come back inside the AAU and change the rule from within.", target="z14", good=True,
                  log="1967 — I sit out my time with the AAU, come back in, and work the rule from inside."),
             dict(text="Go outlaw. Run every men's race I can without a number until they give up.", target="zg8"),
             dict(text="Turn in the card. Run on my own, outside the federation, for good.", target="zg9")])

add(id="zg8", type="gameover", cut="tackle", back="z13",
    lines=["I run unnumbered everywhere. Each finish is a story for a day and a line the officials cross out the next.",
           "In 1971 the women's distance rule is rewritten inside the AAU, at a meeting I am not allowed into."],
    fact="What really happened: <q>Sat out my little time with the Athletic Federation, came back, took a leadership role and decided I would make change from within which you need to do.</q> The rule was changed from inside, by petition, in the fall of 1971.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="zg9", type="gameover", cut="paper", back="z13",
    lines=["I mail back the card. No card, no entries, no voice at the meetings, no seat when the rule comes up.",
           "In 1972 eight women line up officially at Hopkinton. I read about it."],
    fact="What really happened: she stayed in. She finished her degree, founded the Syracuse Track Club, put on a race every Tuesday night, learned how sponsorship and race direction work, and was one of the eight official women at Boston in 1972.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="z14", type="story", year="1968", title="TUESDAY NIGHTS", photo="switzer_washington_1968.jpg", tick="1968-mlk",
    lines=["April 4, 1968. Dr. Martin Luther King Jr. is shot dead in Memphis. Cities burn through the weekend. The marathon is fifteen days later; the country is not thinking about road races.",
           "I take my degree from Syracuse this spring, marry Tom Miller, stay in Syracuse working, and start a master's at night.",
           "I organize the Syracuse Track Club and put on a race every Tuesday night. I learn how a race gets a permit, a course, a sponsor, a result sheet. <q>I thought I had really screwed up this important race</q>; now I learn how races are run.",
           "<q>Okay, I'm going to be a better athlete, get my credibility together here, prove myself.</q> I train."],
    terms=[("SPONSOR", "a company that pays a race's costs in return for its name on the event")],
    log="1968 — Dr. King is killed April 4. I graduate, marry Tom, and put on a race every Tuesday night in Syracuse.",
    buttons=[dict(text="Continue", target="z15")])

add(id="z15", type="story", year="APRIL 17, 1972 · HOPKINTON", title="EIGHT WOMEN, OFFICIALLY", photo="switzer_moller_1984.jpg", tick="1972-boston-women",
    lines=["Nina Kuscsik has done the hard work: the petitions, the endless AAU meetings. In the fall of 1971 the federation lifts its distance limit and sanctions women's marathons, on one condition: a separate start, ten minutes before the men.",
           "April 17, 1972. Boston opens a women's division. Eight of us start. Eight of us finish. Kuscsik wins in 3:10:26. I am third, 3:29:51, 50 minutes faster than 1967.",
           "The record says Jock Semple hands me my trophy. <q>We had pushed the door open a crack.</q> <q>Let's be happy with any gains we have. Because once you make that gain, you can make another gain.</q>",
           "The ten-minute rule will not last the year."],
    log="April 17, 1972 — Eight women start Boston officially; eight finish. I am third, 3:29:51. The door is open a crack.",
    buttons=[dict(text="Continue", target="z16")])

add(id="z16", type="story", year="SPRING 1972 · WASHINGTON", title="A BILL IN CONGRESS", photo="switzer_mink_loc.jpg",
    lines=["While we run, Congress is finishing an education bill. Inside it is a short section written by Senator Birch Bayh of Indiana, Representative Edith Green of Oregon, and Representative Patsy Mink of Hawaii, the first woman of color ever elected to Congress.",
           "It takes the tool of the 1964 Civil Rights Act, federal money, and points it at sex: no school that takes federal funds may shut women out of any program.",
           "<q>I was aware that Congress was fighting for women's rights in education and jobs.</q> I think it is <q>absolutely fantastic</q>. I have <q>no idea that was going to apply to sports.</q>",
           "In June, three weeks before the bill is signed, the first women-only road race is run in Central Park."],
    terms=[("CIVIL RIGHTS ACT, TITLE VI (1964)", "banned race discrimination in any program taking federal money; Title IX copied the method for sex")],
    log="Spring 1972 — Bayh, Green and Mink move a bill: no federal money for schools that shut women out.",
    buttons=[dict(text="Continue", target="z17")])

add(id="z17", type="story", year="JUNE 23, 1972", title="TITLE IX", photo="switzer_bayh_athletes.jpg", sfx="pen", tick="1972-titleix",
    lines=["June 23, 1972. President Nixon signs the Education Amendments of 1972. Title IX is 37 words: <em>No person in the United States shall, on the basis of sex, be excluded from participation in, be denied the benefits of, or be subjected to discrimination under any education program or activity receiving Federal financial assistance.</em>",
           "The word sports does not appear. Every school that takes federal money is covered, and nearly every school does.",
           "This year 294,015 girls play high school sports in the United States. Nearly 3.7 million boys do. Schools have until 1978 to comply.",
           "<q>Title IX has changed the landscape. There isn't a girl in this country who should grow up with a sense of limitation.</q> I will say that later. Today I am a runner reading a newspaper."],
    terms=[("TITLE IX", "the 1972 law banning sex discrimination in any school program that takes federal money; it opened school sports to girls"),
           ("294,015 → 3.2 MILLION", "girls in U.S. high school sports in 1971–72, and in 2010–11; boys went from 3.7 million to 4.5 million")],
    log="June 23, 1972 — Title IX signed. 294,015 girls in high school sports this year, against 3.7 million boys.",
    buttons=[dict(text="Continue", target="z18")])

add(id="z18", type="story", year="OCTOBER 1972 → APRIL 1973", title="\"COME ON, LASS\"", photo="switzer_salazar_semple_1982.jpg",
    lines=["October 1, 1972, New York City Marathon. When the gun fires for the women's ten-minute head start, six women sit down on the line and wait for the men. The ten-minute rule dies that year. <q>The sit-down in New York was both a publicity stunt and a statement for women's equality.</q>",
           "In September I was in Munich as a freelance reporter at the Olympics when eleven Israeli athletes were murdered. Sport is political at every level. I come home knowing it.",
           "April 1973, the Hopkinton start. Jock Semple walks up to me. <q>He didn't say he was sorry, but he put his arm around me and gave me a big kiss.</q> <q>Come on lass, let's get a bit of notoriety!</q>",
           "<q>Meaning if Jock Semple is going to welcome Kathrine Switzer into his race, times have truly changed.</q> It took six years. <q>Even old Jock Semple and I became the best of friends.</q>"],
    log="April 1973 — Semple puts an arm around me at the start. No apology. Six years. Friends.",
    buttons=[dict(text="Continue", target="z19")])

add(id="z19", type="story", year="SEPTEMBER 29, 1974 → APRIL 21, 1975", title="FOUR LAPS OF CENTRAL PARK", photo="switzer_central_park.jpg", tick="1974-nyc",
    lines=["<q>I trained my brains out.</q> <q>Could an ordinary runner like me become a faster runner?</q>",
           "September 29, 1974, New York City Marathon, four laps of Central Park in the heat. I win the women's race in 3:07:29, 59th overall, 27 minutes ahead of the next woman.",
           "April 21, 1975, Boston: second, 2:51:37, my best ever.",
           "Some of us have started saying it out loud. <q>Well, maybe we should get the event in the Olympic Games.</q> <q>Of course it seemed, again, like we were the lunatic fringe.</q> The longest Olympic race for women is 1,500 meters."],
    log="Sept 29, 1974 — I win New York, 3:07:29. April 1975 — Boston second, 2:51:37. We start saying 'Olympics' out loud.",
    buttons=[dict(text="Continue", target="z20")])

# ---------------------------------------------------------------- 1977–1984: Avon and the IOC
add(id="z20", type="decision", year="1977 · NEW YORK", title="THE LIPSTICK COMPANY", photo="switzer_moller_group_1984.jpg",
    lines=["The International Olympic Committee adds an event only when it is practiced in at least 25 countries. No one runner's times can change that count.",
           "<q>Every night I would think of another part of that problem and then finding a solution and the solution again and again came to opportunity.</q> <q>If I create a series of races around the world that are for women only in the streets, make every woman welcome and treat her like a hero.</q>",
           "With the Women's Sports Foundation I write a business proposal for a worldwide women's race series. Who pays for it? <q>I decided to take it to Avon Cosmetics first because everybody knew Avon, it's a women's company, it's cosmetics, it's safe for a woman, if you see what I mean. It's okay, it's a lipstick.</q>",
           "I am 30. I make $13,000 a year. My own best is 2:51; three hours is the mark the fast women are chasing."],
    terms=[("IOC", "the International Olympic Committee; it required a sport be practiced in 25 countries before adding it to the Games")],
    buttons=[dict(text="Take the series proposal to Avon: races in the streets, every woman welcome, in 25 countries.", target="z21", good=True,
                  log="1977 — I take the women's race-series proposal to Avon. They hire me. I ask for $30,000."),
             dict(text="Keep training. A sub-3:00 and a string of fast women's times will prove the case to the IOC.", target="zg10"),
             dict(text="Take Avon's sponsorship for one women's marathon in New York, no series, no data plan.", target="zg11")])

add(id="zg10", type="gameover", cut="clock", back="z20",
    lines=["I train. I run 2:51 again. Fast women in five countries run fast. The IOC's rule says 25 countries, and nothing I do in my own shoes changes the count.",
           "In 1984 the longest Olympic race for women is still 1,500 meters."],
    fact="What really happened: she wrote the proposal and pitched Avon first. <q>I was more interested in the fact that we were denied opportunities and that somebody needed to make those changes happen.</q> The 25-country threshold was met by a sponsored series, not by times.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="zg11", type="gameover", cut="broke", back="z20",
    lines=["Avon pays for one women's marathon in New York. It is a fine day. One country, one city, one result sheet, no plan for the next 24.",
           "A year later the budget is cut, and I have a scrapbook and no numbers to take to the IOC."],
    fact="What really happened: she sold Avon a worldwide series with a goal attached. <q>I told Avon we could get the marathon into the Olympics.</q> It ran 1978–1984: <q>Eventually, we had races in 27 countries for over a million women, 400 races.</q> She asked for $30,000 and got it: <q>That's when I learned you should ask for what you're worth.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="z21", type="story", year="MARCH 19, 1978 → AUGUST 3, 1980", title="TWENTY-SEVEN COUNTRIES", photo="switzer_moller_1984b.jpg",
    lines=["Atlanta, March 19, 1978: the first Avon International Marathon, 136 women from 9 nations. Waldniel, West Germany, September 1979: 250 women from 25 nations. The IOC's number.",
           "<q>I took it to places like Malaysia, the Philippines, Thailand, Japan, they'd never even had women's sports much less open road race, the women came by the thousands.</q>",
           "January 1980: the American College of Sports Medicine finds no evidence that marathon distance harms a trained woman. March 26, 1980: 389 women sign a petition to the IOC.",
           "London, August 3, 1980, two days after the men's Olympic marathon in Moscow: <q>we had 27 countries and five continents</q>, <q>closing downtown London streets</q>. BBC and NBC carry it."],
    terms=[("AVON INTERNATIONAL RUNNING CIRCUIT", "Switzer's women-only race series, 1978–84: 400 races, 27 countries, more than a million women")],
    log="1978–80 — Avon races: Atlanta, Waldniel, London. 27 countries, five continents. The medical statement. The petition.",
    buttons=[dict(text="Continue", target="z22")])

add(id="z22", type="decision", year="FEBRUARY 23, 1981 · LOS ANGELES", title="THE EXECUTIVE BOARD", photo="switzer_coliseum_1984.jpg",
    lines=["The IOC Executive Board meets in Los Angeles. On its agenda: a women's marathon for the 1984 Games, three years away, inside the committee's own four-year notice rule. The Los Angeles organizers say the Games are already too large.",
           "The international track federation has recommended it. The doctors have said it is safe. I have the Avon files: participation by country, sponsorship, television, results.",
           "I can put the numbers on the table and buttonhole a delegate before the vote. I can lean on the federation's recommendation and the medical statement. Or I can let the federations carry it to the full session in September."],
    buttons=[dict(text="Put the Avon data on the table: participation, sponsorship, media, 27 countries. Find a delegate before the vote.", target="z23", good=True,
                  log="Feb 1981 — I put the participation, sponsorship and media numbers in front of the Executive Board."),
             dict(text="Lean on the federation's recommendation and the sports-medicine statement. Let the experts carry the case.", target="z23", good=True,
                  log="Feb 1981 — The federation's recommendation and the doctors' statement carry the case to the board."),
             dict(text="Wait. Let the national federations bring it to the full IOC session in September.", target="zg12")])

add(id="zg12", type="gameover", cut="clock", back="z22",
    lines=["I wait for September. The Executive Board in February votes on what is in front of it, and what is in front of it is the organizers' word that the Games are too large.",
           "The full session in Baden-Baden ratifies what the board decided. Nothing."],
    fact="What really happened: <q>We had the participation, we had the sponsorship, we were on media all over the place and we had performances and we had the international representation that they essentially had to vote</q>. The Executive Board approved the women's marathon on February 23, 1981, <q>by a vote of nine to one</q>; the full session ratified it in September.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="z23", type="story", year="FEBRUARY 23, 1981 → JUNE 6, 1983", title="NINE TO ONE", photo="switzer_opening_1984.jpg",
    lines=["February 23, 1981. The Executive Board approves a women's marathon for Los Angeles 1984 and waives its own notice rule. One member votes no, the Soviet delegate. <q>They voted in the women's marathon in 1981 for the '84 games by a vote of nine to one.</q>",
           "September 1981, Baden-Baden: the full IOC session ratifies it.",
           "June 6, 1983: the Avon marathon runs on the Olympic course in Los Angeles, 936 women, a rehearsal for the real one. Julie Brown wins in 2:26:26.",
           "<q>Oh, look! An Olympic event! That must mean we can do it; that must mean we're accepted on the world stage.</q>"],
    log="Feb 23, 1981 — The IOC Executive Board votes 9–1 for a women's Olympic marathon in 1984.",
    buttons=[dict(text="Continue", target="z24")])

add(id="z24", type="story", year="AUGUST 5, 1984 · LOS ANGELES COLISEUM", title="THE FIRST ONE", photo="switzer_benoit_1984.jpg", tick="1984-marathon",
    lines=["I am in the ABC booth, not on the road. Fifty women from 28 nations start the first Olympic women's marathon. Forty-four finish.",
           "Joan Benoit of Maine comes into the Coliseum alone and wins in 2:24:52. Grete Waitz second, Rosa Mota third. <q>It was hard to keep it together toward the end.</q> <q>I was trying very hard to be professional and not emotional.</q>",
           "Then Gabriela Andersen-Schiess of Switzerland staggers the last lap, weaving, refusing help. <q>I felt scared to death that they would see that and pull the event. They would say women can't handle the marathon.</q> <q>Fortunately, people regarded it as heroic instead of awful and desperate.</q>",
           "<q>I came out of the stadium and said, 'Okay, we did that. We got the women's marathon in the Olympic Games.'</q> <q>When Joan Benoit came through that stadium and ran it so well, people from all over the world were convinced of women's capability.</q>"],
    log="Aug 5, 1984 — Joan Benoit wins the first Olympic women's marathon, 2:24:52. We did that.",
    buttons=[dict(text="Continue", target="z25")])

add(id="z25", type="review", title="MY CHRONICLE", photo="switzer_boston_crowd_1984.jpg",
    buttons=[dict(text="What really happened →", target="z26")])

add(id="z26", type="end", title="WHAT REALLY HAPPENED", photo="switzer_2011_berlin.jpg",
    lines=["Your route ends here: 1984.",
           "Kathrine Switzer went on commentating, writing and organizing. Jock Semple died in March 1988; she visited him in the hospital. <q>I often say a day doesn't pass when I don't think of him.</q> In 2015 she founded 261 Fearless, a nonprofit running network for women with clubs on five continents.",
           "On April 17, 2017, fifty years after the grab, she ran Boston again at 70, wearing 261, in 4:44:31, with a team of 118 women. The next day the Boston Athletic Association retired bib 261, the first number it had ever retired. <q>It was the worst thing in my life at the time. It became the best thing in my life.</q>",
           "In 1972 about 294,000 American girls played high school sports. Today more than three million do. <q>Fifty-eight percent of all runners in the United States now are women.</q>"],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
