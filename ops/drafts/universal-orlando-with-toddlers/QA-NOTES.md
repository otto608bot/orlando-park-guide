# QA notes: universal-orlando-with-toddlers (2026-12-28)
- **Sanity blog draft:** `drafts.blogPost-universal-orlando-with-toddlers` (73 Portable Text blocks, 1,578 words, 9,398 body chars). **Not published.**
- **Sanity ride closure draft:** `drafts.r5PBb5Nahg2bY9oktfr2V4` (Popeye & Bluto's Bilge-Rat Barges `isClosed: true` for Jan 15–Feb 15, 2027). **Not published** — hold until Jan 15, 2027 and revert on reopen after Feb 15, 2027.
- **Hero image:** Set on the Sanity draft (`image-699c1a287ab90aecd644a6b7d78785df00c6944b-1376x768-jpg`, real Wikimedia Commons photo of Seuss Landing at Islands of Adventure by Jeremy Thompson, CC BY 2.0). Local file: `ops/buffer/universal-orlando-with-toddlers-2026-12/images/hero-1376x768.jpg`. Credits in `ops/buffer/universal-orlando-with-toddlers-2026-12/CREDITS.md`.

## Sources (all accessed 2026-12-28, saved in `official/`)
- Universal ride height requirements (`uo-heights.txt`), rider safety guide (`uo-rider-safety.txt`), childcare/stroller/nursing services (`uo-childcare-services.txt`), park hours & temporary closures (`uo-park-hours.txt`), Holidays at Universal Orlando (`uo-holidays.txt`), DreamWorks Land (`uo-dreamworks-land.txt`), and individual ride/play/show pages (`caro.txt`, `onefish.txt`, `storm.txt`, `kang.txt`, `villaincon.txt`, `minion.txt`, `hogkc.txt`, `hoghm.txt`, `et.txt`, `yoshi.txt`, `trolls.txt`, `cat.txt`, `trolley.txt`, `hippo.txt`, `kong.txt`, `ptera.txt`, `carousel.txt`, `fyre.txt`, `campj.txt`, `ifiran.txt`, `olive.txt`, `viking.txt`, `dwimag.txt`, `lecirque.txt`, `untrainable.txt`, `jpra.txt`, `popeye.txt`, `animalactors.txt`).

## QA results
1. **Dual QA (`qa.py` → `qa-output.txt`):** **64/64 passed, 0 failed.**
   - All internal links resolve HTTP 200 with trailing slashes; all anchors ≤60 chars (Amazon anchors ≤45 chars).
   - Amazon links use ONLY `tag=planyourpar0a-20` (3 links; no `planyourpark-20`).
   - Disclosure is first block and appears before all affiliate links.
   - No first-person lore/invented visits, no markdown tables, no empty headings/list items.
   - Links Universal ride finder (`/rides/for/universal-orlando-under-40/`), park chooser (`/parks/`), and `/deals/`.
   - All 20 rides/play areas and all 2027 closure dates verified against `official/` evidence dated 2026-12-28.
   - Title 78 chars (≤95), excerpt 151 chars (≤170), hero/IG/pin + `CREDITS.md` verified.
2. **Content integrity (`scripts/content_integrity_check.py`):**
   - Production (`integrity-output.txt`): **26/26 published posts OK — 0 issues, 0 high.**
   - Draft (`check_draft_integrity.py` → `draft-integrity-output.txt`): `analyze_post` on `sanity-doc.json` → **severity `ok`, 0 flags** (9,398 chars, 73 blocks).
3. **Rendered HTML QA (`scripts/live_blog_qa.py`):**
   - Draft mode (`draft_live_qa.py` → `draft-live-qa-2026-12-28.txt`): rendered Portable Text body to HTML inside `<main>`, served locally with internal links proxied to `https://planyourpark.com`, and ran `live_blog_qa.analyze_slug` → **0 findings (0 high, 0 medium, 0 low).**
   - Production baseline (`live-qa-baseline-2026-12-28.txt`): **55 high / 131 medium across 26 published posts** (all pre-existing; driven by PR #85 Amazon pick-box cards tripping `overlong_amazon_anchor` and template helpful-link cards tripping `overlong_internal_anchor`). Not caused by this draft.
4. **Social pack UTM check (`ops/buffer/universal-orlando-with-toddlers-2026-12/utm-check.txt`):** all 3 UTM links (facebook, instagram, pinterest) verified.

## Fix made during QA
- **Amazon links switched from search URLs to mapped catalog `/dp/` URLs:** `web/src/config/amazon-products.ts` (`resolveAmazonHref`) unlinks any `amazon.com/s?k=` search query not in `SEARCH_KEY_TO_PRODUCT`. `kids water bottle` and `kids snack containers` were unmapped and would have been silently unlinked on render. Replaced all three links in `post.md` and `sanity-doc.json` with mapped catalog `/dp/` URLs keeping `tag=planyourpar0a-20` only:
  - `stroller fan` → `https://www.amazon.com/dp/B085L71L9R?tag=planyourpar0a-20` (AMACOOL Clip-On Stroller Fan)
  - `kids water bottle` → `https://www.amazon.com/dp/B0B5YHCPJ6?tag=planyourpar0a-20` (Simple Modern Kids Water Bottle 14 oz)
  - `gallon snack and wet-clothes bags` → `https://www.amazon.com/dp/B0DGN9C8QF?tag=planyourpar0a-20` (Ziploc Gallon Freezer Bags)
  - Re-saved `drafts.blogPost-universal-orlando-with-toddlers` (preserving `heroImage`) and re-ran all QA checks (64/64 PASS, 0 integrity flags, 0 rendered QA findings).

## Ride finder check → `HEIGHT-MISMATCHES.md`
- **0 height mismatches** (21/21 rides match official Universal height pages).
- **0 current `isClosed` mismatches** on 2026-12-28.
- Staged `drafts.r5PBb5Nahg2bY9oktfr2V4` for Popeye & Bluto's Bilge-Rat Barges (`isClosed: true`, Jan 15–Feb 15, 2027) — publish on Jan 15, revert after Feb 15.

## Flags for the CEO
1. **Publish timing & seasonal dates:** Holidays at Universal Orlando end Jan 3, 2027 and NYE is Dec 31, 2026 — if published after Jan 3, trim or update the Holidays/NYE bullets.
2. **Popeye closure draft (`drafts.r5PBb5Nahg2bY9oktfr2V4`):** Do not publish before Jan 15, 2027; publish on Jan 15 and revert `isClosed` after Feb 15, 2027. Note also that Universal's official park hours page now lists Dudley Do-Right's Ripsaw Falls as Feb 17–21, 2027 (moved from earlier Jan 4–8 listing).
3. **Amazon tracking tag:** Uses `planyourpar0a-20` only (not mapped in `AMAZON_TAG_BY_SLUG`).
