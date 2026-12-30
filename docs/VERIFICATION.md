# Verification log, 14 December 2026

Covers attilailhan.ucer.us and kaptan.ucer.us. An outside review listed errors on both sites; every error it claimed was checked again against a source, the poem texts or the browser. Its list of "no problem" items was not rechecked one by one.

## Confirmed and fixed (both sites live since 14 December 2026)

| Claim | Evidence | Change |
|---|---|---|
| Closed places look open | Our own bug: the photo list was stored in `d.s`, the field that holds the open/closed status. Kaptan had it too | Photos moved to `d.sokak`; `tools/check_data.mjs` now fails if it returns |
| Café de l'Écluse is not an Irish pub today | Wine O'Clock is listed at 15 quai des Grands-Augustins (Mapstr, Sluurpy); the Galway pub is at number 13. French Wikipedia still says "pub irlandais" | Card text. Cabaret closed in 1975, wine bar 1978 to 2017 |
| Depart café is in Paris | İlhan's memoir, quoted on [cahilog.com](https://www.cahilog.com/haber/atilla-ilhan-maria-missakian-anisi-siiri-hikayesi-): he met Maria Missakian there in her lunch breaks, when she worked on boulevard Saint-Michel | New dot at 1 place Saint-Michel, dashed, because no source states the address |
| Gare de l'Est, second verse | Yasak Sevişmek prints "place clichy" as part 3 of "biraz paris" | Label is now "Biraz Paris" 3 |
| Avenue de Wagram and boulevard Raspail cut short | Paris open data: Wagram ends at place de Wagram, Raspail at place Denfert-Rochereau | Card texts |
| Spelling of "fıskiyeler" and "cenova'ya" | İlhan's other books print "fıskiye"; names take an apostrophe elsewhere on the site | Verses |
| Duble bira missing from the table | It is in part 4 of "Kaptan" | Product added on attilailhan (Kaptan had it) |
| A tap opens the neighbour's card | Measured at 1280x800: 15 dots on attilailhan, 6 on Kaptan | The dot nearest to the pointer wins (`enYakin`) |
| Card covers the bottom buttons | Measured at 1280x800: 21 dots on attilailhan, 8 on Kaptan | Card height is limited above the controls (`otur`) |
| Phone: no legend, no Neuilly label | Seen at 390 px on attilailhan | "İşaretler" button; places outside the city get their label first |

Also aligned with Kaptan: "mısraımı" (Asor) and "sacré-coeur'de". The text Tunca supplied and art-isanat.com.tr have "mısramı" and "sacre-coeur'de", so check these two in the printed book.

## Rejected

