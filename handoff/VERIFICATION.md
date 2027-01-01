# Verification record — release 0.1.7 (2027-01-01)

**Release 0.1.7 (2027-01-01, cache tag `20270101-r5`):** citymeter-shell 0.16.0. The menu lists Condo for Sale, Condo for Rent and House for Sale, a link to a condominium or an estate of theirs opens it, and the list of what opens, grows or closes near a place names the place itself “here”. Otherwise this page looks and works as before. This demo's own tests pass.

**Release 0.1.6 (2027-01-01, cache tag `20270101-r4`):** citymeter-shell 0.15.0. A map that cannot start says why in plain words, a part of the page whose files a site does not hold leaves itself out, the market section says where a register does not reach, and a new block in it lists what opens, grows or closes near the place, each row with its year and the page it was read from. Otherwise this page looks and works as before. This demo's own tests pass.

**Release 0.1.5 (2027-01-01, cache tag `20270101-r1`):** citymeter-shell 0.14.0. Where the page is published its register arrives in parts: the whole country at once, with every point to about a kilometre, and the exact point and the sources of a place when a reader looks at its province. A place opens on its exact point as before, and every count, name and link is the same. The line under the answer that says use is counted also names the page of terms of use of the data. This demo's own tests pass.

**Release 0.1.4 (2026-12-31, cache tag `20261231-r7`):** citymeter-shell 0.13.0. The section of the neighbourhoods says what stands round the places of this kind more than round other businesses of the same district, and what customers told those who asked them. The registered people to December 2030 on a neighbourhood are the middle of the projection, no longer the low end of its range. An open neighbourhood stands clear of the legend, and its card on a phone keeps the count and the buttons. This demo's own tests pass.

**Release 0.1.3 (2026-12-31, cache tag `20261231-r5`):** citymeter-shell 0.12.0: how much the page is used is counted in totals, without knowing who; a line under the answer says what is counted and turns it off. No data file changes. This demo's own tests pass.

**Release 0.1.2 (2026-12-31, cache tag `20261231-r1`):** citymeter-shell 0.11.0: a name typed opens what it means, every view has a short link to send, an open record without a point shows the province it is in, a view about one brand or one company shows all of its places, a place can be kept and set beside another, and the market section says its findings as cards with the people who live round a point and shows the neighbourhoods where this kind of business gathers. No data file changes. This demo's own tests pass.

**Release 0.1.1 (2026-12-26, cache tag `20261226-r2`):** the English page names the leading brands in English, and the documents say that the demo is published. **Release 0.1.0 (2026-12-26, cache tag `20261226-r1`):** first release, made on the model of CityMETER · Bank 0.4.0.

## Automated

- `npm test`: 248 pass, 0 fail (run 2026-12-26).
- `check-new-demo.mjs` of the demo hub, beside CityMETER · Bank 0.4.0: 15 of 15 checks pass (files, shell, discovery, languages, versions, identity, trend, trend-files, hygiene, no-github, campus, look, market, freshness, budget: 134 files on the portal of 250).
- Data: every listing chosen by `scripts/select-listings.py` is in the page's file (24,838); 24,354 of them pass the count rule. The research export was read on 2026-12-25 and 2026-12-26; the SHA-256 of the workbook is in `data/build-report.json` and `handoff/product-brief.json`.
- The market counts of the family (CityMETER · Administrative Area `data/market/`) hold 24,838 branches for this demo, 24,764 of them with a district and 24,736 with a subdistrict; no figure of another dataset changed when it was added.
- Brand marks: 62 of 1,276 brands; every file used has the SHA-256 the research register records, and the bytes in the sprite have the SHA-256 the manifest records.
- Contact data: no published file carries a telephone number, an e-mail address or a LINE account; no address is published.

## Rendered locally

Chrome, 2026-12-26: the country, Khon Kaen (district, English, light), Bang Na Nuea (subdistrict), a branch in a shopping centre, a branch with an approximate position (Thai and English), a listing that is not counted (English), and the country on a phone (393 px, English): no page error, and no Thai word left untranslated but the names of branches and brands without an English name.

The map was drawn with a stand-in for the basemap, which the test machine cannot reach: provinces, districts and subdistricts are coloured and counted, no pin at the country level, and the pins of Khon Kaen when it opens. Not checked here: the basemap and its 3D buildings.

## Live

Release 0.1.0, commit `cca4fac`, read on 2026-12-26:

- `npm run verify:live` on GitHub Pages: 127 files with the bytes of the commit, 0 failed.
- The demo portal published it with the other 49 demos: 306 of 306 live checks pass, and the family check finds citymeter-shell 0.10.1 and the same 50 datasets in the menu of every demo.
- In Chrome on the portal: the country and Bangkok in Thai and English, Bang Na Nuea (subdistrict) with its opportunity and risk cards, the same pages at 393 px without sideways scroll, and the dataset picker of Hotel, Bank, School and Non-bank in both languages, which lists Non-bank in Location and opens it with the province and the language kept.
- Found there and corrected in 0.1.1: the English page wrote the leading brands of an area in Thai.
