# -*- coding: utf-8 -*-
# Route G — Ernest Green, Little Rock, Arkansas · Horace Mann High → Central High, Class of 1958 (the first one through the door)
# Sources (see research/green.md): Binghamton University Libraries, McKiernan Interviews, "Interview with Ernest Green," March 3, 2011
# (full transcript, read whole) = most <q>…</q> below, quoted as the transcriber printed them (contractions written out); WKAR / Michigan
# State, 2015 interview published Sept 25, 2017 = the rest of the <q>…</q>. Dates: Encyclopedia of Arkansas (CALS), NPS "The 1957 Crisis at
# Central High," the Eisenhower Presidential Library's Little Rock documents (read as page images for this build: the Sept 5, 12, 23, 24 and
# 30, 1957 telegrams, Executive Order 10730 press release, the Oct 4, 1957 letter to the parents, Army Situation Reports Nos. 176, 217 and
# 218), the American Presidency Project (Eisenhower's Sept 24, 1957 address), Clinton Library (1997, 1999).
# Quotes that reach the memo only through a secondary outlet (LIFE.com, Madison365, Scouting, Army.mil, NPR/TPR, Spartan) are NARRATED here
# without quotation marks; nothing invented is ever inside <q>. No <em>: Green has published no memoir.
# Rule 4: every game-over is Green's own strategy mistake (the easy school, staying home, answering back, walking out, the mailed diploma);
# none comes from the violence done to the Nine. The word shouted at them is referenced, never printed. The player is never a Guardsman,
# a segregationist or the governor; Faubus, the Guard, the crowd and the board appear only in narration and in government documents.
# Decisions (7): g4 ask to transfer vs stay at Horace Mann · g7 go on Sept 4 vs stay home as the board said · g10 tutors at home vs
# re-enroll at Horace Mann · g14 the Army station wagon vs wait a week vs ride separately · g18 the hallway: absorb / report (BOTH GOOD,
# the Feb 13-14, 1958 locker reports are in Army Situation Report No. 217) vs answer back · g21 the "one down" cards: stay vs leave with
# Minnijean vs a stay-home protest · g23 the mailed diploma: refuse vs accept vs a private handover.
# Both-good fork: g18 only (absorb-and-go and report-and-go both really happened).
# Cautious/unglamorous right answers: g10 (keep studying at home), g18 (do not answer back), g21 (go to class).
# <!-- VERIFY --> list (single-source dates, or wording that reaches us only through a secondary outlet, all hedged in the lines):
#   g0  Thurgood Marshall staying at the Green house during the 1940s teacher-pay suit — Green's 2011 account only; plaintiff unnamed here
#   g2  the Negro History course at Horace Mann using Woodson's text — Green 2011 only (transcript renders the author "Carter G. Wilson")
#   g5  "about 80 applied in the first round; 20-25 approved; most withdrew" — Green's own figures (2011); WKAR has a different, larger
#       figure for spring interest; the lines give Green's and hedge
#   g7  the ministers who were to walk in with the group, and the Guardsman's lowered rifle on Sept 4 (g8) — standard accounts (NPS, EoA); not in Green's loaded words
#   g8  Elizabeth Eckford's walk — Encyclopedia of Arkansas and NPS; Grace Lorch's words per Benjamin Fine (NYT) as the EoA reports them;
#       narrated in third person, no quotation marks
#   g11 Green's 16th birthday on Sept 22, 1957 — Scouting magazine 2017 (Green was born Sept 22, 1941 per Encyclopedia of Arkansas)
#   g12 Sept 23 timeline (side door about 8:45, removed about noon, four Black reporters beaten) — Encyclopedia of Arkansas; Green's own
#       words for this day are not in a loaded source, so the slide is narrated, not voiced
#   g12 Alex Wilson's paper (Memphis Tri-State Defender) — general record, not in the memo
#   g15 entry at about 9:22 a.m. on Sept 25 — Scouting 2017 [1-SRC]; "I felt safe with the paratroopers" (Army.mil 2007) narrated, not quoted
#   g16 Sputnik's weight (184 lb) and signal — general record; Sputnik pushing Little Rock off the front pages — NASA history framing; no Green remark exists; scene-setting only
#   g17 101st out of the halls "around Thanksgiving" is Green's memory (2011); Army.mil gives late October for the handover; both given
#   g19 Minnijean Brown's Dec 17, 1957 suspension — Army Situation Report No. 176 says three days; later accounts say six; the lines use the Army figure
#   g22 "at least 43 bomb threats" — Scouting 2017 [1-SRC]; physics as the hard course — LIFE.com (Green's later recollection), narrated
#   g23 the principal's name (Jess Matthews) is from photo captions and Army reports, not from Green's mouth in a loaded source
#   g24 May 27 (UPI, EoA, Scouting) vs May 25 (NPS article): the route uses May 27; "600-plus" and "eerie silence" are Green 2011;
#       the LIFE line about a course in human relations is narrated, not quoted (not read at source)
#   g25 the New York summer (WKAR 2016) and the Hannah scholarship (Green 2011, MSU 2024) — no document; the lines say so
# g20 narrates Minnijean Brown's two words ("white trash") because they are the documented cause of her expulsion (memo §6 allows
# narration, never a taunt by the player); the word shouted at the Nine is never printed.
# WORDING UNVERIFIED items used only as narration: "I went to school with the 101st Airborne" (Madison365), "I felt safe with the
# paratroopers" (Army.mil), the LIFE 1958 "course in human relations" line, "physics" (LIFE.com), "Central had a reputation…" (Scouting).

