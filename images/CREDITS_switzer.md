# Photo credits — Route Z, Kathrine Switzer (Time Warp IX)

All files public domain, US-government works, or Creative Commons (attribution kept below). Downloaded 2026-12-24. Wikimedia Commons files
were fetched through the 1280 px thumbnail endpoint (upload.wikimedia.org/.../thumb/...), Library of Congress files from tile.loc.gov. Each
was re-saved with Pillow (max width 1600 px, JPEG q82) and re-opened to verify it is a real JPEG. The Harry Trask 1967 photograph (Semple
grabbing Switzer) is NOT used; it is rights-uncertain (see research/switzer.md section 4, item 1).

Rights codes: **PD-newspaper** = 1957–82 Massachusetts newspaper photo (Daily Item of Lynn / Patriot Ledger) tagged on Commons as published
in the US without copyright notice (an uploader's assertion, not a legal ruling) · **PD-USGov** = US federal work (HABS, USAF, Senate office,
NARA) · **LoC** = Library of Congress, no known restrictions · **CC BY 2.0 CoB** = City of Boston Archives, Mayor Raymond L. Flynn records,
Collection #0246.001, released on Flickr under CC BY 2.0 (the record's own Rights field reads "Copyright City of Boston"; cite as
"City of Boston Archives, CC BY 2.0") · **CC BY 2.0 USMC** = USMC Archives (Quantico) Flickr, CC BY 2.0 · **CC BY 4.0** / **CC BY-SA 3.0** =
credit required (share-alike for BY-SA).

## Substitutions and honest captions

- **No free photograph of Kathrine Switzer from 1966–1984 exists** (Commons, LoC, NARA; see research memo section 4, item 4). Her only free
  image is the 2011 Berlin Expo portrait (z26). `card_switzer.jpg` (700×700, the route-select portrait) is therefore **not her**: it is a
  square crop of the 1984 Boston Marathon pack (`switzer_runner_1984c.jpg`, Critico01, CC BY 4.0), a Boston race scene.
- The route's scene slots are filled with period Boston Marathon / Jock Semple / Title IX / 1984 Los Angeles images, not with pictures of the
  events on the slide: e.g. z3/z9/z10 (1967 race) use 1984 Boston Marathon photos; z5 (1967 entry form) uses 1957 caricatures of Lynn
  runners; z15 (1972 first official women) uses Lorraine Moller, 1984 Boston women's winner; z20–21 (Avon circuit) use Moller, three-time
  Avon International Marathon winner, at Boston 1984; z24 (Aug 5, 1984 Olympic marathon) uses Joan Benoit at Boston 1984 — no free image of
  the Olympic race exists.
