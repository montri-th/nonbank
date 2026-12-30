# Changelog — CityMETER · Non-bank

Newest first. Figures are listings in the research register on the day it was read, not a count of every lender's branch in Thailand.

## 0.1.1 — 2026-12-26

- The English page names the leading brands of an area in English where the brand has an English name (Muangthai Capital, Srisawad, Ngern Tid Lor, Ngern Chaiyo and others); it wrote them in Thai.
- The documents say that the demo is published, and since when. No figure and no listing changed.

## 0.1.0 — 2026-12-26

- First release, made on the model of CityMETER · Bank 0.4.0: 24,838 listings, 24,354 pass the count rule (branches and offices), of 1,276 brands in 77 provinces — vehicle title loans, pico and nano finance, hire purchase and leasing, credit cards and personal loans.
- One list a brand (`scripts/select-listings.py`): its own branch list where the terms the research read allow it, else the company branch register, the pico-finance register or the licence register. Nothing is matched by likeness, and no branch is taken twice.
- A point worked out from a registered address may be the middle of a subdistrict: it is drawn as a hollow pin, says “ตำแหน่งโดยประมาณ”, lights no building and measures no distance.
- A listing stands in the district and the subdistrict its source states, by official code: 24,764 listings have a district and 24,736 a subdistrict, also where there is no point.
- The country opens on its provinces, coloured and counted: 19,130 pins at once would cover them. The pins come when a province opens, when a filter leaves fewer than 7,000, or closer in, and only those of the view are in the page (`pinsInView` in `js/pins.js`).
- `data/shops.json` keeps the listings a column at a time (`js/rows.js` reads them back), so tens of thousands of branches open as one small file.
- Somwang, Singer, A money and Micro Leasing are not in this release: the terms of their branch lists restrict reuse and no register row stands in for them.
- The shared shell is citymeter-shell 0.10.1: the dataset picker lists Non-bank, in Location.
