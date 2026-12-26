# Handoff — CityMETER · Non-bank

Version 0.1.1; first published on 2026-12-26. Read `../AGENTS.md` for project rules, `../PRODUCT_STATEMENT.md` for the user decision, `../DATA_METHOD.md` for selection and counting, `product-brief.json` for machine-readable facts and `VERIFICATION.md` for the verification record.

- Run `npm test` before changing the project. Work on one task at a time. Keep the shared shell in `../js/shell/` under central maintenance.
- Use `../js/dataset.js` and `../scripts/dataset.json` for dataset-specific settings. Read the columns in `../data/shops.json` through `../js/rows.js`.
- Fix source records in the research register. Run `../scripts/select-listings.py` first and keep `web-master.xlsx` outside the repository. Pass that workbook to `../scripts/build-data.py` and `../scripts/build-brand-logos.py`. Then run `../scripts/build-venue-logos.py`. See the final section of `../DATA_METHOD.md`.
- Check the full selection against 24,838 listings and the branches and offices filter against 24,354. Keep the 484 other or pending records visible with their reasons. Do not append unused directories to fill a gap.
- Check that hollow pins remain approximate. The shared `../js/shell/venue-campus.js` reads sites from CityMETER · Shopping Center. Correct venue outlines upstream. Never infer the building of an estimated point.
- `../js/shell/subareas.js` reads outlines from CityMETER · Administrative Area. Check assignments in `../js/area-level.js` and labels in `../js/area-panel.js`. A listing with an area code can lack coordinates.
- In `product-brief.json`, null means unavailable or inapplicable. Retained legacy fields do not define the loan categories. Use the loan table in `../DATA_METHOD.md`. Do not turn missing values into zeros or treat planned URLs as proof of publication.
