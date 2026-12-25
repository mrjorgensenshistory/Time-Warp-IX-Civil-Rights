# -*- coding: utf-8 -*-
# Route B — John Lewis, Troy → Nashville → the Freedom Ride → SNCC → Selma (1940–1966)
# Sources (all in research/lewis.md): House Office of the Historian oral history, Dec 11, 2014 (PD, raw-read); Southern Oral
# History Program interview A-0073, Nov 20, 1973 (UNC, raw-read); Lewis's March on Washington draft and delivered ending,
# crmvet.org/docs/mowjl.htm (raw-read); "Together, You Can Redeem the Soul of Our Nation," NYT July 30, 2020 (raw-read at crmvet);
# Obama eulogy July 30, 2020 (raw-read, MPR mirror) for the boyhood farm detail. Dates follow the documented record where Lewis's
# own recollection differs (Feb 13 not Feb 7; May 20 not May 21; Oct 7 Freedom Day; "about forty days" at Parchman).
# <q>…</q> = Lewis's recorded spoken words (House 2014, SOHP 1973) or words he spoke on Aug 28, 1963 (crmvet delivered ending);
# <em>…</em> = his own written words (the Aug 1963 draft, the 2020 essay). Nothing else is in quotation marks.
# WORDING UNVERIFIED items from the memo are NARRATED, never quoted: King's "boy from Troy" greeting (UVA/AJC retellings);
# the leaflet rules; Rustin's note; King's "doesn't sound like you"; Randolph's plea (EOP 1985); Lewis's reply to Sheriff Clark
# (EOP 1985); the Birmingham driver's line (EOP 1979); "I didn't take it personally" (SNCC Digital).
# Both-good fork: l17 (Aug 28, 1963) — "make the cuts" and "rewrite it with Forman and Cox" both really happened that morning.
# Game-overs come only from Lewis's own strategy mistakes (rule 4): pressing the family into the suit, waiting for police
# protection, blocking a blow, paying the fine, taking the cooling-off period, taking the Africa post, refusing Randolph,
# retreating or pushing through on the bridge, contesting the Kingston Springs revote, joining the Black Power turn.
# No slur is printed anywhere in this route ("the word they shout" is referenced only).
# <!-- VERIFY --> list:
#   l6  — Lawson workshops dated "1959" (Lewis says '58 and '59; the standard account is fall 1959 with test sit-ins Nov–Dec 1959).
#   l7  — the leaflet rule "do not strike back or curse if abused" is narrated; wording not checked against the original leaflet.
#   l8  — Will Campbell's warning: narrated from Lewis's SOHP account; Campbell's own words not read.
#   l8/l9 — "$50 fine" and "about 80 arrested" follow Wikipedia/standard chronology; Lewis says 98 arrested.
#   l13 — Parchman: "about forty days," released July 7, 1961 (Mississippi Today, seen in a search snippet only; Lewis says 37 days).
#   l18 — "about 250,000" at the March (standard NPS figure, not independently loaded).
#   l19 — Oct 7, 1963 Freedom Day in Selma (Lewis misdates it; verify against SNCC Digital); Dallas County 2.1% registered (SOHP, single source).
#   l20 — Freedom Summer totals (about 1,000 arrests, 37 churches burned) from Wikipedia's Freedom Summer article.
#   l25 — "17 hospitalized, about 50 treated" from Wikipedia; Lewis says "I think 17 of us were hurt." ABC's film interruption is the standard account.
#   l27 — Kingston Springs vote reported 60–22 and Worth Long's challenge, via Wikipedia / SNCC Digital summary.
#   l30 — House biography dates (Congress Jan 3, 1987; Medal Feb 15, 2011 for the 2010 class) read via House site summary; National Book Award 2016 via Wikipedia.
#   lewis_bloody_sunday_fbi.jpg — the only PD Bloody Sunday frame (FBI via NPS) is 400 px wide and was enlarged to 1200 px.

