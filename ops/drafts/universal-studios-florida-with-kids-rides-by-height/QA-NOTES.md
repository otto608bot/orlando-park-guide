# QA Notes: Universal Studios Florida with Kids: Rides by Height, Best Picks, and a Simple Plan (2027) (2026-12-21)

## Draft Dual QA (`qa.py` -> `qa-output.txt`)
- **Result:** **59/59 passed, 0 failed**
- **Pass 1 (Factual, voice, affiliate, internal links):**
  - All 12 operating Universal Studios Florida rides verified against official Universal Orlando pages accessed 2026-12-21 (`official/`).
  - All 12 operating rides match Sanity `heightRequirement` (0 mismatches); both permanently closed rides (Hollywood Rip Ride Rockit, Fast & Furious – Supercharged) are already marked `isClosed: true` in Sanity (0 closure mismatches).
  - Temporary closures (Po Live!, Finnegan's Bar & Grill) and Holidays at Universal (through Jan 3, 2027) verified on official Universal Orlando pages.
  - Affiliate disclosure is the very first block and precedes all affiliate links.
  - All 5 Amazon links use ONLY `tag=planyourpar0a-20` (zero occurrences of `planyourpark-20`), with max Amazon anchor length 32 chars (well under 60 chars).
  - Warm, clear, direct voice per `ops/brand-voice.md`; zero invented anecdotes, personal visits, or conflicting family lore.
  - All 15 internal links (6 USF Ride Finder URLs, `/parks/`, `/parks/universal-studios-florida/`, `/deals/`, `/affiliate-disclosure/`, and 5 related live blog posts) verified live HTTP 200.
- **Pass 2 (Structure, SEO, Portable Text, images/credits):**
  - Title length: 90 chars (contains primary query); Excerpt length: 165 chars (<= 170).
  - No empty headings, no empty list items, no markdown tables, all internal links end with trailing slash.
  - Sanity draft saved ONLY as `drafts.blogPost-universal-studios-florida-with-kids-rides-by-height` (73 Portable Text blocks, 2,554 words). Published document does not exist.
  - Real Wikimedia Commons CC hero photo uploaded to Sanity (`image-efbc0980ad9cdc02883d1d4e6b3550e43262ae8f-1376x768-jpg`) and attached to the draft with descriptive alt text.
  - Social pack images (`hero-1376x768.jpg`, `instagram-1x1.jpg`, `pin-1000x1500.jpg`) and `CREDITS.md` verified present; all 3 UTM links verified via `utm_check.py`.

## Repo-wide QA Scripts (2026-12-21)
- `scripts/content_integrity_check.py`: saved in `content-integrity-check-2026-12-21.txt`.
- `scripts/live_blog_qa.py --fail-on high`: saved in `live-blog-qa-2026-12-21.txt` (note: runs against currently published live posts; our new post is Sanity-draft-only and will be re-checked after publish/deploy).
