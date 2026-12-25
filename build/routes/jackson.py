# -*- coding: utf-8 -*-
# Route — Wilbur Jackson, Ozark, Alabama (first Black scholarship football player at the University of Alabama, signed Dec 13, 1969)
# Sources (all via research/jackson.md): Chuck Chandler, Alabama NewsCenter Oct 18, 2019 (read via the Birmingham Times reprint,
# Oct 24, 2019); Kirk McNair, 247Sports, "Where Are They Now: Wilbur Jackson" (c. 2020) and "Wilbur Jackson Tells About Almost
# Quitting"; Mason Woods, Tide 100.9 / 105.1 The Block, Apr 16, 2022; Christopher Walsh, SI/BamaCentral, Apr 16, 2022; AP (John
# Zenor), Apr 16, 2022; Zachary Al-Khateeb, The Crimson White, Feb 27, 2011; Tom Shanahan (Substack, Feb 28, 2025, on Bo Matthews);
# Andscape (David Steele, Sep 24, 2019, on John Mitchell); Encyclopedia of Alabama; Wikipedia season pages 1970–1973; the Alabama
# Historical Commission marker for D. A. Smith High School. Every <q>…</q> below is a sentence Jackson said on the record (memo
# section 2, items read at the source). Bryant's, McLendon's and Strickland's words appear only as Jackson recalled them.
# Mike's framing (brief, 12/24): the class watches the integration-of-football documentary, so Sept 12, 1970 is ONE slide from the
# stands with no play-by-play; the Claiborne "60 minutes" line and the disputed locker-room story stay out of the story slides.
# The memo says he had ONE offer (Alabama), so there is no "nearly went elsewhere" fork. Game-overs come only from his own strategy
# mistakes; slurs are referenced, never printed. Jackson is a living person: no invented inner monologue about race or the 1970 game.
#
# DECISIONS (7): j7 fall 1969: take Dye's visit or decline | j9 Dec 13, 1969: sign the letter | j12 fall 1970: ask about defensive
# back / stay at receiver | j14 the bus station: walk back or borrow the dollar | j15 spring 1971: carry it himself / go to Bryant |
# j17 summer 1971: move to halfback for the wishbone | j20 fall 1971: the man in the stands.
# BOTH-GOOD forks: j12 (he asked for a look at defensive back AND stayed at receiver; both happened) and j15 (he carried it himself;
# going to Bryant was exactly what Bryant told him to do — both defensible, one documented). Wrong buttons go to jg1–jg10.
#
# <!-- VERIFY --> list (slides hedge these; see research/jackson.md section 7):
#  - father's name, mother's name and work, number of sisters: not in any loaded source (slides say "my father works for the
#    railroad" and "my sisters", nothing more)
#  - "committed late November 1969" (al.com snippet only) — slides say "by December"
#  - varsity debut Sept 18, 1971 vs. Southern Miss (Andscape "the week after" + an al.com snippet) — j18 says "the record puts my
#    first varsity snap the next week"
#  - Chandler's "one of two Black players in 1971" conflicts with Mitchell's presence; j19 counts "John Mitchell and I" only
#  - 1973 All-American selector not named anywhere read — j25 says "All-SEC" and "the record lists me as an All-American"
#  - whether Jackson appears in "Against the Tide" — not stated anywhere in the route
#  - what is shouted at road games is documented by John Mitchell, not by Jackson — j20 says so on the slide
#  - Bryant's "come and see me" is Jackson's recollection (Woods 2022); the snippet placing it in recruiting is WORDING UNVERIFIED and
#    is not used; j15 gives it as a standing instruction
#  - Alabama Sports Hall of Fame enshrinement 2007 (search index only) — end slide says "2007"
# WORDING UNVERIFIED quotes NOT used: "I was recruited by Pat Dye…", "if I ever have a problem, come and see him", "I told him that it
# had been tough on me…", "It never even crossed my mind for it to be any other way", "never even gave a thought at having a chance",
# Dye's "first ones" line and "That's your choice". Strickland's "we all thought about quitting" and McLendon's "I just thought it
# would be better for you" are given only as Jackson recalled them (McNair; Chandler).
# PHOTOS: no free image of Jackson exists (memo section 3). Every slide uses public-domain or CC context the memo lists: Foster
# Auditorium 1963 (LoC USN&WR), Bryant 1963/1977 (PD-no-notice), Bryant at JFK's 1961 dinner (White House), Bryant-Denny and its
# statues (Highsmith / Commons), Legion Field (USGS; Lund CC BY-SA), the Los Angeles Coliseum (NARA), Ozark (1942 postcard CC BY;
# NARA census map), a 1943 OWI bus terminal and a 1943 OWI railroad photo, the Civil Rights Act / Voting Rights Act signings (LBJ
# Library), Dr. King (NYWT&S, LoC). The card is Vivian Malone entering Foster Auditorium, June 11, 1963 — a documented scene,
# the one Jackson said was "all I could think about". Captions in images/CREDITS_jackson.md say which photos are modern.

