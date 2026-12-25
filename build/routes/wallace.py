# -*- coding: utf-8 -*-
# Route P — Perry Wallace, North Nashville → Pearl High → Vanderbilt No. 25 (the first Black varsity basketball player in the SEC)
# Sources (see research/wallace.md): every <q>…</q> below is Wallace's recorded speech read at the original web page of a
# secondary outlet: Frye Gaillard, "The Long Road Home," Vanderbilt Magazine, Fall 2004 (PDF); Jack Hurst, Nashville Scene, Feb 19, 2004;
# Bill Traughber, Commodore History Corner (vucommodores.com), Feb 2013; Frank Fitzpatrick, Philadelphia Inquirer, Mar 23, 2014;
# NPR Code Switch / All Things Considered, Dec 8, 2014 (WFAE/NHPR mirrors); WBUR Only A Game, Dec 6, 2014; WPLN, Dec 4, 2014;
# WMOT, Jan 14, 2015; AP, Sept 30, 2016; Vanderbilt Magazine 2016 as quoted by Vanderbilt Engineering news, Dec 4, 2017.
# Dates and scores: sports-reference.com Vanderbilt 1967-68, 1968-69, 1969-70 schedules; LSUsports.net Maravich game logs; TSSAA champions list.
# NOT quoted (per the memo): anything BOOK-RENDERED from Andrew Maraniss's "Strong Inside" (SI excerpt, HNN review), the 1966 Afro-American /
# Chicago Defender lines, and the 1970 Tennessean sentence — all WORDING UNVERIFIED; those beats are narrated, not quoted.
# Others' words (Skinner, Dillard) are attributed in the line itself. Purdy's 1970 reply is narrated, never quoted.
# Rule 4: every game-over is Wallace's own strategy mistake (taking the Northern offer, forfeiting, answering the crowd back, transferring,
# sitting out, staying in the locker room, retaliating, softening or declining the interview). None comes from what was done to him.
# Slurs, threats and spitting are referenced in plain words; no slur is printed. The player never enforces segregation. No suicide reference.
# Maravich appears as the named opponent (Jan 29, 1968; Mar 4, 1968; Jan 9 and Feb 17, 1969; Dec 11, 1969; Feb 14, 1970); he is scenery, not a decision.
# PHOTOS: no public-domain or CC photograph of Wallace himself exists online (memo §4). Every slide uses a documented place or a PD/CC period
# image: Nashville sit-ins 1960 (Tennessean photos, PD-not-renewed per Commons), the Pearl High building, Memorial Gymnasium (CC BY-SA 3.0,
# Vanderbilt Special Collections), Kirkland Hall (CC BY 4.0), Tad Smith Coliseum (CC BY 2.0), Maravich 1967/1970 and Rupp 1967 (PD, no notice),
# King 1964 (LoC, PD), Benton Chapel (CC BY-SA 3.0), Columbia Law (CC BY 2.0). Card = Memorial Gym (credit note in images/CREDITS_wallace.md).
# The Starkville freshman game has no free photo of the 1960s McCarthy Gym; that slide carries Memorial Gym with an honest credit note.
# Decisions (7): p5 North vs Vanderbilt · p8 Starkville halftime (go back out / forfeit / answer back) · p11 Dillard hurt: play on alone /
# transfer North / sit out the year · p15 Oxford halftime: the door alone / stay in the locker room · p19 the road: absorb it / let Skinner
# take it to the SEC office (BOTH GOOD: both really happened) / give the elbow back · p22 Senior Day: the illegal dunk / the layup
# (BOTH GOOD: the dunk is what he did; two points in a won game was a defensible call) · p24 the Tennessean: the truth / the good side only / decline.
# <!-- VERIFY --> list (fact not fixed by a primary source, or wording reaching us second-hand):
#   p3  Pearl 63, Treadwell 54 on March 19, 1966 — the day rests on one unsourced blog; the line says "March 1966"
#   p6  May 3, 1966 signing day and the Mar 29 campus visit — single source (Andscape 2017); Courier-Journal ran the story May 4
#   p8  the Starkville freshman game — date and score NOT FOUND; kicker says "WINTER 1966–67"
#   p9  "Rupp got the dunk banned" — Wallace's belief (Gaillard, Inquirer); the rule is usually tied to Lew Alcindor; line says so
#   p10 Northington leaving Kentucky "after about a year" — Wallace's phrasing on NPR; the line hedges with "the record says"
#   p16 his mother listening from a hospital bed, Feb 1968 — Maraniss on NPR 2014; hedged
#   p20 Hattie Wallace's death "about a year" before March 1970 — exact date NOT FOUND; line says "the winter before my senior season"
#   p23 All-SEC 1970 first team (Vanderbilt Athletics) vs second team (TSHF, Wikipedia, Vanderbilt Alumni) — line says "All-SEC"
#   p24/p25 the Tennessean story: date (Mar 8 or 9, 1970), Sutherland byline, exact wording; Purdy's reply — all WORDING UNVERIFIED, narrated
#   p27 the 1989 C.M. Newton invitation (Maraniss only); AU start year 1991/1992/1993 — line says "the early 1990s"

