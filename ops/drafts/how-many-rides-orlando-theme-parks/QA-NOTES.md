# QA notes: how-many-rides-orlando-theme-parks (2026-11-30)

## Results
- **Pass 1 (author: links, anchors, format, SEO, disclosure, affiliate tag, brand/lore, ride-finder/park-chooser coverage) + Pass 2 (independent facts: every count recomputed from `rides_data.py`, all 130 rides named, each height matched in its saved official page, 50+ dated claims string-matched to official captures):** `python3 qa.py` → **436 checks, 0 fails** (`qa-output.txt`). All internal links return 200; Amazon links use only `tag=planyourpar0a-20`; every anchor ≤ 60 chars; no markdown tables (the blog renderer has no table type, so counts are bullets).
- **Content integrity** (`scripts/content_integrity_check.py` `analyze_post` on the Sanity draft read back via token): severity **ok**, 0 flags, 124 blocks, 16,305 body chars (`integrity-output.txt`).
- **Live blog QA** (`scripts/live_blog_qa.py`) can't run until the post renders. Run it on the Netlify deploy preview after push, and on production after publish.
- **Heights/status vs Sanity `heightRequirement`/`isClosed`:** see `HEIGHT-MISMATCHES.md` (130 rides: 0 height mismatches on hard minimums; 1 SeaWorld height nuance (Elmo); 6 status differences (2 fixed as drafts, 4 temporary closures flagged); 5 missing docs; Antarctica open in Sanity but gone from SeaWorld's rides page).

## Fixes made during QA
- Replaced a markdown table with bullets (renderer would show raw pipes).
- LEGOLAND quote changed to its FAQ wording ("over 50 LEGOLAND Florida rides and attractions") because the same page also says "more than 60 … rides, shows and attractions".
- Softened unverifiable phrasing: "most headline rides start at 40" → "3 to 5 rides start at exactly 40 inches"; "LEGOLAND is the best park for 34–39 inch kids" → "has more rides with a 30- to 38-inch minimum (10) than any other park here"; Main Street Vehicles hours stated as the Nov 30 hours only; "rides can close without notice" now attributed to LEGOLAND and Universal's own wording.
- Kid Power Towers: LEGOLAND's height chart says 30" and its ride page says 38". The post states both and doesn't pick one (either way it's open to kids under 40").
- SeaWorld Sesame Street rides: SeaWorld's ride pages say "at least X inches tall **or** accompanied by a supervising companion", so they're described as companion rides, not given a hard minimum.

## Deliberately NOT included
Prices, wait times, crowd predictions, Lightning Lane/Express policies, age-to-height mapping, LEGOLAND holiday event details (not fetched), Universal holiday details (linked to the Nov 23 post), Antarctica: Empire of the Penguin (no longer on SeaWorld's rides page; status unconfirmed), SEAQuest (opens 2027, not counted).

## Open issues for the reviewer
1. **Images generated 2026-11-30** (new, original; files in `ops/buffer/how-many-rides-orlando-theme-parks-2026-11/images/`). Hero set on `drafts.blogPost-how-many-rides-orlando-theme-parks` only via `set_hero.py` (asset `image-9820c977dff950557a123ce5c5c9055d0d65009e-1376x768-jpg`); nothing published.
2. **Ride-finder drafts created (Sanity drafts only, `ride-fix-2026-11-30/`):** Kid Power Towers isClosed true→false (closureNote removed); DUPLO Tractor isClosed→true + dated closureNote. Publish with the post or revert via `revert.py`.
3. **Flagged, not changed:** temporary closures (Jurassic Park River Adventure to Dec 16, Monsters Unchained Dec 11–15, NINJAGO and The Dragon to Dec 18, Abby's Flower Tower), Antarctica still open in Sanity, Elmo's Choo Choo Train 36 vs "36 or with a companion", missing docs (Main Street Vehicles; SeaWorld Abby's Flower Tower, Cookie Drop!, Slimey's Slider, Sunny Day Carousel).
4. Publish-day recheck: Tiana's reopening (Disney says December 2026), Jurassic Park River Adventure (Dec 17), LEGOLAND closures page.