ROUTE = dict(
    id="jackson", name="Wilbur Jackson", short="JACKSON", color="#E07A5F", music="price.mp3",
    role="Ozark, Alabama · the first scholarship, then the locker room", years="1969–1973",
    portrait="card_jackson.jpg",
)

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- Ozark, 1963–1969
add(id="j0", type="intro", year="OZARK, ALABAMA · JUNE 1963", title="WILBUR JACKSON", photo="jackson_ozark_postcard_1942.jpg",
    lines=["I am Wilbur Jackson. I am 11 years old. I was born November 19, 1951, in Ozark, the county seat of Dale County, in the southeast corner of Alabama.",
           "My father works for the railroad. He has for as long as I can remember. My mother, my sisters and I keep the house. <q>We never were rich, but we had everything we needed growing up.</q>",
           "I go to D. A. Smith, the school for Black children in Ozark. The white children go to Carroll High across town. That is the law in Alabama, nine years after the Supreme Court said it could not be.",
           "Carroll High has a football team I cannot try out for. About 200 miles north is a university that has never let a Black student finish a semester."],
    terms=[("SEGREGATION", "the legal separation of Black and white people in schools, buses, stadiums and jobs")],
    buttons=[dict(text="Begin", target="j1")])

add(id="j1", type="story", year="TUSCALOOSA · JUNE 11, 1963", title="THE SCHOOLHOUSE DOOR", photo="jackson_wallace_foster_1963.jpg", sfx="camera",
    lines=["June 11, 1963. Governor George Wallace stands in the doorway of Foster Auditorium at the University of Alabama to block two Black students, Vivian Malone and James Hood, from registering.",
           "A federal official, Nicholas Katzenbach, tells him to step aside. He will not. President Kennedy federalizes the Alabama National Guard. By afternoon Wallace has stepped aside and Malone and Hood are registered.",
           "I watch it on the news in Ozark. I am 11. Six years from now, when that university calls my house, this doorway is the picture in my head. <q>All I could think about was Foster Auditorium.</q>"],
    terms=[("FOSTER AUDITORIUM", "the University of Alabama building where Wallace made his 'stand in the schoolhouse door'")],
    log="June 11, 1963 — Wallace in the door at Foster Auditorium. I am 11 and I remember it.",
    buttons=[dict(text="Continue", target="j2")])

add(id="j2", type="story", year="WASHINGTON · JULY 2, 1964", title="THE CIVIL RIGHTS ACT", photo="jackson_cra_1964.jpg", sfx="pen", tick="1964-cra",
    lines=["July 2, 1964. President Johnson signs the Civil Rights Act. It bans segregation in public places and discrimination in hiring. Dr. King stands behind him.",
           "In Ozark I am 12. The law is signed. The schools are still two schools. The stadium in Tuscaloosa still has no Black player on the field.",
           "A law on paper and a law on the ground are two different things. I am going to learn how far apart they are."],
    terms=[("CIVIL RIGHTS ACT OF 1964", "banned segregation in public places and discrimination in jobs")],
    log="July 2, 1964 — The Civil Rights Act. Ozark still has two high schools.",
    buttons=[dict(text="Continue", target="j3")])

add(id="j3", type="story", year="WASHINGTON · AUGUST 6, 1965", title="THE VOTING RIGHTS ACT", photo="jackson_vra_1965.jpg", sfx="pen", tick="1965-vra",
    lines=["March 7, 1965. Marchers are beaten on the Edmund Pettus Bridge in Selma, 90 miles from my house. August 6, 1965: President Johnson signs the Voting Rights Act. Federal examiners can now register voters where the states would not.",
           "The law covers Dale County. I am 13 and cannot vote for eight more years.",
           "The football team at the University of Alabama wins the national championship this season. Every player on it is white."],
    terms=[("VOTING RIGHTS ACT OF 1965", "put federal examiners in charge of voter registration where states had blocked Black voters")],
    log="Aug 6, 1965 — The Voting Rights Act. Alabama wins a national title with an all-white team.",
    buttons=[dict(text="Continue", target="j4")])

