# attilailhan.ucer.us

Interactive map of Paris and France in Attilâ İlhan's poems. Cloned on 14 December 2026 from `~/projects/kaptan` (kaptan.ucer.us), which stays a separate site for the poem "Kaptan". One static page, no framework.

- `src/data.js`: the "Kaptan" venues, verses, photo credits, and the table (`MASA` recipes, `SISE` products).
- `src/yeni.js`: venues from the other books, the book layers (`KAT`) and extra verses on existing venues (`ek`).
- `src/tpl.html`: page. `src/geo.json`: map geometry. `python3 build.py` writes `site/index.html`.
- `npx wrangler deploy` publishes `site/` to the `attilailhan` Worker at attilailhan.ucer.us.

- `src/rota.js`: the walking routes ("Şiirlerin izinde yürümek"): stops in order, directions, what to look at. `src/rota-yol.json`: their lines and distances, written by `tools/rota.py`.

Layers: `kaptan`, `sisler` (other poems in Sisler Bulvarı), `yagmur` (Yağmur Kaçağı), `mecburum` (Ben Sana Mecburum), `biraz` (Yasak Sevişmek, 1962-65).

Sources: place list and its evidence are in `~/projects/attila-ilhan/Fransa ve Paris mekanlari.md`. Sisler Bulvarı and Yağmur Kaçağı are quoted second-hand (Serhat Işık, master's thesis, Ege University, 2006); check against the books when they arrive.

Photographs: Roger Henrard, Musée Carnavalet, CC0. Utrillo card: "Rue du Mont-Cenis", public domain, illustrative only. Table photos: Van de Poll, Nationaal Archief (CC0); BnF 1945 map and 1931 ad (public domain); Cointreau 1885 filing by GaelCate (CC BY-SA 4.0). Streets and river: Ville de Paris open data (ODbL). Coastlines: Natural Earth.
The poems are in copyright: show one or two lines per place, never a full text.

Visits: Cloudflare Web Analytics, manual snippet at the end of `src/tpl.html`, with its own token (separate from Kaptan).

Street-level photos: `src/sokak.js`, files `site/foto/sokak-*.jpg`. Order per card: period photos first, present-day photos (caption starts with "Bugün.") next, aerial view last. Rule set by the owner on 14 December 2026 for anything added from then on: a period photo must date from 1951 or earlier and show the place itself; no look-alikes. Pictures already on the site that day (1963 and 1965 ones, "Temsilî" ones) stay. Closed places get text only. The 26 Kaptan places share their photos and texts with `~/projects/kaptan`: change both. Van de Poll (CC0), Agence Rol (public domain), Fortepan (CC BY-SA 3.0) and Commons; each card carries its own credit. Captions say "Temsilî" when the picture is not the place in the poem. The 1948 terrace is Café Capoulade (63 boulevard Saint-Michel): identified from the mirrored awning text and the Panthéon behind it.

## Change and publish

1. Edit `src/`, then `python3 build.py`. After changing stops in `src/rota.js`, run `python3 tools/rota.py` first; the build stops if stops were added, removed or reordered without it.
2. `node tools/check_data.mjs`: statuses, photo files, credits, dashes. Must print `ok`.
3. Serve `site/` locally and run `tools/browser_check.js` in the console at 1280x800 and 390x844.
4. `npx wrangler deploy`, then compare the live page with `site/index.html`.

## Versions and the about page

- `src/surum.json`: the versions, newest first. For every publish that a visitor would notice, add an entry (`s` number, `t` publish date, `b` title, `m` what changed) before building. New section or feature: 1.8 to 1.9. Dates of 1.1 to 1.7 come from the Worker's deployment list, 1.0 from the first commit.
- `src/hakkinda.html` is the about page; `tools/hakkinda.py` writes it to `site/hakkinda/index.html` and puts the version line at the foot of the map. Colours, fonts, theme script and visit counter are taken from `src/tpl.html`, place counts from the data. Both texts are Tunca speaking: first person singular, plain, never "Tunca Üçer" in the third person.

## Venue fields (`D` Paris, `U` far places)

`id`, `n` name, `p` [lon, lat], `v` verse lines, `o` then, `g` today, `l` links.
- `s`: status and dot colour. `acik` lilac, `yok` copper (closed), `belirsiz` dashed. Never store anything else here.
- `ol:1`: position is a guess, dashed ring.
- `f`: aerial photo. `sokak`: street-level photos, filled from `src/sokak.js`. `r`: painting (Utrillo).
- `k`: book layer. `si`: poem and book. `e`: the same place in another poem. `kenar`: outside the city, kept at the map edge.

## Walking routes

Four walks; order and streets are ours, the places are from the poems, and the page says so. `tools/rota.py` finds the shortest way over the street network in `src/geo.json`, so no routing service is needed. `u` corner points keep the line on the streets named in the text, `duz:1` draws a straight stretch through a garden or up stairs. In the map menu a walk is a filter (`r0` to `r3`) like the book layers. Verses come from the place's own `v` or `e`, never typed again in `rota.js`. Google Maps takes at most 9 stops between start and end (3 in a phone browser), so stops with `g:0` are left out of that link.

## Records

- `docs/VERIFICATION.md`: what was checked on 14 December 2026, what was rejected, what is still open (both sites).
- `docs/street-photos.json`: source, licence and crop of every street photo. `tools/street_photos.py` downloads and crops them again.
- Local git repository, no remote.

## Crawler files

- `python3 build.py` writes `site/index.html`, and through `tools/seo.py` the crawler files: `site/llms.txt`, `site/sitemap.xml`, `site/robots.txt`. Needs `node`.
- `tools/seo.py` (same file in both poem-map repos) also puts the venue list into the page as static HTML and adds JSON-LD, because LLM crawlers do not run the page script. The script overwrites that static list on load. `llms.txt` and JSON-LD carry no verse.

## Lisans

Kaynağı açık, ticari kullanıma kapalı. Kod PolyForm Noncommercial 1.0.0 (`LICENSE`), metin ve veri CC BY-NC-SA 4.0 (`LICENSE-CONTENT`). Alıntılar, fotoğraflar ve harita verisi gibi başkalarına ait içerik bu lisansların dışındadır; ayrıntı `NOTICE.md`, katkı koşulları `CONTRIBUTING.md`.
