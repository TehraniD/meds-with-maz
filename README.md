# Meds with Maz

Psych meds explained by a pharmacist. Every med page covers three angles:

1. **The clinical picture**: what the current FDA label says, plus pharmacist pearls.
2. **What people say**: short, linked excerpts from public Reddit threads, with no usernames.
3. **Courtroom & settlements**: lawsuits, settlements and regulatory actions, linked to primary sources.

Live site: https://tehranilabs.org/meds-with-maz/

## Adding a med (one batch = 5 meds)

1. Copy `data/meds/_TEMPLATE.json` to `data/meds/<slug>.json`.
2. Fill it in:
   - Label facts come from the current FDA label (openFDA or DailyMed). Record the brand, manufacturer, effective date and set ID.
   - Patient quotes must be under 15 words, word for word, linked to the thread, with no usernames.
   - Court entries should link to a primary source when one exists (court opinion or order, DOJ, FDA, SEC).
3. Run `python3 build.py`. It regenerates `index.html`, `about.html` and every page in `meds/`.
4. Open `index.html` locally to check, then commit and push.

Don't edit the generated HTML by hand; it gets overwritten on the next build. Edit the JSON instead.

## Files

| Path | What it is |
|---|---|
| `data/meds/*.json` | One file per med, the only content you edit |
| `build.py` | Turns the JSON into pages (Python 3, standard library only) |
| `assets/style.css`, `assets/app.js` | Styling and the search/filter on the home page |
| `index.html`, `about.html`, `meds/*.html` | Generated pages |

## Ground rules

- Education, not medical advice. No individual dosing advice.
- Nothing is copied from CrazyMeds (copyrighted). The archived site is only linked, for history.
- The 988 crisis line stays in the footer of every page.

## Batch log

- **Batch 1** (2026-12-05): bupropion, sertraline, lamotrigine, quetiapine, aripiprazole
- **Batch 2** (next): lithium (label already pulled), plus 4 more