ROUTE = dict(
    id="wallace", name="Perry Wallace", short="WALLACE", color="#6FA3D8", music="titans.mp3",
    role="Vanderbilt No. 25 · the first Black varsity player in the SEC", years="1966–1970",
    portrait="card_wallace.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- 1948–1960: North Nashville
add(id="p0", type="intro", year="NORTH NASHVILLE, TENNESSEE · 1948 → 1960", title="PERRY WALLACE", photo="wallace_sitin_nash_smith_1960.jpg",
    lines=["I am Perry Wallace. I was born February 19, 1948, in Nashville, the youngest of six. My father lays brick and runs his own brick-cleaning company. My mother cleans office buildings downtown.",
           "She brings home the magazines the offices throw out. <q>I remember taking those magazines as a boy, and looking at all those people on the pages. These were people living better, and I wanted a part of what they had.</q>",
           "<q>Because of that dream, I said to myself at a very early age that I was going to be a student-athlete, probably at a big university up north.</q>",
           "Everything in my city is divided by color: the schools, the lunch counters, the parks, the gyms. I can dunk a basketball at twelve."],
    terms=[("SEGREGATION", "laws and customs that kept Black and white people in separate schools, seats and buildings")],
    buttons=[dict(text="Begin", target="p1")])

add(id="p1", type="story", year="FEBRUARY 1960 · DOWNTOWN NASHVILLE", title="THE LUNCH COUNTERS", photo="wallace_sitin_powell_1960.jpg", tick="1960-sitins",
    lines=["February 1, 1960: four college students sit down at a whites-only lunch counter in Greensboro, North Carolina, and will not leave. On February 13 the students of Fisk and Tennessee State and American Baptist do the same thing downtown, ten blocks from my house.",
           "I am twelve. I walk down to watch. <q>People were talking about the possibility of change. We were scared, but curious, especially as kids.</q>",
           "<q>We wanted to help, wanted to get involved, but there was also a lot of conflict and hostility -- white guys throwing rocks, calling you names, pointing guns at you.</q>",
           "The students do not hit back. They sit, they get arrested, more students sit down. By May the Nashville counters begin to serve Black customers."],
    terms=[("SIT-IN", "nonviolent direct action: sitting at a segregated counter and refusing to leave until served")],
    log="Feb 1960 — I was twelve. I walked downtown and watched the sit-ins.",
    buttons=[dict(text="Continue", target="p2")])

add(id="p2", type="story", year="FALL 1963 · PEARL HIGH SCHOOL", title="THE TRUMPET AND THE COACH", photo="wallace_pearl_high_2009.jpg",
    lines=["Brown v. Board of Education was decided when I was six: separate schools are not equal. Nashville's answer was one grade a year, starting with first grade in 1957. It has not reached me. Pearl is still the only Black high school in the city.",
           "<q>We all came along during the time of segregation. And don't fool yourself, it wasn't just a matter that 'well you all live over here, you all live over there.' No, this was separation with attitude.</q>",
           "My parents spent two hundred dollars on a trumpet, and I practice it for hours. Coach Cornelius Ridley hears me play in the band and asks me to come out for basketball.",
           "I keep the trumpet. I also keep growing."],
    terms=[("BROWN v. BOARD", "the 1954 Supreme Court ruling that struck down separate but equal in public schools")],
    log="1963 — Coach Ridley pulled me out of the band and onto the court.",
    buttons=[dict(text="Continue", target="p3")])

add(id="p3", type="story", year="MARCH 1966 · NASHVILLE", title="THIRTY-ONE AND OH", photo="wallace_pearl_high_2010.jpg", tick="1966-pearl", sfx="whistle",
    lines=["January 4, 1965: Pearl plays Father Ryan, a white Catholic school. It is the first time a Black school and a white school have met on a basketball court in Tennessee. We lose on a shot at the buzzer.",
           "This season nobody beats us. <q>Well we went 31-0.</q> The state tournament is open to every school for the first time. <q>It was the first year where black teams and white teams were able to compete against one another for the state championship. And we won it.</q>",
           "The final is Pearl 63, Treadwell of Memphis 54. I average almost nineteen rebounds a game. The record says the final fell in March 1966; I know which night it was.",
           "At graduation I will be first in my class. My best friend Walter Murray is second."],
    log="March 1966 — Pearl went 31-0 and won Tennessee's first integrated state title.",
    buttons=[dict(text="Continue", target="p4")])

add(id="p4", type="story", year="MARCH 19, 1966 · COLLEGE PARK, MARYLAND", title="TEXAS WESTERN", photo="wallace_rupp_1967.jpg", tick="1966-texas-western",
    lines=["The same month, the NCAA final. Texas Western starts five Black players against Adolph Rupp's all-white Kentucky and wins, 72-65. The game is on national television.",
           "Kentucky plays in the Southeastern Conference. So do Alabama, Auburn, Mississippi State, Ole Miss, LSU, Georgia, Florida, Tennessee and Vanderbilt. In the history of that league no Black player has ever had a basketball scholarship.",
           "It is the last major conference in the country without one.",
           "I have more than eighty scholarship offers on the dining-room table. Michigan. Purdue. Northwestern. Iowa. UCLA has called. So has Vanderbilt, four miles from my house."],
    terms=[("SEC", "the Southeastern Conference: the ten big Southern universities that played each other in sports")],
    log="March 19, 1966 — Texas Western beat Kentucky with five Black starters.",
    buttons=[dict(text="Continue", target="p5")])

# ---------------------------------------------------------------- Spring 1966: the living room
add(id="p5", type="decision", year="SPRING 1966 · THE WALLACE LIVING ROOM", title="NORTH, OR FOUR MILES FROM HOME", photo="wallace_kirkland_hall.jpg",
    lines=["<q>I didn't consider the south because when I grew up, the south wasn't considering me or people like me.</q> I have visited Michigan, Purdue, Northwestern and Iowa. The plan since the magazines was always north.",
           "Then Vanderbilt's coach, Roy Skinner, sits down in our house. He calls my parents Mr. and Mrs. Wallace. My parents are asking themselves, in my telling of it, <q>Who is this man who wants to take our son into dangerous territory?</q> <q>And they liked what they saw.</q>",
           "The recruiters from other schools keep reminding me that no Black player has ever played in the SEC. That is their angle. It is also the truth. Vanderbilt is all-white on the court, and the road games are in Mississippi and Alabama.",
           "<q>I had a sense of possibility. I had a sense that I could play some role.</q> My parents will be able to watch me at home. They will not go to the road games, and I will not want them to."],
    terms=[("GRANT-IN-AID", "an athletic scholarship: tuition, room and board in exchange for playing")],
    buttons=[dict(text="Sign with Vanderbilt. Stay near my parents and be the first.", target="p6", good=True,
                  log="May 3, 1966 — I signed with Vanderbilt. First Black scholarship basketball player in the SEC."),
             dict(text="Take Michigan. The Big Ten is integrated and it was always the plan.", target="pg1")])

add(id="pg1", type="gameover", cut="clock", back="p5",
    lines=["I sign with Michigan. Ann Arbor is integrated, the crowds are loud and nobody spits.",
           "In Nashville, Roy Skinner's grant-in-aid form stays blank. The SEC's first Black basketball player will be somebody else, some other year."],
    fact="What really happened: Wallace signed Vanderbilt's grant-in-aid on May 3, 1966, the first Black scholarship basketball player in the Southeastern Conference. He later said he chose it with eyes open: the engineering school, his family close by, and a sense that he could play some role.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p6", type="story", year="MAY 3, 1966", title="THE SIGNATURE", photo="wallace_memorial_gym.jpg", sfx="pen",
    lines=["I sign. The newspapers call it the first Black basketball scholarship in the history of the SEC. Chancellor Alexander Heard has backed the step; Vanderbilt's first Black undergraduates arrived only two years ago.",
           "The death threats start before I accept. Letters, phone calls. My family keeps most of them from me for years.",
           "About a week later Coach Skinner signs a second Black player, Godfrey Dillard, a guard from Detroit. He has never lived in the South.",
           "Memorial Gymnasium's floor is raised above the stands, and the team benches sit under the baskets instead of along the sideline. I will play there for three years."],
    terms=[("CHANCELLOR", "the head of the university")],
    log="May 1966 — Godfrey Dillard of Detroit signed a week after me. Two of us.",
    buttons=[dict(text="Continue", target="p7")])

add(id="p7", type="story", year="SUMMER → FALL 1966 · VANDERBILT", title="THE THIRD CLASS", photo="wallace_kirkland_hall.jpg", tick="1966-vandy",
    lines=["I enroll in the summer to start on engineering. In the fall I am in the third class at Vanderbilt to include Black undergraduates. There are very few of us.",
           "I go to a church near campus. The elders ask me not to come back; older members have threatened to change their wills. <q>I didn't hang my head. I wasn't really hurt. The old instincts of segregation kicked in. I simply understood that this was one of those places in the South where colored people weren't welcome.</q>",
           "In the dormitory the word gets shouted down the hall at night. In the cafeteria the stares make me think about getting up and running. I do not.",
           "Godfrey is different. He grew up in Detroit, and he says what he thinks. In my words, years later, he <q>didn't know how to be a slave.</q> We room together. Freshmen cannot play varsity, so we are the freshman team."],
    terms=[("FRESHMAN RULE", "until 1972 first-year students could not play on the varsity team")],
    log="Fall 1966 — A church asked me not to return. I did not go back.",
    buttons=[dict(text="Continue", target="p8")])

# ---------------------------------------------------------------- Winter 1966–67: Starkville
add(id="p8", type="decision", year="WINTER 1966–67 · STARKVILLE, MISSISSIPPI", title="HALFTIME ON THE BENCH", photo="wallace_memorial_gym.jpg",
    lines=["Ole Miss has already cancelled its freshman game against us and called it a scheduling problem. Mississippi State does not cancel.",
           "The crowd in Starkville spits at us, screams the word, and throws things onto the floor from the first warm-up. Godfrey and I are the only Black players on the floor.",
           "At halftime we sit on the bench holding hands. <q>We were trying to be in denial. We didn't want it to be this bad. But it was such an outrageous display of racism, like the blaring of trombones. The crowd was starting to shatter our denial.</q>",
           "The second half is in two minutes. Coach is looking at us."],
    buttons=[dict(text="Go back out for the second half. Keep hold of Godfrey's hand until the horn.", target="p9", good=True,
                  log="Winter 1966–67, Starkville — We went back out for the second half, hand in hand."),
             dict(text="Ask Coach to pull us off the floor. Ole Miss forfeited rather than face us; let State forfeit too.", target="pg2"),
             dict(text="Go back out and answer the first man who spits. One word back, so they know we hear them.", target="pg3")])

add(id="pg2", type="gameover", cut="blank", back="p8",
    lines=["We stay on the bench. The game is recorded as a forfeit, and the crowd in Starkville gets exactly the story it came for.",
           "The next arena hears that the Vanderbilt freshmen can be run off with enough noise."],
    fact="What really happened: Wallace and Dillard went back out and Vanderbilt won the game. Wallace said later that the crowd was trying to shatter their denial; it did not shatter the team. The SEC schools that refused to host Black players had already made their choice; he made his.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="pg3", type="gameover", cut="brass", back="p8",
    lines=["I answer back once. The referee hears me and not them. Technical foul.",
           "The newspapers in Mississippi print my word and none of theirs. Coach Skinner's complaint to the league office now has an answer: the boy is a troublemaker."],
    fact="What really happened: Wallace never answered the crowds. He said later that he needed to be a model person and that, psychologically, it was important to block things out. His coach, not he, filed the complaints with the SEC about the treatment and the officiating.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p9", type="story", year="SPRING 1967 · LEXINGTON, KENTUCKY", title="THE DUNK AND MR. RUPP", photo="wallace_rupp_1967.jpg",
    lines=["Freshman game at Kentucky. I dunk. On the Kentucky bench Adolph Rupp, the winningest coach in the country, watches me do it. In my words: <q>He just threw a fit.</q>",
           "<q>Dunking, in a way, typified what a lot of people felt about blacks in basketball. It was threatening.</q>",
           "That spring the NCAA bans the dunk from college basketball, starting next season. I will always believe Rupp pushed for it; most of the country says the rule was written for Lew Alcindor at UCLA. Either way my best shot is gone for the rest of my career.",
           "<q>It forced me to improve my overall offensive game. I was not a good shooter in the beginning, and I became a very good shooter.</q>"],
    terms=[("THE DUNK BAN", "from 1967 to 1976 a dunk in a college game was illegal and the basket did not count")],
    log="Spring 1967 — I dunked in front of Rupp. The NCAA banned the dunk that spring.",
    buttons=[dict(text="Continue", target="p10")])

# ---------------------------------------------------------------- Fall 1967: alone
add(id="p10", type="story", year="OCTOBER 1967 · MEMORIAL GYMNASIUM", title="GODFREY'S KNEE", photo="wallace_memorial_gym.jpg",
    lines=["Sophomore year. We are eligible for the varsity at last. In a late-October workout Godfrey's knee gives out. He is finished for the season.",
           "In September a Kentucky football player named Nat Northington became the first Black athlete to play in a varsity game in the SEC. The record says he leaves Kentucky within about a year.",
           "That makes the arithmetic simple. When the season opens on December 2, I will be the only Black varsity basketball player in the entire conference, in every gym, on every trip into Mississippi and Alabama.",
           "Godfrey says it plainly, years later: <q>Nobody wants to go to war alone.</q>"],
    log="Oct 1967 — Godfrey tore up his knee. I would be the only one.",
    buttons=[dict(text="Continue", target="p11")])

add(id="p11", type="decision", year="NOVEMBER 1967", title="ALONE IN THE LEAGUE", photo="wallace_memorial_gym.jpg",
    lines=["Coach Skinner has my name in the starting lineup. The schedule says Alabama on January 2, Auburn, Mississippi State, LSU, Ole Miss, Kentucky.",
           "<q>I wasn't interested in being a pioneer, or making history, or doing any of that. That was not — and still isn't, quite frankly — my personality.</q>",
           "<q>My attitude was just: Drop me off at Detroit and leave me the hell alone.</q> The schools that recruited me in 1966 all play in integrated leagues. Godfrey will be back next fall.",
           "The engineering classes are going well. My parents are four miles away."],
    buttons=[dict(text="Play. Take the floor on December 2 as the only one and finish the season.", target="p12", good=True,
                  log="Nov 1967 — I stayed and played the season alone."),
             dict(text="Transfer north. Sit the year the rules require, then play in a league that wants me.", target="pg4"),
             dict(text="Redshirt this season. Wait for Godfrey's knee so the two of us go in together next fall.", target="pg5")])

add(id="pg4", type="gameover", cut="clock", back="p11",
    lines=["I transfer. The rules cost me a year on the bench in a Northern gym, and the engineering credits do not all move with me.",
           "In the SEC the first Black basketball player is still nobody, and the schools that wanted it that way say so."],
    fact="What really happened: Wallace stayed. He played at SMU on December 2, 1967, and in every SEC arena that season, the only Black varsity basketball player in the league. Nat Northington, Kentucky's football pioneer, left Lexington; Wallace's biographer wrote that Wallace saw a pioneer's responsibility as including not quitting.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="pg5", type="gameover", cut="blank", back="p11",
    lines=["I sit the season out. Vanderbilt goes to Starkville and Oxford and Baton Rouge with an all-white team, and the crowds have nothing to shout about.",
           "A year later Godfrey is told he will play on the B team. He leaves. Now there are none of us."],
    fact="What really happened: Wallace played the 1967-68 season alone, 20 wins and 6 losses. Dillard returned the next fall, was moved to the B team, which both men blamed on his campus activism, and left Vanderbilt. He finished at Eastern Michigan and became a civil-rights lawyer.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p12", type="story", year="DECEMBER 2 AND 4, 1967", title="THE FIRST", photo="wallace_memorial_gym.jpg", tick="1967-wallace-sec", sfx="whistle",
    lines=["December 2, 1967, Moody Coliseum, Dallas. Vanderbilt 88, SMU 84. I am the first Black varsity basketball player in the history of the Southeastern Conference.",
           "December 4, Memorial Gymnasium. Auburn, our first league game. Vanderbilt 78, Auburn 65. I score fourteen.",
           "At home the crowd is ours: a full house, the raised floor, the band. The road is where the SEC will tell me what it thinks.",
           "My teammates are decent to me. Nobody talks about what the next two months will be."],
    log="Dec 2, 1967 — Vanderbilt 88, SMU 84. The first Black varsity player in the SEC.",
    buttons=[dict(text="Continue", target="p13")])

add(id="p13", type="story", year="JANUARY 27–29, 1968 · STARKVILLE AND BATON ROUGE", title="THE PISTOL", photo="wallace_maravich_1967.jpg",
    lines=["January 27, at Mississippi State. The spitting starts in warm-ups. We win, 90-69. Years from now, asked about those arenas, I will say: <q>There's one scene that stands out forever in my mind — and it is that of what looked like three generations of a family, and all of them were spitting, screaming, calling me names, and threatening me. This was just great sport for them.</q>",
           "January 29, at LSU. Their sophomore guard is Pete Maravich, floppy socks, a mop of hair, the best scorer anyone has ever seen. He scores 54 points on us. We win anyway, 99-91.",
           "<q>They made that be known at the games with the catcalls and the screams and with the threats and with the spitting on you. And some referees, but not all of them, allowed the players to play a lot more physically against you. Against me, that is to say.</q>",
           "The team hotel hands us our keys, feeds us in a private room, and keeps me off the street. <q>They did not go to the road games and I did not want them to go to the road games.</q> That is my family."],
    terms=[("PETE MARAVICH", "LSU's guard, 1967–70; still the top scorer in college basketball history, 44 points a game")],
    log="Jan 29, 1968 — Maravich scored 54 at Baton Rouge. We won 99-91.",
    buttons=[dict(text="Continue", target="p14")])

# ---------------------------------------------------------------- Feb 10, 1968: Oxford
add(id="p14", type="story", year="FEBRUARY 10, 1968 · OXFORD, MISSISSIPPI", title="THE FIRST HALF", photo="wallace_tad_smith_coliseum.jpg",
    lines=["Ole Miss. Six years ago it took federal marshals and the Army to put one Black student, James Meredith, in a classroom on this campus. Tonight the new coliseum is full.",
           "I have mononucleosis and I have been in a slump for weeks. From the first whistle the crowd screams the word and threats of lynching. Every time I miss, the building laughs.",
           "Late in the first half I go up for a rebound and an elbow catches me under the left eye. For a moment I cannot see. There is no foul. Our student manager apologizes to me on the way to the locker room, as if it were his fault.",
           "Halftime. Vanderbilt 41, Ole Miss 35."],
    terms=[("JAMES MEREDITH", "the first Black student at Ole Miss, enrolled under federal guard in October 1962")],
    log="Feb 10, 1968, Oxford — An elbow under the eye, no foul, and the building laughing.",
    buttons=[dict(text="Continue", target="p15")])

add(id="p15", type="decision", year="FEBRUARY 10, 1968 · HALFTIME · THE LOCKER-ROOM DOOR", title="THE DOORWAY", photo="wallace_tad_smith_coliseum.jpg",
    lines=["The trainer works on my eye while the team goes back out. When I look up, the locker room is empty. My teammates are at the far end of the floor, warming up.",
           "Between me and them is the doorway, and the crowd, waiting for me to come through it alone.",
           "<q>There were some good and decent people, but I also realized at that moment how much I had to carry this thing by myself.</q>",
           "The eye is swelling shut. The trainer can tell Coach anything I ask him to."],
    buttons=[dict(text="Walk through the door alone and across the floor to the team.", target="p16", good=True,
                  log="Feb 10, 1968 — I walked out of that locker room alone and across the floor."),
             dict(text="Stay in the locker room. Have the trainer tell Coach the eye is closing and sit the half.", target="pg6")])

add(id="pg6", type="gameover", cut="gavel", back="p15",
    lines=["I sit. The eye is a real injury and nobody at Vanderbilt blames me.",
           "In Oxford they tell the story their way: the Black player would not come out of the locker room. It is the only story from that night that travels."],
    fact="What really happened: Wallace walked out alone, scored Vanderbilt's first two baskets of the second half, and finished with 14 points and 11 rebounds in a 90-72 win. He said that doorway was the thing he remembered most in his life, and that the night ended his slump.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p16", type="story", year="FEBRUARY 10, 1968 · THE SECOND HALF", title="TWENTY TO FOUR", photo="wallace_tad_smith_coliseum.jpg", sfx="whistle",
    lines=["I walk. The noise comes down on me from every side. A small knot of Vanderbilt people near the door cheers me the whole way across.",
           "I score our first basket of the half, and the second. We run off twenty points to their four. Final: Vanderbilt 90, Ole Miss 72. Fourteen points, eleven rebounds.",
           "<q>I had been in a slump. I had mononucleosis. But what Ole Miss created was a stark mandate to do well.</q> <q>I came out of my slump at Ole Miss. Once I did that, I really came back as a player.</q>",
           "The record says my mother listened to the game on the radio from a hospital bed in Nashville. In March we finish 20 and 6. Maravich scores 42 in our gym and we beat LSU by 29."],
    log="Feb 10, 1968 — Vanderbilt 90, Ole Miss 72. I came out of the slump in Oxford.",
    buttons=[dict(text="Continue", target="p17")])

add(id="p17", type="story", year="APRIL 4, 1968 · MEMPHIS", title="DR. KING", photo="wallace_mlk_1964.jpg", tick="1968-mlk",
    lines=["April 4, 1968, just after six in the evening. Dr. Martin Luther King Jr. is shot on the balcony of the Lorraine Motel in Memphis, two hundred miles down the road from my dormitory. He is thirty-nine. He dies within the hour.",
           "He came to Memphis for the city's striking sanitation workers. Cities burn that week: Washington, Chicago, Baltimore.",
           "On campus, most people say nothing to me about it, the way most people say nothing to me about anything. That is how I will describe it years later: a <q>profound type of ignoring, because they were ignoring your existence and they were ignoring your very humanity as a person.</q>",
           "Godfrey helps found the Afro-American Student Association. Students are talking about Black Power. I go to class and to practice."],
    log="April 4, 1968 — Dr. King was killed in Memphis. On campus, silence.",
    buttons=[dict(text="Continue", target="p18")])

add(id="p18", type="story", year="FALL 1968 · JUNIOR YEAR", title="GODFREY LEAVES", photo="wallace_kirkland_hall.jpg",
    lines=["Godfrey's knee is healed. The coaches tell him he will play on the B team. He and I both believe it is his activism, not his knee. He leaves Vanderbilt. He will finish at Eastern Michigan and go to law school.",
           "I am the only one again, and now there is no one coming.",
           "Some white students invite me to their church. <q>I said, 'Thanks, but no thanks, because I am tired and weary of this race thing. I am tired of the pioneering. I don't want to take on any more.'</q>",
           "January 9, 1969: Maravich comes to Memorial Gym and scores 38; we win by two, 94-92. In February we go back to Oxford and lose. Then Baton Rouge, Auburn, Starkville."],
    log="Fall 1968 — Godfrey left. I was the only one again.",
    buttons=[dict(text="Continue", target="p19")])

# ---------------------------------------------------------------- the road, 1968–69
add(id="p19", type="decision", year="FEBRUARY 1969 · OXFORD, BATON ROUGE, AUBURN", title="THE WHISTLE THEY SWALLOW", photo="wallace_maravich_1967.jpg",
    lines=["Every road night is the same. The word from the stands, the spit on the warm-up jacket, and under the basket the elbows and forearms that some referees let go. <q>In those gyms, as hostile as they were, it took a lot for a referee to have some integrity.</q>",
           "The crowd knows exactly what is happening under the basket, and it is the part of the night they like best.",
           "<q>I needed to be a model person.</q> <q>Psychologically, it was important to block things out.</q> Those are my rules. They are hard to keep with the wind knocked out of you.",
           "Coach Skinner has complained to the league office about the officiating and the treatment. The next hard foul is coming on the next rebound."],
    terms=[("SPORTSMANSHIP TROPHY", "the SEC award voted each year by the league's own players to the player who conducts himself best")],
    buttons=[dict(text="Take the hit. Say nothing, get back on defense, and win the game.", target="p20", good=True,
                  log="1968–69 — I took the hits and said nothing. The league's players noticed."),
             dict(text="Say nothing on the floor. After the game, give Coach the details for his letter to the SEC office.", target="p20", good=True,
                  log="1968–69 — I took the hits and let Coach Skinner carry it to the league office."),
             dict(text="Give the next forearm back, hard. Fouls get called both ways; make the referee see it.", target="pg7")])

add(id="pg7", type="gameover", cut="tackle", back="p19",
    lines=["I give it back. This time the referee sees everything. Flagrant foul, and the building comes to its feet.",
           "The story in the Mississippi papers is the Black player who started a fight. Every road gym for the next year has a reason."],
    fact="What really happened: Wallace never retaliated in three varsity seasons. In 1970 the players of the Southeastern Conference voted him the league's Sportsmanship Trophy. He said later that he approached the Deep South trips with dread of being shot, and that blocking it out was the only way through.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p20", type="story", year="1969 · NORTH NASHVILLE", title="MY MOTHER", photo="wallace_pearl_high_2010.jpg",
    lines=["In my junior year, the record says about a year before my last game, my mother dies. Hattie Wallace, who cleaned the office buildings and brought home the magazines.",
           "She never saw a road game in person, because I did not want her in those buildings.",
           "I made my mother a promise. I do not say what it is out loud to anyone.",
           "In the fall my teammates elect me captain. I am the only Black player on the team and the only one in the league, and they vote for me."],
    log="1969 — My mother died. I made her a promise about how I would finish.",
    buttons=[dict(text="Continue", target="p21")])

add(id="p21", type="story", year="DECEMBER 11, 1969 → FEBRUARY 28, 1970", title="SIXTY-ONE", photo="wallace_maravich_1970.jpg",
    lines=["December 11, 1969, Baton Rouge. Maravich scores 61 points against us, a new SEC record, in front of 10,648 people. LSU 109, Vanderbilt 86. Two nights later we win at Mississippi State, 93-79.",
           "January 31, 1970, Memorial Gym: we beat Kentucky, ranked second in the country, 89-81. February 14: Maravich again, 38 points, 15,581 people in our gym, and LSU beats us for the first time in six years.",
           "February 28, Lexington. Kentucky is ranked first. We lose 90-86. Then Knoxville. Those are the last two road trips of my life in this league.",
           "One home game left. Mississippi State, March 7. Senior Day."],
    log="Dec 11, 1969 — Maravich scored 61 on us. Feb 1970 — the last road trips.",
    buttons=[dict(text="Continue", target="p22")])

# ---------------------------------------------------------------- Senior Day
add(id="p22", type="decision", year="MARCH 7, 1970 · MEMORIAL GYMNASIUM · THE LAST SECONDS", title="SENIOR DAY", photo="wallace_memorial_gym.jpg", tick="1970-wallace-last", sfx="whistle",
    lines=["My last game. Mississippi State, the school whose crowd met Godfrey and me as freshmen. I have 28 points and 27 rebounds. We lead, 78-72. The clock is almost gone.",
           "The ball comes to me under our basket with nobody between me and the rim.",
           "The dunk has been illegal for three seasons. If I dunk, the officials wave it off and the two points do not count. If I lay it in, they count, and the game ends the way every other game has ended.",
           "I made a promise to my mother."],
    buttons=[dict(text="Dunk it. Let them wave it off.", target="p23", good=True,
                  log="March 7, 1970 — 28 points, 27 rebounds, and the illegal dunk at the end."),
             dict(text="Lay it in. Two points that count, and a win.", target="p23", good=True,
                  log="March 7, 1970 — 28 points, 27 rebounds, and the layup to finish.")])

add(id="p23", type="story", year="MARCH 7, 1970 · AFTER THE HORN", title="SLAM DUNK", photo="wallace_memorial_gym.jpg",
    lines=["What I did was dunk it. The officials wave it off. The crowd at Memorial Gym stands anyway. Vanderbilt 78, Mississippi State 72.",
           "<q>Yeah, that's what I wanted. To make a statement. And I had made a promise to my mother, and I kept it best that last game.</q>",
           "<q>And the pièce de la resistance was the dunk at the end. The illegal dunk. And that basically said, well, these segregation laws were illegal laws. They were the law, but they weren't just. And so this is what I think of all those unjust, illegal rules. There it is. Slam dunk.</q>",
           "Season: 17.7 points and 13.5 rebounds a game. All-SEC. The league's players vote me the SEC Sportsmanship Trophy. The students vote me Bachelor of Ugliness, Vanderbilt's name for its most popular man on campus."],
    log="March 7, 1970 — The dunk was waved off. The statement was not.",
    buttons=[dict(text="Continue", target="p24")])

# ---------------------------------------------------------------- March 8, 1970: the interview
add(id="p24", type="decision", year="MARCH 8, 1970 · THE DAY AFTER", title="THE REPORTER", photo="wallace_kirkland_hall.jpg",
    lines=["Frank Sutherland of the Nashville Tennessean wants an interview about the four years. He will put it on the front page. Vanderbilt expects the story every pioneer is supposed to tell: it was hard, the people were good, it worked out.",
           "Some of that is true. My teammates were decent. The chancellor took a risk. I am about to graduate in electrical engineering.",
           "The rest is also true: the arenas, the spitting, the church, the dorm, the years of being known by name and not known at all. Nobody on this campus has ever asked.",
           "<q>I felt that a pioneer who comes back from exploring the West and just says, 'OK, it's cool,' comes back east... Well, I don't think the pioneers would have been doing their job when they came back from the West.</q> I know what this will cost me in this town."],
    buttons=[dict(text="Tell him the whole four years, the loneliness and the arenas, on the record.", target="p25", good=True,
                  log="March 8, 1970 — I told the Tennessean the truth. Front page."),
             dict(text="Give him the good side on the record. The rest can wait until I have the diploma in hand.", target="pg8"),
             dict(text="Decline the interview. The 28 and 27 and the dunk said it; let the box score speak.", target="pg9")])

add(id="pg8", type="gameover", cut="paper", back="p24",
    lines=["I give him the happy ending. The story runs on the sports page and everybody in Nashville feels fine.",
           "The next Black player to sign in this league walks into the same arenas thinking they are fine too."],
    fact="What really happened: Wallace told the truth. He said later that the Vanderbilt community had not been given the benefit of the facts, that he finished his job in newspaper articles, one big one with the Nashville Tennessean, and that reconciliation without the truth is just acting.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="pg9", type="gameover", cut="gavel", back="p24",
    lines=["I say no thank you and go to class. The box score does not mention the word, the spit, or the church.",
           "Thirty years from now the story of what it was really like will be told by someone else, or not at all."],
    fact="What really happened: Wallace gave the interview. He said he understood at the time that people would not understand, and that telling about ten percent of it made a lot of people very mad. He told it anyway, in his own words, while he was still a student.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="p25", type="story", year="MARCH → JUNE 1970", title="THE PHONES RING", photo="wallace_kirkland_hall.jpg", sfx="camera",
    lines=["The story runs on the front page. The record of what I said is that I had been there by myself, that many people knew my name but were not interested in knowing me, and that I was not treated badly so much as not treated at all.",
           "The phones at the newspaper and the university ring all day. Subscriptions are cancelled. Callers say I am ungrateful. A vice chancellor tells the same reporter that I have become bitter and have made a lot of people unhappy. Coach Skinner says, in his words, <q>I think Perry was trying to help us.</q>",
           "<q>It's a gritty, dirty, ugly business. And most people are not up for it, including the people who lead and govern the institutions.</q> <q>They are around for the celebration, but not around for the hard part.</q>",
           "In the spring I graduate with a Bachelor of Engineering. The Philadelphia 76ers draft me in the fifth round. <q>I understood at the time that people wouldn't understand, and I left town after graduation. I just resumed my plan to go up North. I knew I was going to have to live somewhere else.</q>"],
    log="Spring 1970 — Graduated in engineering. Left Nashville, as planned since the magazines.",
    buttons=[dict(text="Continue", target="p26")])

add(id="p26", type="review", title="MY CHRONICLE", photo="wallace_benton_chapel.jpg",
    buttons=[dict(text="What really happened →", target="p27")])

add(id="p27", type="end", title="WHAT REALLY HAPPENED", photo="wallace_columbia_law.jpg",
    lines=["Your route ends here: 1970.",
           "Perry Wallace played one season of minor-league basketball, then went to Columbia Law School on a recommendation from the 76ers' coach and graduated in 1975. He was a Justice Department trial attorney, taught at the University of Baltimore, and from the early 1990s was a professor at American University's Washington College of Law in Washington, D.C., teaching environmental and corporate law. He married Karen Smyley, a French professor at Howard; they had a daughter, Gabrielle.",
           "Vanderbilt first invited him back in 1989. On February 21, 2004, it retired his No. 25 at Memorial Gymnasium, the third jersey in the school's history; he spoke to the team for fifty minutes first. Andrew Maraniss's biography Strong Inside came out in 2014 and the documentary Triumph premiered at Vanderbilt on December 4, 2017, three days after Wallace died of cancer in Rockville, Maryland, on December 1, 2017, at 69. The street past Memorial Gym is now Perry Wallace Way.",
           "In 2016 he said: <q>I am proud that I served well, helped to change Southern sports forever, and did it with truth and integrity.</q>"],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