add(id="j4", type="story", year="D. A. SMITH HIGH SCHOOL · 1967–1968", title="RUN LONG", photo="jackson_ozark_census_map_1950.jpg",
    lines=["I have played basketball at D. A. Smith since eighth grade. I played baseball two years and quit after I broke my leg. Football I do not try until my junior year.",
           "I play running back, mostly. Our quarterback, George Williams, tells the coach to try me at the other end of a pass. <q>Coach said just run long and, George, you throw it to him.</q>",
           "It works. I am a receiver now. <q>Ever since then, George says 'I made you,' every time I see him.</q>",
           "This is a small Black high school in the Wiregrass. The University of Alabama has never signed a player from a school like this one. It has never signed a Black player at all."],
    terms=[("THE WIREGRASS", "the farm country of southeast Alabama around Ozark, Dothan and Enterprise")],
    log="1967–68 — Junior year at D. A. Smith. George Williams throws it long and I am a receiver.",
    buttons=[dict(text="Continue", target="j5")])

add(id="j5", type="story", year="APRIL 4, 1968", title="MEMPHIS", photo="jackson_mlk_1964.jpg", tick="1968-mlk",
    lines=["April 4, 1968. Dr. Martin Luther King Jr. is shot and killed on a motel balcony in Memphis. He was 39. He was there for a strike by Black sanitation workers.",
           "Cities burn that week: Washington, Chicago, Baltimore. In Ozark the schools stay open. I am 16, a junior, and the spring semester goes on.",
           "A year from now the last senior class in D. A. Smith's history will graduate. The school boards of Alabama are finally being made to merge the two systems, fourteen years after Brown."],
    log="Apr 4, 1968 — Dr. King killed in Memphis. I am 16.",
    buttons=[dict(text="Continue", target="j6")])

add(id="j6", type="story", year="OZARK · SUMMER 1969", title="CARROLL HIGH", photo="jackson_railroad_1943.jpg",
    lines=["Spring 1969: D. A. Smith graduates its last senior class. In the fall I am a senior at Carroll High School, the white school, which is integrated this year. The head coach is Tom McLendon, an Auburn man. He becomes the coach I trust.",
           "In July a group of Black students at the University of Alabama sues Coach Paul Bryant and the university to make the football program recruit Black players. The program has never signed one. The basketball team signed its first, Wendell Hudson, this spring.",
           "My father has worked the railroad my whole life. <q>My parents were hard working, but financially we weren't that well off.</q> College means a scholarship or it means nothing.",
           "I have played exactly 14 high-school football games."],
    terms=[("INTEGRATION", "ending segregation by bringing Black and white students into the same schools and teams")],
    log="1969 — Senior year at Carroll High, integrated this fall. Coach McLendon. A lawsuit against Bryant in July.",
    buttons=[dict(text="Continue", target="j7")])

# ---------------------------------------------------------------- recruiting, fall 1969
add(id="j7", type="decision", year="OZARK · SEPTEMBER 1969", title="THE PHONE CALLS", photo="jackson_malone_foster_1963.jpg",
    lines=["Coach McLendon has sent film of our preseason jamboree to Pat Dye, the Alabama assistant who recruits the Wiregrass. Dye has already signed two Carroll players, Ellis Beck and Dexter Wood. After our opener against Lee High of Montgomery, Dye starts calling the house. He keeps calling.",
           "Alabama has never signed a Black football player. Six years ago its governor stood in its door. <q>All I could think about was Foster Auditorium.</q>",
           "Nobody else is calling. <q>My choices were really limited.</q> Dye wants me to come to Tuscaloosa for a game."],
    buttons=[dict(text="Take the visit. Go to Tuscaloosa and see the place for myself.", target="j8", good=True,
                  log="Sept 1969 — I took Pat Dye's calls and went to Tuscaloosa for a game."),
             dict(text="Thank Coach Dye and say no. The governor stood in that school's door.", target="jg1")])

add(id="jg1", type="gameover", cut="blank", back="j7", photo="jackson_malone_foster_1963.jpg",
    lines=["I tell Coach McLendon to tell Dye I am not interested. The phone stops ringing.",
           "No other phone rings in its place. In the fall of 1970 I am in Ozark, and the only scholarship I was ever offered is on somebody else's desk."],
    fact="What really happened: he took the visit, twice. <q>I had one scholarship offer and that was to the [University of Alabama].</q> He never claimed another school wanted him.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="j8", type="story", year="TUSCALOOSA · SEPTEMBER 27, 1969", title="COACH BRYANT", photo="jackson_bryant_1963.jpg",
    lines=["September 27, 1969. Alabama beats Southern Mississippi 63-14. After the game I meet Paul Bryant for the first time. He has coached here since 1958 and has won three national championships.",
           "I visit twice. When I ask Coach McLendon why he is pushing Alabama, an Auburn man sending me to the other side. He tells me: <q>I just thought it would be better for you.</q>",
           "<q>I never really thought about breaking barriers at that particular time.</q> <q>When you're 18 years old, you don't look that far into the future.</q>",
           "By December Coach Dye has a letter for me to sign."],
    log="Sept 27, 1969 — Met Coach Bryant after the Southern Miss game. McLendon: it would be better for me.",
    buttons=[dict(text="Continue", target="j9")])