ROUTE = dict(
    id="lewis", name="John Lewis", short="LEWIS", color="#A3B86C", music="price.mp3",
    role="Troy → Nashville → Selma · nonviolence as a discipline", years="1940–1966",
    portrait="card_lewis.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- Pike County
add(id="l0", type="intro", year="PIKE COUNTY, ALABAMA · 1940s", title="JOHN LEWIS", photo="lewis_gees_bend_1937.jpg",
    lines=["I am John Robert Lewis. I was born February 21, 1940, on a tenant farm near Troy, in Pike County, Alabama. I am the third of ten children.",
           "<q>In 1944 my father bought a big farm -- a hundred and ten acres of land for three hundred dollars in southeast Alabama.</q>",
           "<q>We raised cotton, peanuts, corn and a few hogs, cattle.</q>",
           "Every school, every bus seat, every water fountain in this county has a sign on it that tells me where I may not go."],
    terms=[("JIM CROW", "the Southern laws and customs that kept Black and white people apart, by force")],
    buttons=[dict(text="Begin", target="l1")])

add(id="l1", type="story", year="THE FARM · 1940s", title="THE CHICKENS", photo="lewis_chickens_coffee_county_1941.jpg", sfx="wind",
    lines=["My job on the farm is the chickens. I feed them, I name them, and on Sunday I preach to them. When one is sold or cooked, I will not eat.",
           "I want school more than I want the field. Some mornings I hide under the house until the school bus comes, so my father cannot keep me home to pick cotton.",
           "My mother tells me that once I get something inside my head, no one can take it away from me.",
           "I want to be a preacher. There is no other job in this county where a Black man speaks and a room listens."],
    log="1940s — Pike County. The chickens, the school bus, and the signs on every door.",
    buttons=[dict(text="Continue", target="l2")])

add(id="l2", type="story", year="DECEMBER 1955 · THE RADIO", title="A VOICE FROM MONTGOMERY", photo="lewis_rosa_parks.jpg", tick="1955-montgomery",
    lines=["I am fifteen, in the tenth grade. On December 1 a seamstress named Rosa Parks refuses to give up her bus seat in Montgomery, fifty miles from our farm. The Black people of that city stop riding the buses.",
           "On the radio, station WRMA, a young preacher leads them. His name is Martin Luther King Jr. <q>During the bus boycott, you had to listen to the man.</q>",
           "<q>In a sense, he was my leader. He was a person that I thought was fighting and standing up and just doing those necessary things.</q>",
           "The boycott lasts 381 days. The buses give in. I decide that what he is preaching, I will do."],
    terms=[("BOYCOTT", "refusing to buy from or use a business until it changes")],
    log="Dec 1955 — Rosa Parks. The boycott. Dr. King on the radio.",
    buttons=[dict(text="Continue", target="l3")])

add(id="l3", type="story", year="NASHVILLE → MONTGOMERY · 1957–1958", title="THE BOY FROM TROY", photo="lewis_king_1964.jpg", tick="1958-lewis-king",
    lines=["Fall 1957. I enter American Baptist Theological Seminary in Nashville. No tuition; I work in the kitchen for it. I wanted Morehouse in Atlanta. There was no money.",
           "That winter I apply to Troy State College, the white college eight miles from home, to save the bus fare. <q>The school officials ignored the application all together.</q>",
           "So I write a letter to Dr. King. He writes back, with a round-trip Greyhound ticket to Montgomery.",
           "1958. I am eighteen. Attorney Fred Gray drives me from the bus station to First Baptist Church on Ripley Street. Dr. King and Ralph Abernathy are waiting. He asks whether I am the boy from Troy."],
    log="1958 — I wrote to Dr. King. He sent a bus ticket. We met in Montgomery.",
    buttons=[dict(text="Continue", target="l4")])

add(id="l4", type="decision", year="MONTGOMERY · 1958", title="THE LAWSUIT", photo="lewis_troy_square.jpg",
    lines=["Dr. King and Mr. Gray will back a federal lawsuit to make Troy State admit me. I would be the first. It would be in every paper in Alabama.",
           "I am eighteen. The suit needs my parents' signatures. The farm, the bank loan, the insurance, the roads home after dark: all of that goes into the case with their names.",
           "<q>My parents were literally afraid to file any type of action.</q> They tell me no."],
    terms=[("TEST CASE", "a lawsuit brought on purpose to get a court to strike down a law or practice")],
    buttons=[dict(text="Accept my parents' no. Go back to the seminary in Nashville and find another way.", target="l5", good=True,
                  log="1958 — My parents said no to the lawsuit. I accepted it and went back to Nashville."),
             dict(text="Ask Dr. King to file the suit in my name only and leave my parents out of it.", target="lg1"),
             dict(text="Keep pressing my parents to sign. Alabama needs a test case and it has to be somebody.", target="lg2")])

add(id="lg1", type="gameover", cut="gavel", back="l4",
    lines=["I ask Mr. Gray to file it in my name alone. He explains the law to me slowly.",
           "A minor cannot sue the State Board of Education. There is no case without their names on it."],
    fact="What really happened: <q>I was too young to file a suit against the State Board of Education.</q> Lewis went back to Nashville, where the Lawson workshops were about to begin.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="lg2", type="gameover", cut="blank", back="l4",
    lines=["I press them. My father stops answering. My mother asks who will buy the cotton when the gin in Troy will not take it.",
           "The suit is never filed. The seminary gives my kitchen job to someone else while I argue at home."],
    fact="What really happened: Lewis accepted his parents' decision. He said later that his mother thought he was <q>just literally crazy</q> when he joined the sit-ins two years later, and he did not blame her.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- Nashville
add(id="l5", type="story", year="NASHVILLE · 1959", title="LAWSON'S WORKSHOPS", photo="lewis_fisk_jubilee_hall.jpg",
    lines=["Tuesday nights at Clark Memorial Methodist Church, a minister named James Lawson teaches nonviolence. Not as a feeling. As a discipline you train for.",
           "We practice. One of us sits at a table. The others shove, curse, pour water on his head, pull the chair out. He does not answer. He does not raise a hand.",
           "Diane Nash from Fisk. Bernard Lafayette and James Bevel from my seminary. We are the ones who keep coming back.",
           "In November and December we test two department-store lunch counters downtown. They refuse to serve us. Now we know the policy."],
    terms=[("NONVIOLENT DIRECT ACTION", "breaking an unjust rule in public, on purpose, without fighting back")],
    log="1959 — Lawson's workshops. We trained for it.",
    buttons=[dict(text="Continue", target="l6")])

add(id="l6", type="story", year="FEBRUARY 1960", title="THE SIT-INS BEGIN", photo="lewis_woolworth_counter.jpg", tick="1960-sitins",
    lines=["February 1, 1960. Four students sit down at the Woolworth's lunch counter in Greensboro, North Carolina. The phone rings in Nashville. We are ready.",
           "February 13. One hundred twenty-four of us walk downtown in pairs and sit at the counters. The waitresses turn out the lights. We sit.",
           "I write the rules on one sheet and run it off on the seminary's mimeograph. Sit straight. Do not strike back or curse if abused. Do not laugh out. Love and nonviolence is the way.",
           "<q>It was a great feeling; it was my first real act of protesting against this system of segregation.</q>"],
    terms=[("SIT-IN", "sitting at a whites-only counter and asking to be served, and staying when refused")],
    log="Feb 13, 1960 — 124 of us sat down in Nashville. I wrote the rules.",
    buttons=[dict(text="Continue", target="l7")])

add(id="l7", type="decision", year="SATURDAY, FEBRUARY 27, 1960", title="THE WARNING", photo="lewis_woolworth_exterior.jpg",
    lines=["<q>It was a cold day in Nashville, we even had snow.</q> Will Campbell, a white minister who is with us, brings word from downtown: today the police will stand back and let the crowd at us. Then they will arrest us, not the crowd.",
           "I have never been arrested. In Pike County <q>you just don't get arrested.</q> My mother has already told me: <q>Get out of the movement, get out of that mess, what are you doing in that?</q>",
           "The others are putting on their coats."],
    buttons=[dict(text="Go downtown and take the seats. If they hit me, my hands stay on the counter.", target="l8", good=True,
                  log="Feb 27, 1960 — We went downtown anyway. I did not strike back."),
             dict(text="Go downtown, and if a man hits me, stand up and block the next blow.", target="lg4"),
             dict(text="Call it off for a week and ask Mayor West for police protection first.", target="lg3")])

add(id="lg3", type="gameover", cut="clock", back="l7",
    lines=["We wait for a promise of protection. The mayor's office says it will study the matter.",
           "The counters stay white for another week, then another. The students who were ready in February are studying for exams by April."],
    fact="What really happened: the students went downtown on February 27 knowing the police would not protect them. The arrests that day, and the students' refusal to pay the fines, are what moved Nashville.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="lg4", type="gameover", cut="tackle", back="l7",
    lines=["I stand up and catch his arm. For one second it feels right.",
           "The evening paper calls it a brawl between students and shoppers. The sit-ins stop being about the counter."],
    fact="What really happened: <q>We refused to strike back.</q> Lewis was hit, did not hit back, and was arrested with about 80 others. Nonviolence was the strategy, not a mood.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="l8", type="decision", year="FEBRUARY 27–29, 1960", title="THE FINE", photo="lewis_woolworth_counter.jpg", tick="1960-lewis-arrest", sfx="bank",
    lines=["A man hits me from behind at the counter. <q>I was hit, but never a lighted cigarette.</q> I keep my hands where they are. The police arrest us, not him. About 80 of us go to jail. We leave the store singing.",
           "Monday the judge finds us guilty of disorderly conduct: a fifty-dollar fine each, or the county workhouse.",
           "Black Nashville has raised the money. Our own lawyers advise paying and appealing. Diane Nash stands and tells the court that paying would mean we accept the guilt.",
           "<q>I didn't necessarily want to go to jail.</q>"],
    terms=[("JAIL, NO BAIL", "refusing to pay the fine so the arrest costs the city, not the movement")],
    buttons=[dict(text="Refuse to pay. Serve the time in the workhouse.", target="l9", good=True,
                  log="Feb 29, 1960 — Found guilty. We refused the fifty-dollar fine and took the workhouse."),
             dict(text="Pay the fifty dollars, appeal, and be back at the counters by Tuesday.", target="lg5")])

add(id="lg5", type="gameover", cut="broke", back="l8",
    lines=["We pay. The city banks the money and books the next group. Every arrest now costs us fifty dollars and the city nothing.",
           "By March the fund is empty and the counters are still white."],
    fact="What really happened: the Nashville students refused the fines and served their time. Lewis said later: <q>If I had to do it all over again, I would.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="l9", type="story", year="APRIL 19 – MAY 10, 1960", title="NASHVILLE GIVES", photo="lewis_fisk_jubilee_hall.jpg",
    lines=["April 19, 5:30 in the morning. A bomb tears the front off the home of Z. Alexander Looby, the Black lawyer who defends us. He lives.",
           "That afternoon thousands of us walk in silence to City Hall. On the steps Diane Nash asks Mayor Ben West, in front of the cameras, whether he thinks it is wrong to discriminate against a person because of his color. He says yes.",
           "May 10, 1960. Six downtown lunch counters serve Black customers. Nashville is the first major Southern city to do it.",
           "That same April, at Shaw University in Raleigh, students from across the South form a committee of our own. SNCC. Nashville is its backbone."],
    terms=[("SNCC", "the Student Nonviolent Coordinating Committee, the students' own civil rights organization, founded April 1960")],
    log="May 10, 1960 — Nashville's counters opened. SNCC was born that spring.",
    buttons=[dict(text="Continue", target="l10")])

# ---------------------------------------------------------------- the Freedom Ride
add(id="l10", type="story", year="MAY 4–10, 1961", title="THE FREEDOM RIDE", photo="lewis_montgomery_greyhound.jpg", tick="1961-rides",
    lines=["The Supreme Court has ruled that waiting rooms and lunch counters for interstate buses cannot be segregated. The South ignores it. CORE will test it: thirteen of us, Black and white, riding from Washington to New Orleans.",
           "May 4, 1961. Two buses leave Washington. My seatmate on the Greyhound is Albert Bigelow, a white Quaker who once sailed a boat into a nuclear test zone.",
           "May 9, Rock Hill, South Carolina. Men in the white waiting room knock us down. I do not press charges.",
           "May 10. I leave the ride for two days for an interview in Philadelphia: a two-year volunteer post in Africa. I plan to catch up with the buses in Birmingham."],
    terms=[("FREEDOM RIDE", "riding interstate buses through the South to test the Supreme Court's desegregation rulings")],
    log="May 4, 1961 — The Freedom Ride left Washington. Rock Hill on the 9th.",
    buttons=[dict(text="Continue", target="l11")])

add(id="l11", type="decision", year="NASHVILLE · MAY 15–17, 1961", title="THE COOLING-OFF PERIOD", photo="lewis_montgomery_greyhound2.jpg",
    lines=["May 14, Mother's Day. Outside Anniston, Alabama, a mob firebombs the Greyhound. In Birmingham the Trailways riders are beaten in the station. CORE calls the ride off. The riders fly out to New Orleans.",
           "Attorney General Robert Kennedy asks for a cooling-off period. The Philadelphia people want my answer on Africa.",
           "Diane Nash calls. The Nashville students have voted: if violence stops the ride, the ride is over for good. We will finish it. She needs someone to lead the first ten."],
    buttons=[dict(text="Lead the ten from Nashville to Birmingham. The ride goes on.", target="l12", good=True,
                  log="May 17, 1961 — CORE stopped. Nashville went on. I led the first ten to Birmingham."),
             dict(text="Take the cooling-off period and ask Washington for federal escorts before anyone rides.", target="lg6"),
             dict(text="Take the Africa post. Two years of service does more good than one more bus.", target="lg7")])

add(id="lg6", type="gameover", cut="clock", back="l11",
    lines=["We cool off. Washington says it is working on it.",
           "No bus leaves Birmingham. The ride ends where the mob stopped it, and the next time someone tests a waiting room, the mob knows what works."],
    fact="What really happened: the Nashville students refused the cooling-off period. Lewis led ten riders to Birmingham on May 17, 1961. The ride that would not stop forced the ICC to desegregate every interstate terminal by November 1.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="lg7", type="gameover", cut="blank", back="l11",
    lines=["I take the post. Two good years, a long way from Alabama.",
           "I come home in 1963 to a movement that learned to ride without me."],
    fact="What really happened: Lewis turned back from Philadelphia and rejoined the ride. Two years later he was chairman of SNCC and the youngest speaker at the March on Washington.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="l12", type="story", year="MONTGOMERY · MAY 20, 1961", title="THE BUS STATION", photo="lewis_montgomery_greyhound.jpg", tick="1961-montgomery",
    lines=["Birmingham first. Commissioner Bull Connor jails us, then drives us to the Tennessee line at two in the morning and leaves us by the tracks. An old Black couple hides us. I call Nash. We go back. No driver will take the bus.",
           "Saturday, May 20. A driver finally takes us. State troopers escort us to the Montgomery city line and turn around. The station is silent. Then it is not.",
           "<q>Angry mob of about a thousand ... Several of us were beaten and just left lying in the street.</q> I am hit with a crate and knocked unconscious. Nobody from the city comes.",
           "Sunday night we are inside First Baptist Church with Dr. King while a mob surrounds it. Federal marshals, then the National Guard, hold the doors. I have a patch on my head."],
    log="May 20, 1961 — Montgomery. Beaten at the bus station and left in the street.",
    buttons=[dict(text="Continue", target="l13")])

add(id="l13", type="story", year="JACKSON, MISSISSIPPI · MAY 24 – JULY 1961", title="PARCHMAN", photo="lewis_parchman.jpg",
    lines=["Tuesday the riders vote to go on to Jackson. May 24, 1961. I walk into the white waiting room in Jackson and am arrested. Sentence: a two-hundred-dollar fine and sixty-six days.",
           "We do not pay. They move us to Parchman, the state penitentiary. They strip us and hold us for hours, and keep a guard with a gun at the showers. I meet a rider named Stokely Carmichael.",
           "Jail, no bail. All summer, bus after bus arrives in Jackson, and Parchman fills with more than three hundred Freedom Riders. I am there about forty days.",
           "September 22, 1961. The Interstate Commerce Commission orders every bus terminal in the country desegregated by November 1. The signs come down."],
    terms=[("ICC", "the Interstate Commerce Commission, the federal agency that regulated buses that crossed state lines")],
    log="Summer 1961 — Parchman. Then the ICC order: the signs came down.",
    buttons=[dict(text="Continue", target="l14")])

# ---------------------------------------------------------------- SNCC and the March
add(id="l14", type="story", year="ATLANTA · JUNE 1963", title="CHAIRMAN", photo="lewis_portrait_1964.jpg", tick="1963-birmingham",
    lines=["April and May 1963. In Birmingham, Dr. King's campaign puts schoolchildren in the streets. Bull Connor answers with dogs and fire hoses, on every television in the country. On June 11 President Kennedy goes on the air and sends Congress a civil rights bill.",
           "<q>June of '63 I was elected chairman of SNCC and I moved to Atlanta.</q> I am twenty-three.",
           "<q>Between '63 and '66, I was arrested forty times.</q>",
           "June 22, the White House. The President wants to call off the march on Washington that A. Philip Randolph has planned. Mr. Randolph tells him the masses are restless and they are going to march."],
    terms=[("SCLC / SNCC", "Dr. King's ministers' organization, and the students' organization; allies, not the same")],
    log="June 1963 — Elected chairman of SNCC, age 23.",
    buttons=[dict(text="Continue", target="l15")])

add(id="l15", type="story", year="WASHINGTON · NIGHT OF AUGUST 27, 1963", title="THE SPEECH", photo="lewis_march_leaders2_1963.jpg",
    lines=["Tomorrow I speak at the Lincoln Memorial, sixth on the program, the youngest. Our SNCC staff has written the speech together and copies have gone to the press.",
           "Tonight Bayard Rustin sends word that some people have a problem with it. Archbishop O'Boyle, who gives the invocation, says he will not sit on the platform if I say it as written.",
           "The lines they object to are mine. <em>In good conscience, we cannot support, wholeheartedly, the administration's civil rights bill, for it is too little, and too late.</em> <em>I want to know, which side is the federal government on?</em>",
           "And: <em>We will march through the South, through the heart of Dixie, the way Sherman did.</em>"],
    log="Aug 27, 1963 — The night before the March. They want my speech changed.",
    buttons=[dict(text="Continue", target="l16")])

add(id="l16", type="decision", year="LINCOLN MEMORIAL · AUGUST 28, 1963 · MORNING", title="BEHIND THE STATUE", photo="lewis_march_lincoln_1963.jpg", tick="1963-march", sfx="camera",
    lines=["A quarter of a million people are filling the Mall. Behind Mr. Lincoln's statue, in a small room, Mr. Randolph, Dr. King and Rustin stand with me. James Forman and Courtland Cox from SNCC are at my side.",
           "Mr. Randolph is seventy-four. He has waited since 1941 for this day. He asks me, for the sake of staying together, to make the changes.",
           "Dr. King says the Sherman line does not sound like me. Forman and Cox are ready to help me rewrite, and ready to back me if I will not."],
    buttons=[dict(text="Make the cuts Mr. Randolph asks for. Keep the line that we cannot be patient.", target="l17", good=True,
                  log="Aug 28, 1963 — I cut the lines for Mr. Randolph and kept 'we cannot be patient.'"),
             dict(text="Sit down with Forman and Cox and rewrite the disputed lines together, right here.", target="l17", good=True,
                  log="Aug 28, 1963 — Forman, Cox and I rewrote the lines behind the statue."),
             dict(text="Refuse. Deliver it exactly as SNCC approved it. The Archbishop can stay in his seat.", target="lg8")])

add(id="lg8", type="gameover", cut="paper", back="l16",
    lines=["I refuse. The Archbishop leaves the platform. The afternoon papers lead with the split, not the march.",
           "Mr. Randolph does not look at me when I come off the stage."],
    fact="What really happened: Lewis said later that he could not say no to Mr. Randolph. He cut the Sherman line, 'too little and too late,' and 'which side is the federal government on?', and kept 'we cannot be patient.' The march held together.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="l17", type="story", year="LINCOLN MEMORIAL · AUGUST 28, 1963 · AFTERNOON", title="WAKE UP, AMERICA", photo="lewis_oval_office_1963.jpg",
    lines=["I step to the microphone with the new pages. The crowd runs back to the Washington Monument.",
           "<q>We will not stop. If we do not get meaningful legislation out of this Congress, the time will come when we will not confine our marching to Washington. We will march through the South, through the streets of Jackson, through the streets of Danville, through the streets of Cambridge, through the streets of Birmingham.</q>",
           "<q>But we will march with the spirit of love and with the spirit of dignity that we have shown here today.</q> <q>One man, one vote is the African cry. It is ours too. It must be ours.</q>",
           "<q>Wake up, America. Wake up!!! For we cannot stop, and we will not be patient.</q>",
           "At five o'clock the ten of us who spoke stand in the Oval Office with President Kennedy. He shakes every hand."],
    log="Aug 28, 1963 — 'We cannot stop, and we will not be patient.' Then the Oval Office.",
    buttons=[dict(text="Continue", target="l18")])

add(id="l18", type="story", year="NOVEMBER 22, 1963", title="DALLAS", photo="lewis_jfk_portrait.jpg", tick="1963-jfk",
    lines=["October 7, 1963. Freedom Day in Selma, Alabama. Black men and women stand in line all day at the Dallas County courthouse to register to vote. Sheriff Jim Clark's deputies watch the line. Almost no one gets in. In this county about two in a hundred eligible Black adults are registered.",
           "November 22. I am at a SNCC conference at Howard University when the word comes. President Kennedy is dead in Dallas.",
           "The civil rights bill he sent to Congress in June is still in committee. Lyndon Johnson of Texas is President now."],
    log="Nov 22, 1963 — Kennedy killed. The bill still in committee.",
    buttons=[dict(text="Continue", target="l19")])

add(id="l19", type="story", year="MISSISSIPPI · SUMMER 1964", title="FREEDOM SUMMER", photo="lewis_rfk_1964.jpg", tick="1964-freedom-summer",
    lines=["All winter and spring I travel the campuses recruiting students for Mississippi: a summer of voter registration and Freedom Schools in the most dangerous state in the country.",
           "June 21. Three of our workers, James Chaney, Andrew Goodman and Michael Schwerner, disappear near Philadelphia, Mississippi. On August 4 the FBI digs their bodies out of an earthen dam.",
           "By September: about a thousand arrests, eighty beatings, thirty-seven churches burned.",
           "In August the Mississippi Freedom Democratic Party asks the national convention in Atlantic City to seat it in place of the all-white delegation. It is offered two seats at large. <q>I didn't think the party was prepared to go that far.</q>"],
    terms=[("FREEDOM SUMMER", "SNCC and CORE's 1964 campaign to register Black voters in Mississippi")],
    log="Summer 1964 — Mississippi. Chaney, Goodman and Schwerner.",
    buttons=[dict(text="Continue", target="l20")])

add(id="l20", type="story", year="JULY 2, 1964", title="THE CIVIL RIGHTS ACT", photo="lewis_cra_signing_1964.jpg", tick="1964-cra", sfx="pen",
    lines=["July 2, 1964. President Johnson signs the Civil Rights Act on television, with Dr. King standing behind him.",
           "Lunch counters, bus stations, hotels, theaters: segregation in public places is now against federal law. So is turning a worker away for his race.",
           "It says almost nothing about the vote. In Selma, the courthouse line is still there, and the registrar is still asking the questions."],
    terms=[("CIVIL RIGHTS ACT OF 1964", "the federal law that banned segregation in public places and discrimination in hiring")],
    log="July 2, 1964 — The Civil Rights Act. The vote was not in it.",
    buttons=[dict(text="Continue", target="l21")])

# ---------------------------------------------------------------- Selma
add(id="l21", type="story", year="SELMA · JANUARY – MARCH 6, 1965", title="AS AN INDIVIDUAL", photo="lewis_leaders_1965.jpg",
    lines=["SNCC has worked Selma since 1962. In January Dr. King's SCLC comes in. Sheriff Clark tells me to my face: <q>John Lewis, you are an outside agitator ... an agitator is the lowest form of humanity.</q> I tell him I grew up ninety miles from here.",
           "The registrar's test asks Black farmers to <q>count the number of bubbles in a bar of soap, the number of jellybeans in a jar.</q>",
           "February 18, in Marion, a state trooper shoots Jimmie Lee Jackson as he shields his mother. He dies on the 26th. SCLC calls a march from Selma to the Capitol in Montgomery, fifty-four miles, for Sunday, March 7.",
           "Saturday night, March 6. SNCC's executive committee meets all night in an Atlanta restaurant basement and votes not to join. <q>I took the position that the people in Selma that we had been working with since 1962 wanted to march and that we should march with them.</q>",
           "<q>So the executive committee said, in effect, that we could march as individuals and not as representatives of SNCC. I went to Selma late that night.</q> I sleep on the floor of the Freedom House."],
    log="Mar 6, 1965 — SNCC voted no. I drove to Selma as an individual.",
    buttons=[dict(text="Continue", target="l22")])

add(id="l22", type="decision", year="EDMUND PETTUS BRIDGE · SUNDAY, MARCH 7, 1965", title="THE BRIDGE", photo="lewis_pettus_bridge.jpg", tick="1965-selma", sfx="wind",
    lines=["About six hundred of us leave Brown Chapel two by two. Hosea Williams and I walk in front. I expect to be arrested, not to reach Montgomery.",
           "At the top of the bridge we see them: a line of state troopers in helmets and gas masks across all four lanes, Sheriff Clark's possemen on horses behind them. We walk down to within fifty feet.",
           "<q>I'm Major John Cloud of the Alabama State Troopers. This is an unlawful march. It will not be allowed to continue.</q> He gives us two minutes.",
           "Hosea asks him: <q>Major, give us a moment to kneel and pray.</q> Behind us the line runs back across the river. The river is on both sides."],
    buttons=[dict(text="Stand where we are. Kneel and pray.", target="l23", good=True,
                  log="Mar 7, 1965 — We stood. We knelt. They came."),
             dict(text="Turn the line around and walk back to Brown Chapel before the two minutes are up.", target="lg9"),
             dict(text="Walk forward through them. Six hundred of us, fifty of them, and Montgomery is that way.", target="lg10")])

add(id="lg9", type="gameover", cut="panic", back="l22",
    lines=["We turn around. Six hundred people file back into Selma under the troopers' eyes. Nothing happens. There is nothing to film.",
           "Sunday night the networks run their movies without interruption."],
    fact="What really happened: Lewis and Williams did not turn back. <q>I felt that we had to stay there ... There was something that was said and you couldn't turn back.</q> The attack that followed went out on national television that night, and eight days later the President sent the Voting Rights Act to Congress.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="lg10", type="gameover", cut="tackle", back="l22",
    lines=["We push forward into the line. Now the film shows a crowd charging the police.",
           "Everything Lawson taught us, and everything Selma's people have risked since 1962, is spent in one minute on a bridge."],
    fact="What really happened: the marchers stood still and began to kneel. Lewis said of that moment: <q>It was a frightening moment, really terrifying.</q> They did not fight, and the country saw who did.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="l23", type="story", year="EDMUND PETTUS BRIDGE · MARCH 7, 1965", title="BLOODY SUNDAY", photo="lewis_bloody_sunday_fbi.jpg",
    lines=["<q>Troopers, advance.</q>",
           "<q>I was hit in the head by a state trooper with a nightstick. My legs went from under me. I don't know how I made it back across the bridge.</q> Tear gas. The horses. My skull is fractured.",
           "<q>I think 17 of us were hurt that day, and a group of nuns took care of us.</q> Before I let them take me to Good Samaritan Hospital, I speak at Brown Chapel:",
           "<q>I don't understand it, how President Johnson can send troops to Vietnam but cannot send troops to Selma, Alabama, to protect people who only desire to register to vote.</q>",
           "That night ABC breaks into its Sunday movie to show the film from the bridge. The country sees what Selma already knew."],
    log="Mar 7, 1965 — Bloody Sunday. Fractured skull. The country watched.",
    buttons=[dict(text="Continue", target="l24")])

add(id="l24", type="story", year="MARCH 15–25, 1965", title="SELMA TO MONTGOMERY", photo="lewis_selma_march_1965.jpg",
    lines=["March 15. In Selma, with Dr. King, we watch President Johnson address Congress and ask for a voting rights law. <q>He said, 'And we shall overcome,' Dr. King cried, and I cried too.</q>",
           "March 17. A federal judge, Frank Johnson, rules that we have the right to march. March 21, we cross the bridge again, this time with the Alabama National Guard under federal orders on both sides of the road.",
           "Four days. Fifty-four miles. Twenty-five thousand people reach the Capitol steps in Montgomery on March 25. <q>To walk into Montgomery on that day, it was like manna from heaven.</q>",
           "That night a Klansman's bullet kills Viola Liuzzo, a Detroit mother of five, as she drives marchers back to Selma on Highway 80."],
    log="Mar 25, 1965 — 25,000 of us reached Montgomery.",
    buttons=[dict(text="Continue", target="l25")])

add(id="l25", type="story", year="U.S. CAPITOL · AUGUST 6, 1965", title="THE VOTING RIGHTS ACT", photo="lewis_lbj_vra_1965.jpg", tick="1965-vra", sfx="pen",
    lines=["August 6, 1965. President Johnson signs the Voting Rights Act in the Capitol. Dr. King, Rosa Parks and I are in the room. He hands me one of the pens.",
           "No more literacy tests. Federal registrars in the counties that kept us out. In a side room afterward he tells us to go home and get our people registered.",
           "<q>The Voting Rights Act of 1965 freed all of America ... It freed politicians to be human.</q>",
           "<q>After the Voting Rights Act my father and mother became registered and they attended the meetings of local political clubs in the county.</q> Pike County, Alabama. My parents vote."],
    terms=[("VOTING RIGHTS ACT OF 1965", "the federal law that banned literacy tests and sent federal registrars into the South")],
    log="Aug 6, 1965 — The Voting Rights Act. My mother and father registered.",
    buttons=[dict(text="Continue", target="l26")])

# ---------------------------------------------------------------- 1966
add(id="l26", type="decision", year="KINGSTON SPRINGS, TENNESSEE · MAY 13–14, 1966", title="THE REVOTE", photo="lewis_humphrey_1966.jpg", tick="1966-black-power",
    lines=["SNCC's staff meets at a camp outside Nashville to elect officers. Many on the staff think I am too close to Dr. King and to the White House, and that it is time for an all-Black organization with a harder line. Stokely Carmichael is running against me.",
           "<q>I was reelected by a wide margin.</q> Then a former staff member challenges the vote on the constitution. <q>Went through this long drawn-out debate for many many hours -- from about 7:30 P.M. to about 4:00 A.M.</q>",
           "<q>And the election was reheld and Stokely got the majority of the votes. At that time a great many of the people had left the meeting.</q>",
           "It is five in the morning. The reporters who covered SNCC will be awake in three hours."],
    terms=[("BLACK POWER", "the 1966 call for Black political and economic power on Black terms, which split SNCC from its integrationist founders")],
    buttons=[dict(text="Accept the result. Finish the work on my desk, stay on staff through July, and leave without a public word.", target="l27", good=True,
                  log="May 1966 — I lost the chair in the revote. I accepted it and left quietly in July."),
             dict(text="Contest the revote in the press. The first vote was legal, the second was not, and SNCC's own rules say so.", target="lg11"),
             dict(text="Stay in SNCC and back the new program. The chair matters less than keeping the organization whole.", target="lg12")])

add(id="lg11", type="gameover", cut="paper", back="l26",
    lines=["I call the reporters. The story runs for a week: SNCC splits, Lewis versus Carmichael, lawyers.",
           "Three weeks later the Meredith March starts in Mississippi and the newspapers already have their headline written."],
    fact="What really happened: Lewis accepted the revote. <q>I stayed on until July.</q> He never attacked SNCC in public, took a foundation job, and spent the next decade registering voters in the South.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="lg12", type="gameover", cut="blank", back="l26",
    lines=["I stay and sign on to the program. Within a year SNCC votes to expel its white staff and I am voting with the majority.",
           "Everything I taught at the counter in 1960 I now have to explain away."],
    fact="What really happened: Lewis did not stay. He said in 1973 that the Black Power slogan <q>was rhetoric and there was no program</q>, and that its one lasting good was <q>the sense of pride.</q> He left in July 1966 and kept to nonviolence for the rest of his life.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="l27", type="story", year="JUNE – JULY 1966", title="LEAVING QUIETLY", photo="lewis_humphrey_1966.jpg",
    lines=["June 1966. James Meredith is shot on his walk across Mississippi; the movement finishes it for him. In Greenwood, Stokely climbs onto a flatbed truck and leads the crowd in a new chant: Black Power.",
           "I stay on SNCC's staff and finish what is on my desk. <q>I stayed on until July.</q> Then I go.",
           "I take a job with the Field Foundation in New York. In 1970 I will come home to Atlanta to run the Voter Education Project and register the people the Act freed to vote.",
           "I am twenty-six. I have been arrested more than forty times. I have never hit anyone back."],
    log="July 1966 — Left SNCC without a public word. The voter work went on.",
    buttons=[dict(text="Continue", target="l28")])

add(id="l28", type="review", title="MY CHRONICLE", photo="lewis_march_leaders_marching_1963.jpg",
    buttons=[dict(text="What really happened →", target="l29")])

add(id="l29", type="end", title="WHAT REALLY HAPPENED", photo="lewis_medal_of_freedom_2011.jpg",
    lines=["Your route ends here: 1966.",
           "John Lewis ran the Voter Education Project through the 1970s, served on the Atlanta City Council, and in 1986 won the congressional seat he held from January 3, 1987, until his death. President Obama gave him the Presidential Medal of Freedom on February 15, 2011, and his graphic memoir <em>March</em> won the National Book Award in 2016.",
           "He died of pancreatic cancer in Atlanta on July 17, 2020, at eighty. His casket was carried across the Edmund Pettus Bridge and lay in state in the Capitol Rotunda. In the essay he left to be printed the morning of his funeral, he asked readers to get in <em>good trouble, necessary trouble</em>, and wrote: <em>The vote is the most powerful nonviolent change agent you have in a democratic society.</em>"],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