- `switzer_boston_1981.jpg` (z6, the Hopkinton start) was **not produced**: the only candidate (DPLA/NARA "Boston Long Distance Marathon
  Runner Gayle Buxton", Carter White House, 1978) turned out to be a labelled contact-sheet strip, unusable on a slide. z6 now uses the
  shared hub file `shared_boston_marathon.jpg` (Johnny Kelley running Boston, 1935; credited in CREDITS_shared.md). This is the one
  `photo=` value changed in build/routes/switzer.py.
- `switzer_central_park.jpg` (z19, 1974 New York City Marathon) is an undated mid-century view of Central Park from Rockefeller Center
  (NIH, public domain); Commons has no free image of the 1970s Central Park marathon.
- `switzer_washington_1968.jpg` (z14, tick 1968-mlk) shows Washington, D.C. on April 8, 1968, not Syracuse; the contact-sheet border was
  cropped off. `switzer_syracuse_campus.jpg` is the HABS survey photo of the Hall of Languages (border trimmed).
- Three Commons fetches returned HTTP 429 once (Salazar/Semple 1982, Central Park, Benoit 1984) and succeeded on the single retry after 30 s.

| file | shows | source / catalog ID | URL | rights / attribution | saved size |
|---|---|---|---|---|---|
| `card_switzer.jpg` | 1984 Boston Marathon: a pack of runners on the course (square crop; stand-in for Switzer, see above) | Commons, "Ruben Guevara Boston Marathon.jpg", photo by Critico01, 1984 | https://commons.wikimedia.org/wiki/File:Ruben_Guevara_Boston_Marathon.jpg | CC BY 4.0 — "Critico01, CC BY 4.0, via Wikimedia Commons" | 700×700 |
| `switzer_syracuse_campus.jpg` | Hall of Languages, Syracuse University, north front (Historic American Buildings Survey) | Library of Congress HABS NY,34-SYRA,25B-1, via Commons | https://www.loc.gov/pictures/item/ny1011.photos.121005p ; https://commons.wikimedia.org/wiki/File:NORTH_FRONT_-_Syracuse_University,_Hall_of_Languages,_Syracuse_University_Campus,_Syracuse,_Onondaga_County,_NY_HABS_NY,34-SYRA,25B-1.tif | PD-USGov (HABS) | 1178×854 |
| `switzer_lynn_roadrace_1976.jpg` | Runners wait at the start of the Lynn (MA) Bicentennial Road Race, June 30, 1976, as Jock Semple stands in front of them | The Daily Item (Lynn), July 1, 1976, p. 17, photo by Hoey; Commons "Runners at Lynn Bicentennial Road Race.jpg" | https://commons.wikimedia.org/wiki/File:Runners_at_Lynn_Bicentennial_Road_Race.jpg | PD-newspaper | 1280×442 |
| `switzer_marines_1978.jpg` | Marines training at Cherry Point, NC, one week before running the April 17, 1978 Boston Marathon (not Boston itself) | USMC Archives, Francis Lee Cooper Collection COLL/4263, Flickr 33283184533 | https://commons.wikimedia.org/wiki/File:Boston_Marathon_Runners,_April_1978_(33283184533).jpg | CC BY 2.0 USMC — "USMC Archives, CC BY 2.0" | 1280×876 |
| `switzer_runner_1984a.jpg` | 1984 Boston Marathon awards: Geoff Smith (men's winner) and Lorraine Moller (women's winner) with medals, c. 1984 | City of Boston Archives, Flynn records, file RF_0616, Flickr 9614721257 | https://commons.wikimedia.org/wiki/File:RF_616_(9614721257).jpg | CC BY 2.0 CoB | 1280×873 |
| `switzer_caricatures_1957.jpg` | Eddie Germano's caricatures of 1957 Boston Marathon runners from Lynn, MA (Johnny Kelley and others) | The Daily Item, April 18, 1957, p. 37 | https://commons.wikimedia.org/wiki/File:1957_Boston_Marathon_runners_caricatures.jpg | PD-newspaper | 1280×1803 |
| `switzer_semple_1968.jpg` | Ambrose (Amby) Burfoot leans on trainer Jock Semple after winning the Boston Marathon, April 19, 1968 | The Patriot Ledger, April 20, 1968, p. 11, photo by Fred Keenan | https://commons.wikimedia.org/wiki/File:Ambrose_Burfoot_with_Jock_Semple_1968.jpg | PD-newspaper | 1280×1397 |
| `switzer_kelley_semple_1969.jpg` | Johnny Kelley, Jock Semple and Don Fay, June 1969 | The Patriot Ledger, June 17, 1969, p. 14, photo by Fred Keenan | https://commons.wikimedia.org/wiki/File:Johnny_Kelley_Jock_Semple_and_Don_Fay_1969.jpg | PD-newspaper | 1280×741 |
| `switzer_runner_geoffsmith_1984.jpg` | Geoff Smith, 1984 Boston Marathon men's winner, c. 1984 | City of Boston Archives, Flynn records, RF_0616 crop, Flickr 9614721257 | https://commons.wikimedia.org/wiki/File:Geoff_Smith_(9614721257).jpg | CC BY 2.0 CoB | 895×1194 |
| `switzer_runner_1984b.jpg` | Lorraine Moller, 1984 Boston women's winner, at the mayor's reception, c. 1984 | City of Boston Archives, Flynn records, Flickr 9519687500 (crop) | https://commons.wikimedia.org/wiki/File:Lorraine_Moller_(9519687500).jpg | CC BY 2.0 CoB | 940×1329 |
| `switzer_runner_1984c.jpg` | 1984 Boston Marathon: Ruben Guevara in a pack of runners on the course | Commons, photo by Critico01, 1984 | https://commons.wikimedia.org/wiki/File:Ruben_Guevara_Boston_Marathon.jpg | CC BY 4.0 — "Critico01, CC BY 4.0, via Wikimedia Commons" | 1266×1688 |
| `switzer_boston_finish_1984.jpg` | Mayor Raymond L. Flynn (bib 1000) with Boston Police Runners Club members at the finish of the 1984 Boston Marathon | City of Boston Archives, Flynn records, Flickr 9516895633 | https://commons.wikimedia.org/wiki/File:Mayor_Raymond_L._Flynn_at_finish_of_Boston_Marathon_(9516895633).jpg | CC BY 2.0 CoB | 1280×1895 |
| `switzer_semple_1974.jpg` | Jock Semple with his trophy display, June 7, 1974 | The Daily Item, June 7, 1974, p. 14, photo by Hoey | https://commons.wikimedia.org/wiki/File:Jock_Semple_with_trophies_1974.jpg | PD-newspaper | 1280×1624 |
| `switzer_semple_coin_1976.jpg` | Jock Semple receives a bicentennial commemorative coin from Lynn mayor Antonio J. Marino, July 1976 | The Daily Item, July 8, 1976, p. 6, photo by Hoey | https://commons.wikimedia.org/wiki/File:Jock_Semple_receives_coin_from_Lynn_mayor_1976.jpg | PD-newspaper | 1280×865 |
| `switzer_washington_1968.jpg` | Washington, D.C., April 8, 1968: a soldier stands guard at 7th & N Street NW beside burned-out buildings after the riots that followed Dr. King's assassination (border cropped) | Library of Congress, U.S. News & World Report collection, photo by Warren K. Leffler, LC-DIG-ppmsca-04301 | https://www.loc.gov/pictures/item/2003688165/ ; https://tile.loc.gov/storage-services/service/pnp/ppmsca/04300/04301v.jpg | LoC, no known restrictions | 845×583 |
| `switzer_moller_1984.jpg` | Lorraine Moller, 1984 Boston Marathon women's winner, with Mayor Flynn (crop) | City of Boston Archives, Flynn records, Flickr 9519687532 | https://commons.wikimedia.org/wiki/File:Lorraine_Moller_(9519687532).jpg | CC BY 2.0 CoB | 1280×1683 |
| `switzer_mink_loc.jpg` | Rep. Patsy T. Mink, portrait, c. 1965–72 (co-author of Title IX) | Library of Congress, Patsy T. Mink Papers / Congressional Portrait File, LC-USZ62-122137 | https://commons.wikimedia.org/wiki/File:Patsy_Mink_1970s.jpg | PD (Commons: US publication without notice; LoC Congressional portrait) | 1280×1783 |
| `switzer_bayh_athletes.jpg` | Senator Birch Bayh running with Title IX athletes at Purdue University, 1970s | Birch Bayh Senate Office; Senatorial Papers of Birch Bayh, Indiana University | https://commons.wikimedia.org/wiki/File:BirchWorkout.jpg | PD-USGov (Senate office photo) | 1280×846 |
| `switzer_salazar_semple_1982.jpg` | Jock Semple with Alberto Salazar after Salazar won the 1982 Boston Marathon (Dick Beardsley inset) | The Daily Item, April 20, 1982, p. 19, photo by Linda Spillane | https://commons.wikimedia.org/wiki/File:Alberto_Salazar_with_Jock_Semple_1982.jpg | PD-newspaper | 1280×3019 |
| `switzer_central_park.jpg` | Central Park, New York, seen from Rockefeller Center (undated mid-century view) | National Institutes of Health, via Commons | https://commons.wikimedia.org/wiki/File:New_York_City_Central_Park_from_Rockefeller_Center_NIH.jpg | PD (US federal / NIH) | 1280×874 |
| `switzer_moller_group_1984.jpg` | Lorraine Moller, Mayor Raymond L. Flynn, wheelchair winner André Viger and others, 1984 Boston Marathon reception | City of Boston Archives, Flynn records, Flickr 9519687500 | https://commons.wikimedia.org/wiki/File:Lorraine_Moller,_unidentified,_Mayor_Raymond_L._Flynn,_Andre_Viger,_unidentified,_unidentified_(9519687500).jpg | CC BY 2.0 CoB | 1280×944 |
| `switzer_moller_1984b.jpg` | Lorraine Moller with her 1984 Boston medal (crop) | City of Boston Archives, Flynn records, RF_0616, Flickr 9614721257 | https://commons.wikimedia.org/wiki/File:Lorraine_Moller_(9614721257).jpg | CC BY 2.0 CoB | 929×1240 |
| `switzer_coliseum_1984.jpg` | Olympic Torch Tower and peristyle of the Los Angeles Memorial Coliseum, opening day, July 28, 1984 | U.S. Air Force, DD-SC-85-08929 | https://commons.wikimedia.org/wiki/File:Olympic_Torch_Tower_of_the_Los_Angeles_Coliseum.jpg | PD-USGov | 1280×874 |
| `switzer_opening_1984.jpg` | Opening ceremony of the 1984 Olympics, LA Coliseum, July 28, 1984 (Revolutionary War color guard) | U.S. Air Force, DD-SC-85-08930 | https://commons.wikimedia.org/wiki/File:Opening_ceremony_of_the_1984_Olympics.jpg | PD-USGov | 1280×852 |
| `switzer_benoit_1984.jpg` | Joan Benoit with Mayor Raymond L. Flynn at the 1984 Boston Marathon (she won the Olympic marathon four months later; no free photo of that race exists) | City of Boston Archives, Flynn records, Flickr 9516901513 | https://commons.wikimedia.org/wiki/File:Joan_Benoit_(9516901513).jpg | CC BY 2.0 CoB | 1280×2064 |
| `switzer_boston_crowd_1984.jpg` | Mayor Flynn and Boston Police Runners Club runners in the crowd at the 1984 Boston Marathon finish | City of Boston Archives, Flynn records, Flickr 9519683696 | https://commons.wikimedia.org/wiki/File:Mayor_Raymond_L._Flynn_at_finish_of_Boston_Marathon_(9519683696).jpg | CC BY 2.0 CoB | 1280×1063 |
| `switzer_2011_berlin.jpg` | Kathrine Switzer at the 2011 Berlin Marathon Expo, Sept 24, 2011, holding *Marathon Woman*, the 1967 photos displayed behind her | Commons, photo by "Marathona" | https://commons.wikimedia.org/wiki/File:Kathrine_Switzer_at_the_2011_Berlin_Marathon_Expo.jpg | CC BY-SA 3.0 — "Marathona, CC BY-SA 3.0, via Wikimedia Commons" | 1053×1772 |
| (z6) `shared_boston_marathon.jpg` | Johnny Kelley running the 1935 Boston Marathon — shared hub file, see CREDITS_shared.md | Boston Public Library via DPLA | https://commons.wikimedia.org/wiki/File:John_A._Kelly,_marathon_runner_-_DPLA_-_1e2c5892c5f4a5b3d9b513c967d773d4.jpg | PD (BPL) | 1600×1117 |