add(id="j9", type="decision", year="DECEMBER 13, 1969", title="THE LETTER OF INTENT", photo="jackson_bryant_jfk_1961.jpg", sfx="pen", tick="1969-jackson-signs",
    lines=["December 13, 1969. The Southeastern Conference letter of intent is on the table. Up in Huntsville a player named Bo Matthews is signing the same letter today. The two of us would be the first.",
           "<q>By me having an opportunity to go to school, for free, to play football, it was just a godsend for me and my parents.</q>",
           "The rule is that freshmen cannot play varsity football. If I sign, I sit a year, whatever happens. Nobody can promise me anything else."],
    buttons=[dict(text="Sign it. School for free, and football, for my parents' sake.", target="j10", good=True,
                  log="Dec 13, 1969 — I signed with Alabama. Bo Matthews signed the same day."),
             dict(text="Hold out for a written promise that I will play as a freshman, then sign.", target="jg2")])

add(id="jg2", type="gameover", cut="paper", back="j9", photo="jackson_bryant_jfk_1961.jpg",
    lines=["I ask for a promise no coach in the conference can make. The NCAA rule is the NCAA rule.",
           "The letter goes back in Dye's folder unsigned. The Tuscaloosa paper's December 14 list of signees has one name fewer."],
    fact="What really happened: he signed on December 13, 1969. Freshmen were ineligible for varsity play until 1972, and he spent 1970 on the freshman team. The Tuscaloosa News noted that he and Matthews were the first Black signees in its 12th paragraph.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- freshman year, 1970
add(id="j10", type="story", year="TUSCALOOSA · AUGUST 1970", title="BRYANT HALL, NUMBER 80", photo="jackson_bryant_denny_2010.jpg", sfx="whistle",
    lines=["August 1970. I move into Bryant Hall, the athletic dormitory. My roommate is Joe Dowdy. I am a wide receiver and my jersey is number 80.",
           "Bo Matthews does not come. In August an assistant tells him Coach Bryant wants him to go to junior college first. His offer is gone. He goes to Colorado instead. Of the two who signed in December, I am the one on this campus.",
           "<q>It was a shock because I had never worked that hard. And everybody was good.</q>",
           "The varsity opens September 12 in Birmingham against Southern California. Freshmen do not dress."],
    terms=[("FRESHMAN INELIGIBILITY", "until 1972 first-year players could not play varsity football; they played a freshman schedule")],
    log="Aug 1970 — Bryant Hall. Number 80. Bo Matthews's offer withdrawn; I am the only one who came.",
    buttons=[dict(text="Continue", target="j11")])

add(id="j11", type="story", year="LEGION FIELD, BIRMINGHAM · SEPTEMBER 12, 1970", title="FROM THE STANDS", photo="jackson_legion_field_aerial_2004.jpg", tick="1970-usc",
    lines=["September 12, 1970. I sit in the stands at Legion Field with the other freshmen. 72,175 people. Southern California, an integrated team, beats Alabama 42-21. Their fullback Sam Cunningham runs for 135 yards on 12 carries.",
           "Nothing I say about this night is ever written down. People will tell this game for fifty years and put words in a lot of mouths. None of them are mine.",
           "Monday I am back at freshman practice. I signed nine months before this game was played."],
    log="Sept 12, 1970 — USC 42, Alabama 21. I watched from the stands with the freshmen.",
    buttons=[dict(text="Continue", target="j12")])

add(id="j12", type="decision", year="FRESHMAN PRACTICE · FALL 1970", title="RECEIVER OR DEFENSIVE BACK", photo="jackson_walk_of_champions.jpg",
    lines=["The freshman team under Coach Clem Gryska will go 5-0. I hurt an ankle before the opener against Mississippi State and play only special teams.",
           "Coach Bryant signed me as a receiver. In high school I also played some defensive back, and defensive back is where I feel surest. Coach Dye is the assistant I know best.",
           "I can ask, or I can keep working where they put me."],
    buttons=[dict(text="Ask Coach Dye to pass it up: give me a look at defensive back.", target="j13", good=True,
                  log="Fall 1970 — I asked Dye about defensive back. Bryant gave me one practice there, then back to receiver."),
             dict(text="Say nothing. Work at receiver, where Coach Bryant put me.", target="j13", good=True,
                  log="Fall 1970 — I kept my head down and worked at receiver."),
             dict(text="Tell Coach Gryska I will not practice at receiver until they try me on defense.", target="jg3")])

add(id="jg3", type="gameover", cut="brass", back="j12", photo="jackson_walk_of_champions.jpg",
    lines=["I hold out of a freshman practice. On this staff a player who refuses a position is not a player with a position.",
           "The first Black scholarship player in the program's history lasts one semester. The story everyone tells afterward is not about football."],
    fact="What really happened: he asked Pat Dye, who relayed it; Bryant gave him one practice at defensive back and put him back at receiver. He stayed, played receiver for the 5-0 freshman team, and said later: <q>I felt as though I was treated just like everyone else, and I also felt that is how it should have been.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="j13", type="story", year="TUSCALOOSA · ONE EVENING, 1970", title="THE SUITCASE", photo="jackson_bus_terminal_1943.jpg",
    lines=["One evening after a hard day I go up to my room in Bryant Hall and pack my suitcase. I do not tell Joe. I do not tell anybody.",
           "I carry it downtown to the bus station and ask the man at the window what a ticket to Ozark costs.",
           "<q>It was seven dollars and I only had six dollars.</q>",
           "Ellis Beck and Dexter Wood are from Ozark. They are in Bryant Hall right now. Either one would hand me a dollar."],
    log="1970 — I packed my suitcase and walked to the bus station. The fare was seven dollars. I had six.",
    buttons=[dict(text="Continue", target="j14")])

add(id="j14", type="decision", year="THE BUS STATION · 1970", title="ONE DOLLAR SHORT", photo="jackson_bus_terminal_1943.jpg",
    lines=["Seven dollars to Ozark. Six in my pocket. A suitcase at my feet.",
           "A dollar is nothing. Dexter or Ellis would give it to me without asking. The next bus south leaves tonight.",
           "Or I pick up the suitcase and walk back up the hill."],
    buttons=[dict(text="Pick up the suitcase, walk back to Bryant Hall, unpack. Tell no one.", target="j15", good=True,
                  log="1970 — I walked back to Bryant Hall and unpacked. I told no one for decades."),
             dict(text="Walk back and borrow one dollar from Dexter or Ellis, then catch the late bus.", target="jg4"),
             dict(text="Wait at the station and ask the driver to let me ride a dollar short.", target="jg5")])

add(id="jg4", type="gameover", cut="broke", back="j14", photo="jackson_bus_terminal_1943.jpg",
    lines=["I knock on Dexter's door and ask for a dollar. He asks what for. I tell him.",
           "By midnight I am on a bus to Ozark with a scholarship behind me and seven dollars spent. The first Black scholarship football player at Alabama never plays a down."],
    fact="What really happened: he walked back. Asked years later why he did not borrow the dollar: <q>Yeah, but then I would have had to have told them what I needed it for.</q> And: <q>If I had one more dollar, I might have left.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="jg5", type="gameover", cut="clock", back="j14", photo="jackson_bus_terminal_1943.jpg",
    lines=["I wait for the late bus and ask the driver to let me ride short. He points at the fare box.",
           "I sit in the station until it closes. I miss curfew at Bryant Hall, and on this staff a missed curfew is a conversation I do not want to have with a packed suitcase in my hand."],
    fact="What really happened: he did not wait. He carried the suitcase back to Bryant Hall and unpacked. He told the story at a reunion of the 1970 freshmen decades later; he says he <q>almost quit a lot of times</q>.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- 1971
add(id="j15", type="decision", year="TUSCALOOSA · SPRING 1971", title="COACH BRYANT'S DOOR", photo="jackson_bryant_1977.jpg",
    lines=["Coach Bryant gave me one standing instruction when I came: <q>Don't go see anyone else, just come and see me and we'll work it out.</q> His office is at the end of a hall I walk every day.",
           "The year has been hard. <q>It was a tough experience on the field, but it was tough on everyone.</q>",
           "<q>That was hard enough to go to practice every day.</q> What I do with the rest of it is up to me."],
    buttons=[dict(text="Carry it myself. Go to practice. Say nothing to anyone.", target="j16", good=True,
                  log="1971 — I never went to Coach Bryant's door. I carried it myself."),
             dict(text="Go see Coach Bryant, the way he told me to.", target="j16", good=True,
                  log="1971 — Coach Bryant said come and see me. I went."),
             dict(text="Tell a sportswriter from the Tuscaloosa News what the year has been like.", target="jg6")])

add(id="jg6", type="gameover", cut="paper", back="j15", photo="jackson_bryant_1977.jpg",
    lines=["The story runs Sunday. Monday I am in Coach Bryant's office, and I am not the one who asked for the meeting.",
           "His one rule was that I come to him first. I went to a newspaper instead."],
    fact="What really happened: he never went to Bryant's office, and neither did John Mitchell; both said they never had to. <q>I was treated no differently than any other player.</q> Going to Bryant would have been exactly what Bryant asked; going around him was the one thing Bryant ruled out.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="j16", type="story", year="TUSCALOOSA · SUMMER 1971", title="THE SECRET WISHBONE", photo="jackson_bryant_1977.jpg",
    lines=["Alabama went 6-5-1 last year. Coach Bryant goes to Texas to see Darrell Royal, whose Texas teams run the wishbone: a quarterback, a fullback and two halfbacks lined up behind him, and almost no passing. In August Royal and his coach Emory Bellard run a clinic in Tuscaloosa.",
           "Practice is closed. Canvas goes up on the fences. Security guards walk the field. Reporters are told not to ask.",
           "John Mitchell arrives from Eastern Arizona Junior College. He is from Mobile, a defensive end, and he had committed to Southern Cal until Coach Bryant heard about him on a golf course. He rooms with Bobby Stanford, who is white, the first such pair in the program.",
           "<q>He was the one that pulled the trigger in making the decision to recruit [John Mitchell] and myself.</q>"],
    terms=[("WISHBONE", "an offense with three running backs behind the quarterback; Alabama ran it from 1971 and rarely threw")],
    log="Summer 1971 — The secret wishbone. John Mitchell arrives from Mobile by way of Arizona.",
    buttons=[dict(text="Continue", target="j17")])

add(id="j17", type="decision", year="PRESEASON · AUGUST 1971", title="EVER PLAYED RUNNING BACK?", photo="jackson_bryant_denny_2010.jpg",
    lines=["Coach John David Crow, the running backs coach, stops me. Have I ever played running back? I did, as a high-school freshman. I am a receiver with a receiver's number on my back, and I have spent a year learning the position.",
           "In the wishbone a receiver blocks on the corner all afternoon and sees the ball a few times a game. A halfback gets the pitch.",
           "The hard part, I tell him, would be blocking on the corners."],
    buttons=[dict(text="Move to halfback for the wishbone. Keep number 80 on my back.", target="j18", good=True,
                  log="Aug 1971 — I moved from receiver to halfback for the wishbone and kept number 80."),
             dict(text="Stay at receiver. I have put a year into it and the number says receiver.", target="jg7"),
             dict(text="Ask Coach Crow for defensive back instead. The wishbone needs defenders more than receivers.", target="jg8")])

add(id="jg7", type="gameover", cut="blank", back="j17", photo="jackson_bryant_denny_2010.jpg",
    lines=["I stay at receiver. Alabama runs the wishbone for the next three years and throws about as often as it rains in August.",
           "I block cornerbacks. I am very good at it. Nobody remembers a blocking receiver."],
    fact="What really happened: he moved. <q>But the move to the wishbone changed everything.</q> As a halfback and then fullback he averaged 7.2 yards a carry over his career, still the Alabama record.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="jg8", type="gameover", cut="brass", back="j17", photo="jackson_bryant_denny_2010.jpg",
    lines=["I ask for defense a second time. Coach Bryant already gave me one practice there and sent me back. He does not run the same experiment twice.",
           "The halfback spot in the new offense goes to somebody who said yes."],
    fact="What really happened: Crow asked, Jackson said the hard part would be blocking on the corners, and he moved to halfback. He said of the switch: <q>But the move to the wishbone changed everything.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="j18", type="story", year="LOS ANGELES MEMORIAL COLISEUM · SEPTEMBER 10, 1971", title="FRIDAY NIGHT IN LOS ANGELES", photo="jackson_la_coliseum_aerial.jpg",
    lines=["September 10, 1971, a Friday night. 67,781 people in the Los Angeles Coliseum. Nobody outside our fence has seen the wishbone.",
           "On the opening kickoff John Mitchell runs down the field and makes the tackle. He is the first Black player ever to play in a game for the University of Alabama. He will say of that tackle, <q>I won't ever forget that.</q> That is his sentence, not mine.",
           "Alabama 17, Southern California 10. Johnny Musso scores twice. It is Coach Bryant's 200th win.",
           "I do not get into the game. The record puts my first varsity snap the next week, against Southern Miss."],
    log="Sept 10, 1971 — Alabama 17, USC 10, in Los Angeles. Mitchell plays first. My turn comes the next week.",
    buttons=[dict(text="Continue", target="j19")])

add(id="j19", type="story", year="FALL 1971", title="HALFBACK, NUMBER 80", photo="jackson_bryant_denny_2010.jpg", tick="1971-jackson-starts",
    lines=["September 18, 1971. Southern Miss. My first varsity game, a year after I sat in the stands at Legion Field as a freshman.",
           "The wishbone works. We go 11-1 and win the Southeastern Conference. November 13 against Miami I take a pitch 67 yards for a touchdown.",
           "John Mitchell and I are the Black players on this roster. <q>For the most part, my teammates were great.</q>",
           "The Orange Bowl is Nebraska, the other unbeaten team. They beat us 38-6. We go home and start again."],
    log="Fall 1971 — Halfback. 11-1, SEC champions. 67 yards against Miami. Nebraska in the Orange Bowl.",
    buttons=[dict(text="Continue", target="j20")])

add(id="j20", type="decision", year="A ROAD STADIUM · FALL 1971", title="THE MAN IN THE STANDS", photo="jackson_legion_field_2011.jpg",
    lines=["We play road games across the Southeastern Conference, the last conference in the country to put Black players on the field. John Mitchell has said on the record what gets shouted at us from the stands in some of these stadiums. I never say. The word is not printed here.",
           "A man near the tunnel is loud and he is close. The team is going out. <q>Bryant always talked about class.</q>",
           "<q>It wasn't about having a burden to carry across those who came behind us</q>; it was <q>to be the best that I could be every day.</q>"],
    buttons=[dict(text="Keep walking with the team. Play the game.", target="j21", good=True,
                  log="Fall 1971 — The man in the stands shouted. I kept walking and played."),
             dict(text="Stop and answer him. Once. So he knows I heard.", target="jg9"),
             dict(text="Tell the officials I will not take the field until he is removed.", target="jg10")])

add(id="jg9", type="gameover", cut="gavel", back="j20", photo="jackson_legion_field_2011.jpg",
    lines=["I stop and say my piece. Twenty thousand people hear one sentence of it. A photographer gets the rest.",
           "The story in Monday's papers is not about the game, and the next Black player Alabama recruits reads it at his kitchen table."],
    fact="What really happened: he never answered back. <q>Carry yourself in a certain way with class and dignity</q> is what he tells students now; <q>eventually, hearts were changed.</q> What was shouted is on the record from John Mitchell, not from Jackson.",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

add(id="jg10", type="gameover", cut="clock", back="j20", photo="jackson_legion_field_2011.jpg",
    lines=["I tell the officials I will not take the field until the man is gone. The officials do not run the stands, and the kickoff is in four minutes.",
           "Alabama lines up with ten starters who were on the bus and one who is still in the tunnel."],
    fact="What really happened: there was no refusal and no delay. He played every game he was healthy for in 1971, 1972 and 1973, and the team went 32-4 in those three seasons. <q>It was a tough experience on the field, but it was tough on everyone.</q>",
    buttons=[dict(text="Try Again (Back to Start)", target="BACK")])

# ---------------------------------------------------------------- 1972–1973
add(id="j21", type="story", year="1972", title="PUNT BAMA PUNT", photo="jackson_legion_field_aerial_2004.jpg", tick="1972-titleix",
    lines=["June 23, 1972. In Washington, President Nixon signs Title IX. It bans sex discrimination in any school that takes federal money. In Tuscaloosa it is the summer before my junior year.",
           "I score at Duke, at Vanderbilt, against Georgia, against Tennessee, against Southern Miss, twice against Virginia Tech. We are 10-0 when Auburn comes to Legion Field on December 2.",
           "We lead 16-3 late in the fourth quarter. Auburn blocks two punts and returns both for touchdowns. Auburn 17, Alabama 16. <q>That one hurt.</q>",
           "I score against Auburn too, from six yards. Eight of us on this roster are Black now. In the Cotton Bowl I score from 31 yards out; Texas wins 17-13."],
    terms=[("TITLE IX", "the 1972 law banning sex discrimination in federally funded education, including sports")],
    log="1972 — 10-2. Auburn blocked two punts. The Cotton Bowl to Texas. Eight Black players on the roster.",
    buttons=[dict(text="Continue", target="j22")])

add(id="j22", type="story", year="TUSCALOOSA · 1973", title="CAPTAIN", photo="jackson_walk_of_champions.jpg",
    lines=["Senior year. My teammates elect two permanent captains: Chuck Strickland and me. Fourteen of us on this roster are Black. About a third of the starters.",
           "The record moves me from halfback to fullback in the wishbone this year; one account still calls me a halfback. Number 80 stays.",
           "Years from now, at a reunion of the 1970 freshmen, I tell Chuck about the bus station. He tells me: <q>Wilbur, we all thought about quitting.</q>",
           "<q>Some of those guys that we came in together as freshmen, I still consider those guys friends.</q>"],
    log="1973 — Elected permanent captain with Chuck Strickland. Fourteen Black players on the roster.",
    buttons=[dict(text="Continue", target="j23")])

add(id="j23", type="story", year="LEGION FIELD · OCTOBER 20, 1973", title="THE POWER SWEEP", photo="jackson_legion_field_2011.jpg", sfx="whistle",
    lines=["October 20, 1973. Tennessee, at Legion Field. Fourth quarter, 21-21.",
           "The call is a power sweep. I take the pitch and go 80 yards. <q>It was just a power sweep and everything came together.</q>",
           "<q>I would say that one play is what made me.</q>",
           "A week later against Virginia Tech I carry five times for 138 yards. Four of us run for 100 yards in the same game, and the NCAA record book writes it down."],
    log="Oct 20, 1973 — 80 yards on a power sweep against Tennessee, tied 21-21. The play that made me.",
    buttons=[dict(text="Continue", target="j24")])

add(id="j24", type="story", year="DECEMBER 1973", title="NATIONAL CHAMPIONS", photo="jackson_bryant_1977.jpg", tick="1973-title",
    lines=["We finish the regular season 11-0, 8-0 in the conference. The coaches' poll, UPI, votes before the bowls. We are the national champions of 1973.",
           "December 31, 1973, the Sugar Bowl, Tulane Stadium, New Orleans: Notre Dame. I score from five yards out. Notre Dame kicks a 19-yard field goal with 4:26 left and wins 24-23. The UPI title stands.",
           "My season: 752 yards on 95 carries, 7.9 a carry. First-team All-Southeastern Conference; the record lists me as an All-American. My career: 1,529 yards on 212 carries, 7.2 a carry, 17 touchdowns.",
           "Three years on the varsity, 32 wins, four losses, three conference titles. Four years ago I had one offer and six dollars."],
    terms=[("UPI POLL", "the coaches' poll; until 1974 it named its national champion before the bowl games")],
    log="Dec 1973 — 11-0, UPI national champions. Sugar Bowl to Notre Dame 24-23. 7.2 yards a carry for my career, the Alabama record.",
    buttons=[dict(text="Continue", target="j25")])

add(id="j25", type="story", year="TUSCALOOSA · 1973", title="WHAT IT WAS", photo="jackson_malone_foster_1963.jpg",
    lines=["Ten years ago I watched the governor of Alabama stand in the door of Foster Auditorium. The law changed in 1964 and 1965. The football team changed on December 13, 1969, when I signed, and on September 10, 1971, when John Mitchell made a tackle.",
           "<q>I never thought about it. It never crosses my mind unless someone asks me.</q>",
           "<q>To carry the burden beyond that would have been unbearable.</q>",
           "<q>The best part about it is the memories. When you look back at it now, you'd do it all over again.</q>"],
    log="1973 — One offer, one signature, one dollar short. I stayed.",
    buttons=[dict(text="Continue", target="j26")])

# ---------------------------------------------------------------- review and end
add(id="j26", type="review", title="MY CHRONICLE", photo="jackson_bryant_denny_2010.jpg",
    buttons=[dict(text="What really happened \u2192", target="j27")])

add(id="j27", type="end", title="WHAT REALLY HAPPENED", photo="jackson_walk_of_champions.jpg",
    lines=["Your route ends here: 1973.",
           "The San Francisco 49ers took Wilbur Jackson in the first round of the 1974 NFL draft, ninth overall. <q>When I signed that contract, it was more money than I'd ever seen.</q> He was the NFC's rookie of the year, lost the 1978 season to a knee injury, and was traded to Washington in 1980. Coach Bryant died on January 26, 1983; four days later Jackson played for Washington in Super Bowl XVII, a 27-17 win over Miami. He retired that July.",
           "He went home to Ozark, married to Martha, with a daughter, Emily, and ran Three Star Cleaning Service, a janitorial business, for about 30 years. He was inducted into the Alabama Sports Hall of Fame in 2007. A mural of him went up in downtown Ozark in 2021.",
           "On April 16, 2022, the University of Alabama unveiled a plaque to Jackson and John Mitchell at the end of the Walk of Champions outside Bryant-Denny Stadium. <q>If somebody had told me when I was 18 or 19 years old, that 50 years later we would be here today being recognized for integration, I would never have believed it.</q> <q>And yet here we are.</q>"],
    buttons=[dict(text="CHOOSE ANOTHER LIFE", target="HOME")])

SLIDES = S
