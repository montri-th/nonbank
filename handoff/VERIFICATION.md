# Verification record — release 0.1.0 (2026-12-26)

**Release 0.1.0 (2026-12-26, cache tag `20261226-r1`):** first release, made on the model of CityMETER · Bank 0.4.0.

## Automated

- `npm test`: 247 pass, 0 fail (run 2026-12-26).
- `check-new-demo.mjs` of the demo hub, beside CityMETER · Bank 0.4.0: 15 of 15 checks pass (files, shell, discovery, languages, versions, identity, trend, trend-files, hygiene, no-github, campus, look, market, freshness, budget: 134 files on the portal of 250).
- Data: every listing chosen by `scripts/select-listings.py` is in the page's file (24,838); 24,354 of them pass the count rule. The research export was read on 2026-12-25 and 2026-12-26; the SHA-256 of the workbook is in `data/build-report.json` and `handoff/product-brief.json`.
- The market counts of the family (CityMETER · Administrative Area `data/market/`) hold 24,838 branches for this demo, 24,764 of them with a district and 24,736 with a subdistrict; no figure of another dataset changed when it was added.
- Brand marks: 62 of 1,276 brands; every file used has the SHA-256 the research register records, and the bytes in the sprite have the SHA-256 the manifest records.
- Contact data: no published file carries a telephone number, an e-mail address or a LINE account; no address is published.

## Rendered locally

Chrome, 2026-12-26: the country, Khon Kaen (district, English, light), Bang Na Nuea (subdistrict), a branch in a shopping centre, a branch with an approximate position (Thai and English), a listing that is not counted (English), and the country on a phone (393 px, English): no page error, and no Thai word left untranslated but the names of branches and brands without an English name.

The map was drawn with a stand-in for the basemap, which the test machine cannot reach: provinces, districts and subdistricts are coloured and counted, no pin at the country level, and the pins of Khon Kaen when it opens. Not checked here: the basemap and its 3D buildings.

## Live

Not yet published.
