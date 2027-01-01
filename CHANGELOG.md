# Changelog — CityMETER · Non-bank

Newest first. Figures are listings in the research register on the day it was read, not a count of every lender's branch in Thailand.

## 0.1.7 — 2027-01-01

- citymeter-shell 0.16.0. The menu lists Condo for Sale, Condo for Rent and House for Sale, a link to a condominium or an estate of theirs opens it, and the list of what opens, grows or closes near a place names the place itself “here”. No data file changes.

## 0.1.6 — 2027-01-01

- citymeter-shell 0.15.0. A map that cannot start says why in plain words, a part of the page whose files a site does not hold leaves itself out, the market section says where a register does not reach, and a new block in it lists what opens, grows or closes near the place, each row with its year and the page it was read from. No data file changes.

## 0.1.5 — 2027-01-01

- Where the page is published its register arrives in parts: the whole country at once, with every point to about a kilometre, and the exact point and the sources of a place when a reader looks at its province.
- A place opens on its exact point as before, and every count, name and link is the same.
- citymeter-shell 0.14.0. No data file changes.

## 0.1.4 — 2026-12-31

- The section of the neighbourhoods says what stands round the places of this kind more than round other businesses of the same district, and what customers told those who asked them.
- The registered people to December 2030 on a neighbourhood are the middle of the projection, no longer the low end of its range. An open neighbourhood stands clear of the legend, and its card on a phone keeps the count and the buttons.
- citymeter-shell 0.13.0.

## 0.1.3 — 2026-12-31

- How much the page is used is counted in totals, without knowing who. A line under the answer says what is counted and turns it off.
- citymeter-shell 0.12.0. No data file changes.

## 0.1.2 — 2026-12-31

- A name typed in the search box opens what it means: a brand, a company, a shop, a centre or an area (`js/find.js`).
- Every such view has a short link to send, and a place can be kept in the reader's own browser and set beside another.
- A view about one brand or one company shows all of its places and says first where they stand.
- The market section says its findings as cards, with about how many people live round a point.
- The market section shows where this kind of business gathers, what it stands with and where that place is heading; each neighbourhood has a link of its own.
- citymeter-shell 0.11.0. No data file changes.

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