- **Dakar, "güya" missing:** "güya" opens the next line, in Tunca's text and on art-isanat.com.tr. The verse was right.
- **"gare du l'est'de":** the sources found have "gare de l'est'de" ([tutuklunungunlugu](https://tutuklunungunlugu.wordpress.com/2013/01/16/attila-ilhanin-parisi/), the Işık thesis). Not changed.
- **Concorde, M'ba and Ortadoğu'dan Gece Telgrafları links:** they work and show the right content. attilailhan now links to the two poems directly.
- **`/sitemap.xml` and `/favicon.ico` return 404:** true but harmless. One page, and the page declares `/icon.svg`.

## Still open

- Wagram photo inventory number `RP344-6702`. The other Henrard numbers start with `PH`, so this may be a typing error. Not confirmed on the museum page.
- Sisler Bulvarı and Yağmur Kaçağı are quoted second-hand. Check all their verses when the books arrive.
- Which of the two Au Chien qui fume cafés is Tiryaki Köpek, and which student café "Kaptan" means.
- No free photograph was found of Au Vieux Châtelet, Café de l'Écluse or Dupont. The street pictures of the first two are labelled "Temsilî". Dupont has no picture since 23 December 2026.

## Street-level photographs

- Sources, licences and crops: `street-photos.json`.
- The 1948 terrace (`capoulade1` to `3`) has no café name in the archive. Café Capoulade, 63 boulevard Saint-Michel, is our identification, from the mirrored awning text and the Panthéon behind it.
- `cyrano1` and `cyrano2` (1965) show the Café Cyrano sign beside the Moulin Rouge, so the café existed in the years of "Biraz Paris".
- Well-known street photographers (Doisneau, Ronis) are in copyright: link, never embed.

## Kaptan: present-day check, 14 December 2026

Each place was checked on Google Maps and Street View that day. Published the same day.

| Place | Status | What is there now | Basis |
|---|---|---|---|
| Au Vieux Châtelet | open | same café, 1 place du Châtelet | Maps listing, active |
| Julien | open | Bouillon Julien, 16 rue du Faubourg Saint-Denis | Maps listing, active |
| La Samaritaine | open | department store | Maps listing |
| Café de l'Écluse | gone | Wine O'Clock, bar and tapas, 15 quai des Grands-Augustins | Maps; Street View May 2025 |
| Dupont | gone | Hippopotamus steakhouse at 68 boulevard du Montparnasse (corner of rue du Départ), Starbucks at number 70. Rechecked 23 December 2026, see the Dupont section | Maps listing, active |
| Tout-Va-Bien | gone | Monoprix at 15 boulevard Saint-Denis | Street View April 2026 |
| Marivaux cinema | gone | restaurant Le Gramont at 15 boulevard des Italiens | Maps; Street View 2026 |
| Renault, Île Seguin | gone | La Seine Musicale (opened 2017) on the island | Maps |
| Streets, squares, stations, churches, tower, river | exist | unchanged in kind; Montmartre station is Grands Boulevards, Luxembourg is an RER B station, Austerlitz is under renovation until 2027 | Maps |

Not confirmed, so left out of the site: the October 2026 opening of the art centre on the upstream tip of Île Seguin (press only), and whether work has started on the Saint-Vincent-de-Paul entrance block.

Photo rule from the owner the same day, for anything added from then on: a period photo must be from 1951 or earlier and show the place itself. Pictures already on the site stay as they are.

- Added period photos: `seine0` (Pont Neuf and the Seine, Albert Tucker, c. 1948, State Library Victoria) and `eiffel0` (a couple at the foot of the tower, 1950, Kyytinen collection, Finnish Heritage Agency).
- Added present-day photos, 2015 to 2026, all of the place itself: 18 cards. List, licences and crops in `~/projects/kaptan/docs/street-photos.json`.
- No free present-day photo was found of the Au Vieux Châtelet front. The Commons pictures of the square do not show it clearly.
- Closed places get text only, as asked.
- Looked at and rejected under the rule: Willy Pragher's Paris series (30 June and 1 July 1955: Concorde fountains at night, Porte Saint-Denis, Tour Saint-Jacques, the quays); Van de Poll 1948 at the railings of the Jardin du Luxembourg (the garden, not the station); Emmy Andriesse 1951 student on a terrace (place unknown); rue Norvins "1950s" (year unknown).
- Commons text search was often too busy; category listings worked.

## attilailhan: present-day check of the other 25 Paris places, 14 December 2026

The 26 shared places carry the Kaptan results above. Published the same day, version `6705da4a-abf3-404b-bd52-e3e4978c29ef`; the live page and all 127 photo files matched the local copies.

| Place | Status | What is there now | Basis |
|---|---|---|---|
| Café Mahieu, 65 boulevard Saint-Michel | gone | McDonald's on the corner of rue Soufflot | Maps; the address in store directories |
| Café Cyrano, 82 boulevard de Clichy | gone | Moulin Rouge shop | Street View August 2026; same low building as in `cyrano1` (1965) |
| Les Deux Magots | open | same café | Maps listing |
| Le Départ, 1 place Saint-Michel | open | Le Départ Saint-Michel | Maps listing |
| Au Chien qui fume, both candidates | open | 33 rue du Pont-Neuf and 19 boulevard du Montparnasse | Maps listings |
| Stade Bauer | in use | Red Star still plays there; works go on, new north stand still closed in September 2026 (StadiumDB headline) | photos of a match on 20 November 2026 |
| Streets, squares, stations, garden, wood, cathedral | exist | unchanged in kind | dated Commons photos, 2021 to 2026 |

Added period photos, all 1951 or earlier and of the place itself: `sebastopol1` 1928, `belleville1` 1929, `orfevres1` 1933, `bahce3` and `bahce4` 1948, `italiens2` 1907 (the poem's scene is the Young Turk years), `pigalle2` 1928, `clichy1` 1939, `boulogne1` 1928, `notredame1` 1949, `notredame2` 1948. The year of `notredame1` comes from its Commons title and category, not from the museum text.

- No qualifying free period photo: Barbès station, boulevard Raspail, Gare de l'Est, rue Bonaparte, Les Deux Magots, Gare de Lyon, Saint-Placide, Passy, Le Départ, Place Blanche, rue Jarry, Red Star, Neuilly.
- Rejected: a tank on boulevard Raspail in August 1944 (wrong mood, unclear rights); the 1950 "Quai de Grenelle" film set at Gare de l'Est (the station cannot be seen); the BnF advertising hoardings series, "c. 1950" (places not named, some cars are later); Arend Hendriks, Barbès 1929 (a print, not a photo).

## Editing pass and reference check, 15 December 2026

- Wording: the map now says "nokta" (dot) everywhere it said "lamba" (lamp), and the cards say "nokta" where they said "işaret" for the same marker. The legend button keeps the name "İşaretler". The street lamp in the Utrillo painting caption stays.
- Editor pass: all site prose (3,034 words of cards and recipes plus the page text, poem lines excluded) went through `Writings/Editor/editor_lint.py` in the brainless vault and a manual read against its rulebook. Changes: one "X değil, Y" sentence (Boulevard des Italiens), one repeated claim (Martini-cin: the poet gives no measures, already said in the table intro), "faal" and "düşsel" replaced, Julien photo captions labelled "Bugün." like the others. Lint after the pass: no warnings.
- References: 144 links opened. 135 answered 200. The two font preconnect hosts and one in-page anchor are not pages. Getty (2) and Bridgeman (3) refuse scripts but open in a browser with the right titles. The Granger link for the August 1952 painter at place du Châtelet now lands on a search with no such image, and Roger-Viollet refuses access, so that copyrighted-photo reference was removed from the Châtelet metro card.
- Photo years: every period photo is 1951 or earlier except the 1963 and 1965 photos kept by decision. The page text now says they also appear on the Seine bookstalls and Les Deux Magots cards, not only on the 1962-65 poems.
- Dashed places in "Kaptan" match the page text (seven places).
- Browser check at 1280x800 and 390x844: 66 dots, 129 photos, wrongCard, broken and covers empty.
## Kaptan: Spotify embed, 15 December 2026

Added "Şairin sesinden": the poet reading part 1 (Spotify track 4RTVlegQHGXkLfrSD64dY7, album An Gelir, 2006) as an embed below the map, with a header link. Published as version 3171ce98-20da-4b6f-9264-663e6bfd5b10; live page byte-identical to the local build.

## attilailhan: published 15 December 2026

The editing pass and reference check above went live as version 2f31ace3-9fec-4c47-955d-eaacd051f103. Live page and all 127 photo files byte-identical to the local build on the first try.

## Kaptan: player moved, 15 December 2026

The Spotify player is now a small fixed box at the bottom right (open on desktop, a button on phones; it rises above the map controls while they are on screen). The band section below the map was removed and its note moved to "Fotoğraflar ve belirsizlikler". Published as version 6069058d-9f55-440c-b686-d4b82f89cfdf; the uncached live page is byte-identical to the local build.

## Luxembourg station: outside view, 15 December 2026

Asked for a photo of the square in front of the station rather than the ticket hall, or of the florist itself. Searched Commons (category "Gare du Luxembourg" and its entrances, text search), Europeana (open reuse) and a web search for the florist. Paris Musées and Gallica refuse scripted searches; the Paris Musées search did not load in the browser either. No period photo of the station's exterior and no record of a florist were found. "Gare du Luxembourg, objectno PK.MP.16683" on Commons is Brussels and was rejected.

Added luxembourg2: corner of boulevard Saint-Michel and rue Gay-Lussac, 27 May 2017, xiquinhosilva (Flickr), CC BY 2.0, showing the station's escalator entrance, the Morris column and the corner building. Cropped around the entrance so it stays in frame at 350x250 (desktop card) and 374x205 (phone card). The ticket hall photo stays as the second photo. Browser check at both sizes: 66 dots, 130 photos, no errors.

Published as version 11adf389-8a51-4efe-aed9-b6dade6ab547. Live page and all 128 photo files byte-identical to the local build on the first try.

## Both sites: light theme and cross links, 15 December 2026

The two sites share no code: attilailhan began as a copy of kaptan and the templates have drifted apart, so each change below was made in both `src/tpl.html` files.

- Light theme: hard-coded colours in the page and map (land and water edges, lamp halo, legend, rain, shadows, photo counter) now come from CSS variables; `:root[data-tema=acik]` holds a cream paper palette. Dark stays the default; visitors whose system is set to light get light. A "Gündüz" button in the map controls switches it and the choice is kept in localStorage.
- Cross links in the header next to "Kaptan'ın masası": Kaptan links to attilailhan as "Bütün şiirler", attilailhan links to Kaptan as "Yalnız "Kaptan"". On phones Kaptan's header link to the player is hidden (the player button sits at the bottom right anyway): with four links the header took two lines and the Madagaskar dot ended up under the player button.
- Checks: `check_data.mjs` ok on both; `browser_check.js` at 1280x800 and 375x812 on both: no wrong cards, broken photos or covered controls.

Published as kaptan 8f70dcdc-30a1-409d-ae14-9a38e7776b68 and attilailhan 013546a3-556a-4235-b690-e9cbe6484ba2. Both live pages byte-identical to the local builds.

## Both sites: Google Maps link per place, 16 December 2026

Every place has a "Haritada gör" link with a pin icon that opens Google Maps at the place's own coordinates (`d.p`), not a name search, so closed or renamed venues still land on the right spot. Places with `ol:1` say "Haritada gör (yaklaşık)". In the map card the link sits on the line under the title, next to the poem or part label; in the "Duraklar" list it follows the O gün / Bugün block. A first version put it on its own line in the card, which made the Utrillo card (with the painting) reach the map controls at 1280x800; moving it up fixed that.

Checks: `check_data.mjs` ok on both; `browser_check.js` at 1280x800 and 375x812 on both: no wrong cards, broken photos or covered controls. Published as kaptan b08630f5-fb57-443a-90b5-0cf563dcca52 and attilailhan 231249d8-493b-464a-87ed-e1e919a6b44d; both live pages byte-identical to the local builds.

## Au Vieux Châtelet: open, checked again 16 December 2026

Asked to double-check that the café is open. Both sites already showed it as open (`s:'acik'`); only the "Bugün" line changed.

- Source 1, French company register (recherche-entreprises.api.gouv.fr, SIRENE): establishment 41235625500056, sign "AU VIEUX CHATELET", "à l'angle du 2 quai de la Mégisserie, 1 place du Châtelet", administrative state A (active), NAF 56.10A (traditional restaurant). A second, older establishment at the same address under the same sign (SIRET 44309966800024) closed on 30 September 2009; it is the previous operator, not this one.
- Source 2, Google Maps listing at 1 place du Châtelet: shown as open with today's hours, live "busier than usual" reading, newest visitor photos two days old, and an owner post dated 6 December 2026 announcing the 31 December 2026 New Year's Eve menu.
- TheFork, Tripadvisor and Petit Futé refused scripted fetches (HTTP 403) and were not used.

New "Bugün" line: "Aynı adreste açık. İşletme 6 Aralık 2026'da 31 Aralık yılbaşı menüsünü duyurdu, resmî şirket kaydı da faal (16 Aralık 2026'da kontrol edildi)." Checks: `check_data.mjs` ok on both; `browser_check.js` at 1280x800 on both: no errors. Published as kaptan 1f5d8a7d-8233-4833-b087-30c1df7a2ac9 and attilailhan 6e7e9609-6425-4e98-9fa6-2795fb9387a8; both live pages byte-identical to the local builds.

## Dupont: moved to Montparnasse, 23 December 2026

- **Which branch:** the owner reports that Attilâ İlhan names the Montparnasse Dupont himself in the "Dip Dalgası" programme published on 12 July 2009. The recording was not found online and was not heard during this check; the card cites it on the owner's word.
- **Address around 1950:** 70 boulevard du Montparnasse. Source: the Dupont chain's own list of seven branches, dated "vers 1950", in the Paris specialised libraries ([record](https://bibliotheques-specialisees.paris.fr/in/imageReader.xhtml?id=ark%3A%2F73873%2FFRCGMSUP-751045102-EP02%2FBHPEP021828&ark=%2Fark%3A%2F73873%2FFRCGMSUP-751045102-EP02%2FBHPEP021828)). The same list has 25 boulevard Saint-Michel, the address used on the site until today.
- **The building:** 68 and 70 boulevard du Montparnasse with 1 and 3 rue du Départ, facing the old place de Rennes. Restaurant Lavenue stood there until it failed in 1937; photographs of 1955 and 1964 show Chez Dupont on the corner ([Les Montparnos](https://blogmontparnos.paris/maison-lavenue/)). No source found gives the year Dupont opened there, so 1949 to 1950 rests on the "vers 1950" list.
- **After Dupont:** Taverne de Maître Kanter in the 1980s, until 1994, then Hippopotamus (same blog, from readers' memories).
- **Marker:** [2.324756, 48.843392], between the geocoded points of numbers 68 and 70 (Base Adresse Nationale). `ol:1` removed, the position is no longer a guess.
- **Removed:** the Getty link to the 1953 Dupont-Latin photo and the "Temsilî" terrace picture `capoulade3`, which was captioned as a café on the same boulevard. The picture file stays in `site/foto/`.
- **Not done:** `tools/ecluse_gorsel.py` in kaptan still has the old Dupont point for the Écluse drawing.

## attilailhan: walking routes, 27 December 2026

New section "Şiirlerin izinde yürümek": three walks that join up (left bank, Kaptan's quarter, Montmartre and the three squares) and a fourth along the Seine to Gare de Lyon. All stops are places already on the map.

- **What is documented and what is ours:** no source gives a route by the poet, and the page says so. Three stretches rest on his own words: rue Bonaparte from Les Deux Magots to the Seine ("Bonaparte Sokağı"), the Seine to Gare de Lyon ("Bulvardia"), and the night walk around Barbès and Rochechouart after which he wrote "Bulvardia" (his note, quoted in Işık 2006, p. 78).
- **Lines and distances:** computed from the page's own street data, 5.9, 4.1, 3.2 and 2.9 km. Checked by eye on the street network, not walked and not compared with a routing service.
- **Checked online:** Alliance Française at 101 boulevard Raspail; rue de Chabrol from 85 boulevard de Magenta to 98 rue La Fayette (Archives nationales); rue du Mont-Cenis runs beside Saint-Pierre and crosses rue Saint-Vincent, with steps; Pont Charles-de-Gaulle opened in 1996; Vert-Galant goes under water when the Seine is very high; Google Maps waypoint limits.
- **From general knowledge, no source opened:** rue de Fleurus ends at the garden (the street data agrees), the steps behind the Henri IV statue, rue Houdon and rue de Steinkerque, and the garden closing before evening.
- **Guesses kept apart:** Tiryaki Köpek and Depart are shown as neighbours, not stops, because their addresses are guesses. Rue Jarry is a stop and its text says it is an assumption. Places a walk cannot reach are listed under the routes.

## attilailhan: about page and version numbers, 31 December 2026

New page `/hakkinda/`: how the map was made in nine steps, a link to Tunca's essay "Kaptan'ın İzinde" (tunca.ucer.us/writing/kaptanin-izinde/) and the version list. The map shows the version at its foot and links to the page from the header (on phones only from the foot, so the header stays on one line).

- **Sources of the steps:** steps 1 and 2 and the Dupont interview come from the essay; the rest from the README, this log, the "Fotoğraflar ve belirsizlikler" text and `Fransa ve Paris mekanlari.md`.
- **Version dates:** the numbers are new and given after the fact. Dates are the publish dates in the Worker's deployment list, in Istanbul time; 1.0 is the day of the first commit.
- **Checks:** `check_data.mjs` ok; `browser_check.js` at 1280x800 and 390x844: 66 dots, 129 photos, wrongCard, broken and covers empty. The header links were made slightly smaller because the Neuilly card covered the new link at 1280x800.

Published as version e515182d-7481-4a7e-9fd9-0abbc5c3021a; the live map, about page, llms.txt, sitemap.xml and robots.txt are byte-identical to the local build.

The owner asked for the first person instead of the third; the page and the version notes were rewritten and published the same day as version c4558e84-be6c-4fe1-ba39-35a1a3d508a2, live pages byte-identical to the local build.