ROUTE = dict(
    id="green", name="Ernest Green", short="GREEN", color="#D9A441", music="titans.mp3",
    role="Little Rock, Arkansas · the first one through the door", years="1957–1958",
    portrait="card_green.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- 1941–1956: Little Rock before Central
add(id="g0", type="intro", year="LITTLE ROCK, ARKANSAS · 1941 → 1954", title="ERNEST GREEN", photo="green_central_high_nps.jpg",
    lines=["I am Ernest Green. I was born September 22, 1941, in Little Rock, Arkansas. My mother and my aunt teach in the Negro schools of this city; my grandfather carried the mail. <q>My dad passed when I was 13. And my mother and aunt were school teachers.</q>",
           "At six or seven I drink from the white water fountain in a downtown store and a grown-up pulls me away from it. <q>It was the drinking of the water fountain that my first indication that there was something different between black and white folks.</q>",
           "My mother is quiet about it, and she is not quiet. <q>Because you would not consider her a revolutionist. But she was one quietly in her own way and was an advocate for change.</q> The record of my own telling says Thurgood Marshall slept at our house during the teachers' pay case in the 1940s.",
           "The photograph is Central High School, the white high school across town, as it stands today. In 1954 it is the biggest high school in the state and I am not allowed in it."],
    terms=[("SEGREGATION", "the legal system that kept Black and white people in separate schools, seats and fountains")],
    buttons=[dict(text="Begin", target="g1")])

add(id="g1", type="story", year="MAY 17, 1954", title="BROWN v. BOARD", photo="green_brown_decision_1954.jpg", sfx="pen", tick="1954-brown",
    lines=["I am twelve. The Supreme Court rules in Brown v. Board of Education that separate schools for Black children are not equal and never can be. Plessy v. Ferguson, 1896, separate but equal, is overturned.",
           "The headlines are enormous. <q>And they said that this was going to change the Old South. And I thought, well, the Old South was not for me. And I was ready for a change.</q>",
           "The Court gives no date and no plan. A year later it says \"with all deliberate speed.\" In Little Rock the school board writes a plan so slow it starts with one high school, a handful of students, and the fall of 1957.",
           "The photograph is the first page of the Court's judgment, in the National Archives."],
    terms=[("BROWN v. BOARD OF EDUCATION", "the 1954 Supreme Court ruling that segregated public schools are unconstitutional")],
    log="May 17, 1954 — Brown v. Board. The Old South was not for me.",
    buttons=[dict(text="Continue", target="g2")])

add(id="g2", type="story", year="SEPTEMBER 1955 · DUNBAR → HORACE MANN", title="THE PICTURE IN JET", photo="green_segregation_1930s_loc.jpg", tick="1955-till",
    lines=["High school: Dunbar, then Horace Mann, the new Black high school the board built after Brown. <q>But Horace Mann and Dunbar were regarded as premier high schools. And in many ways, I always said it was the quality of the teachers that these two institutions had.</q>",
           "In August a fourteen-year-old from Chicago named Emmett Till is murdered in Mississippi. His mother opens the casket, and Jet magazine prints the photograph. <q>I was impacted by the picture that appeared in Jet Magazine of the disfigured body.</q>",
           "In eleventh grade a teacher gives us a Negro History course out of Carter G. Woodson's book. <q>I always said that Little Rock School Board had no idea what this woman was teaching us.</q>",
           "The photograph is a segregated movie theater in the Mississippi Delta in the 1930s. It is not Little Rock. It is the same system."],
    terms=[("EMMETT TILL", "a 14-year-old murdered in Mississippi in August 1955; his open casket changed how the country saw the South")],
    log="Aug 1955 — Emmett Till. The picture in Jet.",
    buttons=[dict(text="Continue", target="g3")])

add(id="g3", type="story", year="DECEMBER 1955 → DECEMBER 1956", title="MONTGOMERY", photo="green_rosa_parks_portrait.jpg", tick="1955-montgomery",
    lines=["December 1, 1955. In Montgomery, Alabama, Rosa Parks refuses to give up her bus seat. The Black community stops riding the buses. The boycott lasts 381 days, until the Supreme Court rules the bus segregation law unconstitutional.",
           "<q>I thought that the Montgomery response was what we needed to have happen throughout the entire South.</q>",
           "In November 1956 I make Eagle Scout. My scoutmaster, Louis Bronson, a neighbor, has stood in for my father since he died.",
           "The photograph is Rosa Parks herself, taken decades later; the wire photos of her arrest are not free to use."],
    terms=[("MONTGOMERY BUS BOYCOTT", "381 days, Dec 1955 to Dec 1956; the Black community walked rather than ride segregated buses")],
    log="Dec 1955 — Montgomery. What we needed to have happen throughout the entire South.",
    buttons=[dict(text="Continue", target="g4")])

# ---------------------------------------------------------------- spring–summer 1957: volunteering
add(id="g4", type="decision", year="HORACE MANN · SPRING 1957", title="ASK TO TRANSFER", photo="green_court_order_1957.jpg",
    lines=["<q>I came home in the spring of (19)57 when the school board announced they were going to accept transfer students from Horace Mann to Central. And I wanted to apply and be considered to transfer.</q>",
           "Central has more courses, more science labs, a reputation across the region, and a college counselor's letter that colleges know. <q>I think most of us saw it as an opportunity to get the best high school education that the city had to offer.</q>",
           "Horace Mann has my friends, my teachers, my church friends, and a senior year that is already mine. My aunt, a counselor, tells me I am on the list being considered.",
           "The photograph is a Justice Department summary of the Little Rock court order, from the Eisenhower Library."],
    buttons=[dict(text="Ask to transfer to Central for senior year.", target="g5", good=True,
                  log="Spring 1957 — I asked to transfer to Central. It was always my choice."),
             dict(text="Stay at Horace Mann and graduate with my class.", target="gg1")])

add(id="gg1", type="gameover", cut="blank", back="g4",
    lines=["I stay at Horace Mann. The list goes forward without my name on it.",
           "In May 1958 I graduate from a fine school nobody is watching. Central's first Black graduate is someone else, in 1960."],
    fact="What really happened: Green asked to transfer in the spring of 1957. <q>Well, I mean, it was always my choice.</q> He was the only senior among the nine who stayed in, and the only one of them to graduate from Central in 1958.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="g5", type="story", year="SUMMER 1957", title="THE CONDITION", photo="green_central_high_nps.jpg",
    lines=["By my count about eighty of us apply in the first round, and the board approves twenty or twenty-five. Then the pressure starts. Phone calls, visits, parents' jobs. <q>As we got closer to the time period I think it became obvious this was something Governor Faubus was going to fight. Then the numbers started to dwindle.</q>",
           "The board sets one condition on the ones who are left. <q>The band, the choir, sports you could not do anything. You had to just attend the classes. And I suppose this was their punishment for if you were going to be there, they were going to make it not the world's most pleasant situation.</q>",
           "I say yes to the condition. So do eight others. <q>We had the nine. We had six women and three young men, so we dealt with female leadership very early.</q>",
           "The woman who gathers us is Daisy Bates, president of the Arkansas NAACP. <q>She was quite a lady. And she and her husband owned the black weekly newspaper, the Arkansas State Press.</q>"],
    terms=[("NAACP", "the National Association for the Advancement of Colored People, the civil-rights organization that brought the school cases")],
    log="Summer 1957 — Nine of us left. No band, no choir, no sports. Just the classes.",
    buttons=[dict(text="Continue", target="g6")])

# ---------------------------------------------------------------- September 1957
add(id="g6", type="story", year="LABOR DAY · SEPTEMBER 2, 1957 · EVENING", title="THE GOVERNOR ON TELEVISION", photo="green_rally_1959_loc.jpg",
    lines=["School opens tomorrow. <q>Well, leading up to the first day of school, I thought that it would be relatively quiet. I mean, until the governor said he was calling out the National Guard, we thought that the desegregation would be reasonably accepted.</q>",
           "<q>Little Rock saw itself as a moderate city... The buses had desegregated quietly. The library had accepted Blacks. The med school, the law school had all had a few Black students. So we anticipated that things were going to be fairly quiet.</q>",
           "Tonight Governor Orval Faubus goes on television and announces he has ordered the Arkansas National Guard to surround Central High. He says it is to prevent violence. <q>In fact, my mother voted for Faubus when he first ran for governor.</q>",
           "September 3: the board asks us to stay home. Federal Judge Ronald Davies orders the plan to go forward anyway. The photograph is a rally against integration at the Arkansas state capitol in August 1959, two years from tonight: the same city, the same argument."],
    terms=[("NATIONAL GUARD", "a state's part-time soldiers, under the governor's command unless the President takes them")],
    log="Sept 2, 1957 — Faubus puts the Guard around Central. The judge says go anyway.",
    buttons=[dict(text="Continue", target="g7")])

add(id="g7", type="decision", year="SEPTEMBER 4, 1957 · MORNING", title="THE FIRST DAY", photo="green_central_high_nps.jpg",
    lines=["The plan changed last night: we are to meet at a corner near the school and walk in together with a group of ministers. Guardsmen with rifles stand around the whole block.",
           "The school board itself asked us yesterday to stay home. Some of the families who were approved have already pulled out. One of the ten who was supposed to go with us will withdraw after threats against her father's job.",
           "<q>My expectations were that there would be some concern and some reaction from a few people.</q> There is more than a few people.",
           "The photograph is the front of Central High as it stands today."],
    buttons=[dict(text="Go. Meet the group at the corner and walk in together.", target="g8", good=True,
                  log="Sept 4, 1957 — I went. The Guard turned us away at the curb."),
             dict(text="Stay home today, as the board asked. Go when it is calmer.", target="gg2")])

add(id="gg2", type="gameover", cut="clock", back="g7",
    lines=["I stay home. It does not get calmer. It gets a mob, a federal judge, and the 101st Airborne.",
           "By the time it is calm it is a different list of nine."],
    fact="What really happened: Green went with the group on September 4, 1957, and the Guard turned them away. He said later it was a club formed on the fourth of September. The tenth student, Jane Hill, stayed away after threats to her father's job and went back to Horace Mann.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="g8", type="story", year="SEPTEMBER 4, 1957 · 16TH AND PARK", title="ELIZABETH, ALONE", photo="green_bus_bench_nps.jpg",
    lines=["We walk to the Guard line together and a Guardsman lowers his rifle across the way. We are turned back. That is my morning. Elizabeth Eckford's morning is different, and I am not in it.",
           "Her family has no telephone. Nobody reached her about the new meeting place. She takes the city bus alone, gets off a block from the school in a white dress she made herself, and is refused at the Guard line twice. The crowd follows her the length of the block, chanting, shouting the word they shout. A woman spits on her.",
           "She sits down on the bus bench at the end of the block. A reporter from the New York Times, Benjamin Fine, sits beside her. A white woman named Grace Lorch tells the crowd to leave the child alone and rides the bus away with her.",
           "The photographs of that walk go around the world. They are not mine to show. The photograph here is the bench at 16th and Park as the Park Service keeps it today."],
    terms=[("ELIZABETH ECKFORD", "one of the Nine; walked through the crowd alone on Sept 4, 1957, because her family had no phone")],
    log="Sept 4, 1957 — Elizabeth walked the block alone. Nobody could reach her.",
    buttons=[dict(text="Continue", target="g9")])

add(id="g9", type="story", year="SEPTEMBER 5 → 13, 1957", title="THE PRESIDENT'S TELEGRAM", photo="green_eisenhower_telegram_sept5_1957.jpg",
    lines=["September 5. President Eisenhower wires the governor from his vacation headquarters at Newport, Rhode Island. The only assurance he can give, he writes, is that the Federal Constitution will be upheld by him by every legal means at his command.",
           "The Justice Department is collecting facts for Judge Davies. The Guard stays around the school. We stay home.",
           "<q>We were studying. We had tutors. We had support. We had interviews, had press and all of that. But the main thing I was interested in keeping up with my classwork because I was the graduating senior of the group, and I wanted to make sure I could graduate that year.</q>",
           "The photograph is the White House press release of the President's telegram, September 5, 1957."],
    log="Sept 5, 1957 — Eisenhower wires Faubus. We study at home with tutors.",
    buttons=[dict(text="Continue", target="g10")])

add(id="g10", type="decision", year="SEPTEMBER 12, 1957", title="THREE WEEKS OUT", photo="green_faubus_telegram_sept12_1957.jpg",
    lines=["Nine days of school missed. The governor has just wired the President that he will come to Newport to talk. Nobody knows how long the talking will take.",
           "At Horace Mann my desk is still there, my teachers are the best in the city, and a senior who re-enrolls now graduates on time with no Guard, no crowd and no reporters.",
           "At home there are NAACP tutors, the same textbooks Central uses, and no promise that any of us will ever walk through that door.",
           "The photograph is Governor Faubus's telegram to the President, September 12, 1957."],
    buttons=[dict(text="Keep studying at home with the tutors. Wait for the court.", target="g11", good=True,
                  log="Sept 1957 — Tutors at home. I kept up with the classwork."),
             dict(text="Re-enroll at Horace Mann now. A diploma on time is a diploma.", target="gg3")])

add(id="gg3", type="gameover", cut="paper", back="g10",
    lines=["I go back to Horace Mann. The desk is warm. The diploma comes on time.",
           "Eight students walk up Central's steps on September 25 behind the paratroopers. I read about it."],
    fact="What really happened: Green stayed out with the others and studied with tutors for three weeks. <q>I wanted to make sure I could graduate that year.</q> The Nine entered Central together on September 25, 1957.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="g11", type="story", year="NEWPORT, RHODE ISLAND · SEPTEMBER 14 → 22, 1957", title="THE GOVERNOR AND THE PRESIDENT", photo="green_newport_sept14_1957.jpg",
    lines=["September 14. Faubus meets Eisenhower at Newport for two hours. The White House statement says the governor intends to respect the court. The Guard stays around Central for six more days.",
           "September 20. Judge Davies orders the governor and the Guard commanders to stop interfering. Faubus pulls the Guard out that night and leaves the state. The Little Rock police will hold the school on Monday.",
           "<q>Well, he symbolized the old segregationists, and that was what we were changing and driving out. I mean, I did not meet Faubus until later in life, but during that year, I did not have any contact with him.</q>",
           "September 22, a Sunday. I turn sixteen. The photograph is the President, the governor and Congressman Brooks Hays at Newport after their meeting."],
    terms=[("INJUNCTION", "a court order telling someone to stop doing something; Judge Davies's injunction stopped the governor's Guard")],
    log="Sept 20, 1957 — The judge orders the Guard off. Sept 22 — I turn sixteen.",
    buttons=[dict(text="Continue", target="g12")])

add(id="g12", type="story", year="MONDAY, SEPTEMBER 23, 1957", title="THE CROWD", photo="green_mann_telegram_sept23_1957.jpg",
    lines=["About 8:45 the police bring us in through a side door while the crowd out front is watching the main steps. More than a thousand people. The record says four Black reporters are beaten on the sidewalk that morning; one of them is Alex Wilson of the Memphis Tri-State Defender.",
           "Inside, I go to class. Outside, the crowd grows and the police line thins. Before noon the officer in charge decides the building may be rushed, and the nine of us are taken out through the basement in police cars and driven home.",
           "That afternoon Mayor Woodrow Mann wires the President: the city and state police made a valiant effort to control the mob, and the officer in charge had the children removed to their homes for safety.",
           "I did not choose to leave. The adults chose, and they were right. The photograph is the mayor's telegram in the White House files."],
    log="Sept 23, 1957 — Half a day inside. The police took us out through the basement.",
    buttons=[dict(text="Continue", target="g13")])

add(id="g13", type="story", year="TUESDAY, SEPTEMBER 24, 1957", title="EXECUTIVE ORDER 10730", photo="green_eo10730_sept24_1957.jpg", sfx="pen",
    lines=["Morning. The mayor wires again: the immediate need for federal troops is urgent; the mob is larger than yesterday; the situation is out of control.",
           "At Newport the President signs Executive Order 10730. It federalizes the entire Arkansas National Guard, taking it out of the governor's hands, and sends the 101st Airborne Division from Fort Campbell, Kentucky, to Little Rock. The first paratroopers land before dark.",
           "At nine o'clock that night he speaks to the country from the White House. Mob rule, he says, cannot be allowed to override the decisions of our courts. He does not say the schools should be integrated. He says the court must be obeyed.",
           "<q>He was also a reluctant participant, but unintended consequences that I think also gave a real shot of energy to the civil rights movement was his sending the troops to Little Rock.</q> The photograph is the press release of the order."],
    terms=[("EXECUTIVE ORDER 10730", "Eisenhower's Sept 24, 1957 order federalizing the Arkansas Guard and sending the 101st Airborne to Little Rock")],
    log="Sept 24, 1957 — Executive Order 10730. The 101st Airborne lands in Little Rock.",
    buttons=[dict(text="Continue", target="g14")])

add(id="g14", type="decision", year="WEDNESDAY, SEPTEMBER 25, 1957 · 8 A.M. · THE BATES HOUSE", title="THE STATION WAGON", photo="green_mann_telegram_sept24_1957.jpg",
    lines=["Nine of us at Daisy Bates's house. In the street is an Army station wagon with jeeps in front and behind, soldiers with rifles and fixed bayonets, and a thousand more of them around the school.",
           "Two days ago a crowd of a thousand came within a police line of the building while I sat in class. The paratroopers arrived last night. The crowd is still there this morning.",
           "My mother is in the room. Mrs. Bates is in the room. The driver is waiting.",
           "The photograph is the mayor's telegram of September 24, the one that asked for these soldiers."],
    buttons=[dict(text="Get in the station wagon with the others.", target="g15", good=True,
                  log="Sept 25, 1957 — I got in the Army station wagon."),
             dict(text="Ask to wait a week until the crowd outside has gone home.", target="gg4"),
             dict(text="Ride in the family car behind the convoy instead.", target="gg5")])

add(id="gg4", type="gameover", cut="clock", back="g14",
    lines=["I ask for a week. The convoy leaves with eight.",
           "The crowd does not go home because I waited. It goes home because the 101st walked eight students up the steps on live television, and I am not in the picture."],
    fact="What really happened: all nine got into the station wagon on September 25, 1957, and entered Central's front doors under escort at about 9:22 a.m. Green said later that he went to school with the 101st Airborne and that he felt safe with the paratroopers.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="gg5", type="gameover", cut="panic", back="g14",
    lines=["The family car has no jeep in front of it and no jeep behind it. At the Guard perimeter it is stopped like any other car.",
           "I walk the last block the way Elizabeth walked it on September 4. The soldiers' orders cover the station wagon."],
    fact="What really happened: the Army's plan on September 25 was one vehicle, one convoy, nine students, and a paratrooper assigned to each of them inside the school. The Nine rode together from the Bates house, and the soldiers' escort covered them from the curb to the classroom.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="g15", type="story", year="SEPTEMBER 25, 1957 · ABOUT 9:22 A.M.", title="UP THE STEPS", photo="green_101st_escort_1957.jpg", sfx="camera", tick="1957-nine",
    lines=["The convoy pulls up at the front curb. Soldiers of the 327th Airborne Battle Group form a lane. We walk up the steps of Central High School through the front doors, the doors the Guard held shut three weeks ago.",
           "Each of us is assigned a paratrooper. Mine walks me to every class for the first weeks. I will say for the rest of my life that I went to school with the 101st Airborne.",
           "<q>And that made a real big difference. I think for the first time the African American community saw that the government was willing to stand up for what was right. To me, that was a big boost in many of these communities to push the agenda forward.</q>",
           "The photograph is the Army's own: the Nine going up the steps under escort, September 1957."],
    terms=[("101ST AIRBORNE", "the Army paratroop division Eisenhower sent to Little Rock to enforce the federal court's order")],
    log="Sept 25, 1957 — Up the front steps with the 101st Airborne.",
    buttons=[dict(text="Continue", target="g16")])

add(id="g16", type="story", year="SEPTEMBER 30 → OCTOBER 4, 1957", title="SPUTNIK OVER LITTLE ROCK", photo="green_sputnik_nasa.jpg", tick="1957-sputnik",
    lines=["September 30. Our parents wire the President: we the parents of nine Negro children enrolled at Little Rock Central High School want you to know that your action in safeguarding their rights has strengthened our faith in democracy.",
           "October 4, a Friday. The Soviet Union puts the first satellite into orbit. Sputnik, 184 pounds, a radio beep every tenth of a second, passing over Arkansas like everywhere else. Within days Little Rock is off the front pages and the country is arguing about rockets and schools.",
           "Our schools. The President's speech last week told the world that our enemies were gloating over Little Rock. Now the enemy has a satellite and we have nine students and a thousand soldiers at one high school.",
           "The photograph is a replica of Sputnik 1 in the NASA collection. I have no recorded words about it; I was doing homework."],
    terms=[("SPUTNIK", "the first artificial satellite, launched by the Soviet Union Oct 4, 1957; it started the space race")],
    log="Oct 4, 1957 — Sputnik. Little Rock drops off the front page.",
    buttons=[dict(text="Continue", target="g17")])

add(id="g17", type="story", year="OCTOBER → NOVEMBER 1957", title="THE SOLDIERS LEAVE THE HALLS", photo="green_eisenhower_letter_oct4_1957.jpg",
    lines=["October 4. The President answers our parents' telegram, one letter to each family: you have shown dignity and courage in circumstances which would daunt citizens of lesser faith. One of the letters is addressed to my mother.",
           "The 101st hands the school over to the federalized Guard in stages. By October 25 we ride to school in civilian cars. By my memory the last paratroopers come out of the building around Thanksgiving; the Army's account says the handover was late October. <q>So we had pretty much until November that we were able to be on our own.</q>",
           "<q>When the troops were there, our life was fairly quiet and minimal problems. There may have been some words passed. But when the troops were pulled out of the school, that is when the level of harassment began to rise.</q>",
           "The photograph is the President's October 4 letter to the parents, from the Eisenhower Library."],
    log="Nov 1957 — The 101st leaves the halls. The Guard stays at the doors. The year begins.",
    buttons=[dict(text="Continue", target="g18")])

# ---------------------------------------------------------------- the year, Dec 1957 – Feb 1958
add(id="g18", type="decision", year="DECEMBER 1957 · SECOND-FLOOR HALLWAY", title="THE HALLWAY", photo="green_parents_telegram_sept30_1957.jpg",
    lines=["<q>I can't think of a classroom where students attempted to bring me physical harm. When we got into the hallway or cafeteria... things changed.</q> A shove from behind on the stairs. Books knocked down. The word they shout, said low enough that no teacher hears it.",
           "The school's rule is simple and uneven: if one of the nine answers back or swings, we are suspended; if a white student does it, the office wants a witness. <q>Then there were a few who were openly hostile to our being there and were not shy about letting us know it.</q>",
           "<q>Really, it was, I said, akin to go into the battle every day.</q> The boy who shoved me is standing three feet away, grinning, waiting.",
           "The photograph is our parents' telegram to the President, September 30, 1957."],
    buttons=[dict(text="Say nothing. Pick up the books and go to class.", target="g19", good=True,
                  log="Dec 1957 — I picked up the books and went to class. They did not see me upset."),
             dict(text="Report it to the office, then go to class.", target="g19", good=True,
                  log="Dec 1957 — I reported it to the office and went to class."),
             dict(text="Answer him back, one sentence, loud enough for the hall.", target="gg6")])

add(id="gg6", type="gameover", cut="brass", back="g18",
    lines=["I answer him. A teacher hears my half of it and only my half.",
           "Three days' suspension, and the boy who shoved me gets a story to tell at lunch."],
    fact="What really happened: Green did not answer back. <q>More importantly, that you tried as best you could to ignore what you could and what you could not, you had to deal with it.</q> <q>That we learned early.</q> He also used the office when it mattered: the Army's daily reports show him reporting his damaged locker to school officials on February 13 and 14, 1958.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="g19", type="story", year="DECEMBER 17, 1957 · THE CAFETERIA", title="MINNIJEAN'S TRAY", photo="green_sitrep176_dec17_1957.jpg",
    lines=["Minnijean Brown is one of the nine, from my church and from Horace Mann. In the lunch line boys block her way, again. Her tray tips and the chili lands on two of them.",
           "The principal suspends her. The Army's situation report to the White House that night says three days; later accounts say six. The Army report names no punishment for the boys.",
           "<q>But I think one was the nine of us figured out how, as well as we could, to survive that year and be protective of each other. So we are a pretty tightly-knit group of people.</q>",
           "The photograph is that Army report, No. 176, December 17, 1957. Every school day of this year a report like it goes to Washington."],
    terms=[("SITUATION REPORT", "the Army's daily one-page account of Central High, sent to the Pentagon and the White House")],
    log="Dec 17, 1957 — Minnijean's tray. She is suspended; the boys are not.",
    buttons=[dict(text="Continue", target="g20")])

add(id="g20", type="story", year="JANUARY 30 → FEBRUARY 14, 1958", title="LOCKERS", photo="green_sitrep217_feb14_1958.jpg",
    lines=["January 30. Three white boys are suspended for setting a fire inside the school. By February 14 they are back.",
           "February 6. A girl hits Minnijean in the head with a purse full of combination locks. Minnijean calls her white trash. Minnijean is suspended for three days, then two weeks, then expelled for the rest of the year.",
           "February 13. My locker is broken into; I report it to the office. February 14, 12:50 p.m.: my locker is destroyed and every book I own is gone. I report that too. It goes into the Army's report that night, under Items of Significant Interest.",
           "The white students who are kind to us pay for it. <q>Big pressure on them that if they befriended us, that they were going to be ostracized.</q> Their parents' businesses are threatened. The photograph is Army report No. 217, with my lockers in it."],
    log="Feb 14, 1958 — Minnijean expelled. My locker destroyed, my books stolen.",
    buttons=[dict(text="Continue", target="g21")])

add(id="g21", type="decision", year="MONDAY, FEBRUARY 17, 1958", title="ONE DOWN, EIGHT TO GO", photo="green_one_down_card_1958.jpg",
    lines=["Snow this morning; seven of us arrive late. Minnijean leaves today for New York, to live with the psychologists Kenneth and Mamie Clark and finish high school there.",
           "In the halls, white students hand out small printed cards. The Army's report says it plainly: several white students were observed passing out small cards which read, One down and eight to go.",
           "<q>But for me, for myself, I felt that the satisfaction of leaving there was going to be too great for me to give in, and that if I wanted to punish my tormentors, my best deal was to stick it out and graduate from Central High School.</q>",
           "The photograph is one of the cards."],
    buttons=[dict(text="Go to class. Let the card be wrong by one.", target="g22", good=True,
                  log="Feb 17, 1958 — One down, eight to go. I went to class."),
             dict(text="Leave with Minnijean. New York has a school that wants us.", target="gg7"),
             dict(text="Stay home in protest until the card-makers are punished.", target="gg8")])

add(id="gg7", type="gameover", cut="paper", back="g21",
    lines=["I leave for New York. The school there is kind and the diploma is real.",
           "In Little Rock the cards get reprinted. Two down, seven to go."],
    fact="What really happened: Minnijean Brown moved to New York on February 17, 1958, and graduated from the New Lincoln School in 1959; she later served in the Interior Department and received the Congressional Gold Medal with the rest of the Nine. Green stayed. He was the only one of the Nine to graduate from Central that spring.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="gg8", type="gameover", cut="gavel", back="g21",
    lines=["Eight empty desks. The card-makers count them and call it a win.",
           "The board, which never wanted us there, now has eight absences to work with."],
    fact="What really happened: the Nine never boycotted Central. Their strategy, in Green's words, was to <q>survive that year and be protective of each other</q> and to let the diploma do the arguing. All eight were in school the morning the cards went around.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- spring 1958
add(id="g22", type="story", year="MARCH → MAY 1958", title="PHYSICS", photo="green_robinson_letter_may13_1958.jpg",
    lines=["Spring. The record counts at least forty-three bomb threats this year. Each one empties the building, and we stand outside with a couple of thousand students, most of whom did not want us there.",
           "<q>I think of the nine, there were much stronger students than myself, but education was such a big chunk for each of us, and we were competitive people, so we were going to be achievers in that just because we saw a school as a place where you tried to do as well as you could.</q>",
           "The course I will say later gave me trouble is physics. I need it to graduate. I study it the way I studied in September, with the door shut.",
           "May 13. In New York, Jackie Robinson writes the President that Black Americans have been the most patient of all people and cannot wait for the hearts of men to change. The photograph is his letter, in the Eisenhower Library. The federalized Guard will stay at our doors until May 29."],
    log="Spring 1958 — Bomb threats. Physics. The Guard at the doors until May 29.",
    buttons=[dict(text="Continue", target="g23")])

add(id="g23", type="decision", year="MAY 1958 · THE PRINCIPAL'S OFFICE", title="THE MAILED DIPLOMA", photo="green_central_garden_nps.jpg",
    lines=["I have passed. The principal, Jess Matthews, calls me in with an offer. <q>That I would be happier without having to go through the ceremony and that they would mail me my diploma.</q>",
           "Six hundred and some graduates, Quigley Stadium, an evening crowd of thousands, cameras, Guardsmen, police. He is not wrong that the ceremony will be a risk, and he is not wrong that the diploma is the same piece of paper either way.",
           "My mother will be in the stands. The photograph is the Commemorative Garden beside Central High as the Park Service keeps it today."],
    buttons=[dict(text="Refuse. I will walk at the ceremony with my class.", target="g24", good=True,
                  log="May 1958 — The mailed diploma was a non-starter. I would walk."),
             dict(text="Accept. Take the diploma by mail and skip the risk.", target="gg9"),
             dict(text="Ask for a private handover in his office the day before.", target="gg10")])

add(id="gg9", type="gameover", cut="blank", back="g23",
    lines=["The envelope comes in June. The diploma is real. The stage is empty where I was supposed to stand.",
           "There is no photograph of the first Black graduate of Central High, because he was not there."],
    fact="What really happened: <q>Yeah. Well, that was a non-starter.</q> <q>I just said that was out of the question. I planned to be there for the ceremony and regarded that as an important part of receiving my diploma, so I quickly dismissed that.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="gg10", type="gameover", cut="gavel", back="g23",
    lines=["A handshake in an office with the blinds down. Nobody sees it, which is the point.",
           "On graduation night 600 names are called and mine is not one of them."],
    fact="What really happened: Green refused anything short of the ceremony. <q>I planned to be there for the ceremony and regarded that as an important part of receiving my diploma.</q> He walked across the stage at Quigley Stadium on May 27, 1958.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="g24", type="story", year="TUESDAY, MAY 27, 1958 · QUIGLEY STADIUM", title="MY NAME", photo="green_central_high_nps.jpg", sfx="camera", tick="1958-graduate",
    lines=["Evening. Six hundred and some seniors in caps and gowns, the stadium packed, lights, cameras, Guardsmen and police along the fences. I am sixteen. All I have to do is get to the principal, take the diploma, and not stumble.",
           "They call my name. I walk. <q>If there were cat calls, I clearly blocked them out and it did not resonate with me. But my memory was, it was pretty eerie silence except for my immediate family. I felt I did not need a large audience to tell me what I had accomplished.</q>",
           "A LIFE reporter asks me afterward. I tell him it has been an interesting year, that I have had a course in human relations, first hand.",
           "In the stands next to my mother is a guest I did not know was coming. <q>Well, I did not know he was coming. He had been speaking at a college about 45 miles from Little Rock, and he was close. He was in touch with Mrs. Bates. I did not know he was sitting with my family until the end of the ceremony.</q> It is Martin Luther King Jr. He does not speak. He gives me a graduation present: a check for fifteen dollars. <q>As a 16-year old with graduation presents... that was a check I wasn't saving. I cashed it right away.</q>"],
    terms=[("MARTIN LUTHER KING JR.", "the Montgomery boycott's leader, 29 years old in 1958; he sat with Green's mother at the graduation")],
    log="May 27, 1958 — I graduated from Central High. Dr. King sat with my mother. I cashed the check.",
    buttons=[dict(text="Continue", target="g25")])

add(id="g25", type="story", year="SUMMER 1958 · NEW YORK", title="THE NINE IN NEW YORK", photo="green_wagner_nine_1958.jpg",
    lines=["Summer. The nine of us are brought to New York; Mayor Robert Wagner shakes our hands. The NAACP gives the Nine and Mrs. Bates the Spingarn Medal. I am seventeen in September and I spend the summer around the jazz clubs.",
           "A scholarship arrives from a donor who will not give a name. Years later I learn it is John Hannah, the president of Michigan State University and the chairman of the President's Civil Rights Commission. <q>I am a proud Spartan. I bleed green and white.</q>",
           "<q>Well, for me, it was a great feeling of accomplishment that year that I had not only endured that, but been able to navigate it and that I was getting on with my life to the next step, going on to college. I felt that receiving that diploma I had accomplished something for myself and for other Black youngsters in Little Rock that would come behind me.</q>",
           "The photograph is the Nine with Mayor Wagner, 1958. I am in the back row, second from the left, behind the mayor's shoulder. In Little Rock, the governor is already planning what to do about the eight who are going back."],
    log="Summer 1958 — New York. A scholarship to Michigan State from a donor with no name.",
    buttons=[dict(text="Continue", target="g26")])

add(id="g26", type="review", title="MY CHRONICLE", photo="green_clinton_door_1997.jpg",
    buttons=[dict(text="What really happened →", target="g27")])

add(id="g27", type="end", title="WHAT REALLY HAPPENED", photo="green_clinton_medal_1999.jpg",
    lines=["Your route ends here: 1958.",
           "The eight who went back never got the year. On September 12, 1958, the Supreme Court in Cooper v. Aaron ordered Little Rock to continue integrating; the same day Governor Faubus signed a law letting him close any school under an integration order, and on September 15 he closed all four of the city's high schools. The Lost Year: 3,665 students, 750 of them Black, locked out; about half the Black students found no schooling at all. The schools reopened in August 1959. Daisy Bates's newspaper, starved of advertisers, closed that October.",
           "Ernest Green took his B.A. (1962) and M.A. (1964) at Michigan State, drove all night from Lansing to stand at the March on Washington on August 28, 1963, directed the A. Philip Randolph Education Fund placing young Black men in building-trades apprenticeships, and served as Assistant Secretary of Labor under President Carter, 1977 to 1981, then as a Washington investment banker.",
           "On November 9, 1999, in the East Room, President Clinton presented the Little Rock Nine the Congressional Gold Medal; Daisy Bates had died five days earlier. This photograph is that afternoon. On January 20, 2009, the Nine sat as invited guests at the inauguration of Barack Obama. Ernest Green is 85 as this is written."],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
