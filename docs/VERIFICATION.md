# Verification log, 14 December 2026

Covers attilailhan.ucer.us and kaptan.ucer.us. An outside review listed errors on both sites; every error it claimed was checked again against a source, the poem texts or the browser. Its list of "no problem" items was not rechecked one by one.

## Confirmed and fixed (both sites live since 14 December 2026)

| Claim | Evidence | Change |
|---|---|---|
| Closed places look open | Our own bug: the photo list was stored in `d.s`, the field that holds the open/closed status. Kaptan had it too | Photos moved to `d.sokak`; `tools/check_data.mjs` now fails if it returns |
| Café de l'Écluse is not an Irish pub today | Wine O'Clock is listed at 15 quai des Grands-Augustins (Mapstr, Sluurpy); the Galway pub is at number 13. French Wikipedia still says "pub irlandais" | Card text. Cabaret closed in 1975, wine bar 1978 to 2017 |
| Depart café is in Paris | İlhan's memoir, quoted on [cahilog.com](https://www.cahilog.com/haber/atilla-ilhan-maria-missakian-anisi-siiri-hikayesi-): he met Maria Missakian there in her lunch breaks, when she worked on boulevard Saint-Michel | New lamp at 1 place Saint-Michel, dashed, because no source states the address |
| Gare de l'Est, second verse | Yasak Sevişmek prints "place clichy" as part 3 of "biraz paris" | Label is now "Biraz Paris" 3 |
| Avenue de Wagram and boulevard Raspail cut short | Paris open data: Wagram ends at place de Wagram, Raspail at place Denfert-Rochereau | Card texts |
| Spelling of "fıskiyeler" and "cenova'ya" | İlhan's other books print "fıskiye"; names take an apostrophe elsewhere on the site | Verses |
| Duble bira missing from the table | It is in part 4 of "Kaptan" | Product added on attilailhan (Kaptan had it) |
| A tap opens the neighbour's card | Measured at 1280x800: 15 lamps on attilailhan, 6 on Kaptan | The lamp nearest to the pointer wins (`enYakin`) |
| Card covers the bottom buttons | Measured at 1280x800: 21 lamps on attilailhan, 8 on Kaptan | Card height is limited above the controls (`otur`) |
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
- No free photograph was found of Au Vieux Châtelet, Café de l'Écluse or Dupont. Their street pictures are labelled "Temsilî".

## Street-level photographs

- Sources, licences and crops: `street-photos.json`.
- The 1948 terrace (`capoulade1` to `3`) has no café name in the archive. Café Capoulade, 63 boulevard Saint-Michel, is our identification, from the mirrored awning text and the Panthéon behind it.
- `cyrano1` and `cyrano2` (1965) show the Café Cyrano sign beside the Moulin Rouge, so the café existed in the years of "Biraz Paris".
- Well-known street photographers (Doisneau, Ronis) are in copyright: link, never embed.
