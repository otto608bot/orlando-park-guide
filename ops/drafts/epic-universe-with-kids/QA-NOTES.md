# QA notes: epic-universe-with-kids-rides-by-height (2026-12-14)
Sanity draft: `drafts.blogPost-epic-universe-with-kids-rides-by-height` (82 blocks, ~2,420 words, readTime 11). **Not published.** Hero set on the draft: real Wikimedia Commons photo (Cosmos Fountain, Celestial Park), swapped in 2026-12-14 to replace the generated art; credits in `ops/buffer/epic-universe-with-kids-rides-by-height-2026-12/CREDITS.md`.

## Sources (all accessed 2026-12-14, saved in `official/`)
- Universal ride height requirements page (`uo-heights.txt`): all 11 Epic heights, supervising-companion rules, test-seat asterisks, no hand-held infants on Carousel/Fyre Drill.
- 11 Epic ride pages (`ride-*.txt`): heights, ride types, descriptions quoted ("Soak or Be Soaked Sea Battle", "thrilling family coaster", "a fun coaster", "glowing eyes and gnashing teeth", 37 mph, 62 mph / 133 ft), Stardust "Child Swap Available".
- Park hours page (`uo-park-hours.txt`): Temporary Closures — **Fyre Drill Jan 25 – Feb 4, 2027** (only Epic item); JPRA reopening Jan 27, 2027; Volcano Bay closed until on/before Apr 1, 2027.
- Theme park services (`uo-theme-park-services.txt`): free queue lockers at Hiccup's / Monsters Unchained / Stardust; entrance lockers; Family Care Center + First Aid adjacent to Ministry of Magic; Child Swap.
- Rider safety (`uo-rider-safety.txt`): Stardust metal detector; hand-held infant list (Astronomica, Le Cirque Arcanus, The Untrainable Dragon, Viking Training Camp).
- Viking Training Camp page (`uo-viking-training-camp.txt`); Holidays page (`uo-holidays.txt`: Nov 14, 2026 – Jan 3, 2027, Snoggletog at Isle of Berk, festive décor at Super Nintendo World); park tickets page (`uo-park-tickets.txt`: One-Park-Per-Day, P2P incl. Epic, 3–5-day P2P all four parks, hotel Express Unlimited not valid at Epic); Epic park page (`uo-epic-park.txt`).
- Universal's own Discover Universal blog (`du-epic-shows.txt`, published Jan 22, updated Jul 7, 2026): two indoor sit-down stage shows (Le Cirque Arcanus, The Untrainable Dragon), Celestial Goodnight nightly weather permitting.
- Dead official URLs (not used): `/things-to-do/entertainment/le-cirque-arcanus` ("This page has rolled out"), `/things-to-do/entertainment/the-untrainable-dragon` (empty). Show facts come from the Discover Universal blog + rider safety page only.

## QA pass 1 (author: links, anchors, format, tag) + pass 2 (independent: facts vs official/, policy, brand, disclosure)
`python3 qa.py` → **110 checks, 0 fails** (`qa-output.txt`). Covers: all 26 links resolve 200; anchors ≤60 chars; Amazon tag only `planyourpar0a-20` (no `planyourpark-20`); no tables/empty blocks; trailing slashes; disclosure first and before first affiliate link; 6 ride-finder links, /parks/, /deals/, /parks/epic-universe/, ranked guide + 1-day plan; no first-person lore/visits, prices, Genie/LL, age mapping or crowd claims; 9 heights matched to the height page AND each ride page; 2 no-minimum rides matched; glance bands; counts 2/3/8/11; Fyre Drill closure; JPRA + Volcano Bay dates; holiday facts; lockers, Family Care Center, metal detector, infant list, tickets/Express; all quotes verbatim in official text.
Content integrity (`integrity-output.txt`): 25 published posts OK; draft run through `analyze_post` → severity ok, no flags.
**Rendered QA (local build, drafts perspective, scratch copy outside the repo):** page renders 200 with correct title/meta description; 0 high, 6 medium findings, all template "helpful links" cards with long anchors (present on every post). Amazon links render as `/dp/` with `data-amazon-tag="planyourpar0a-20"`; no pick box injected (slug intentionally not mapped in `AMAZON_TAG_BY_SLUG`). Output: `local-render-qa-2026-12-14.txt`.
Production baseline (`live-qa-baseline-2026-12-14.txt`): 55 high / 125 medium across 25 published posts, all pre-existing. Most highs are Amazon pick-box cards from PR #85 (card text counted as one long Amazon anchor). Flag: the QA rule and the pick-box design now conflict; not caused by this draft.

Manual review fixes during QA: Volcano Bay closure added to the 3–5-day P2P line (it's closed until Apr 1, 2027); un-quoted two lines whose capitalization differed from Universal's headline text; replaced the unmapped "portable phone charger" Amazon search link (renderer would unlink it) with catalog `/dp/` links for all three gear items.

## Ride finder check → `HEIGHT-MISMATCHES.md`
- **heightRequirement: 11/11 match official. 0 mismatches.** (`height` field unset on all 11.)
- isClosed: 0 mismatches today. Fyre Drill closure starts Jan 25, 2027 (flip as a draft then).
- Name fixes as Sanity drafts (review): `drafts.UzjbPEJ4gI65TQn8dVaTDu` "Battle of the Ministry of Magic" → "Harry Potter and the Battle at the Ministry"; `drafts.r5PBb5Nahg2bY9oktiHnab` "Donkey Kong Mine Cart Madness" → "Mine-Cart Madness". Backups + revert in `ride-fix-2026-12-14/`.

## Flags for the CEO
1. Cannibalization: `epic-universe-rides-ranked-guide` (1,023 impr / 0 clicks) currently catches the kids/height queries. Recommend a follow-up CTR refresh that retargets it to "best rides ranked" and links here.
2. Amazon: per instruction this post uses `planyourpar0a-20` only and was **not** mapped to `pyp-heights-20` like the other series posts.
3. Re-check on publish day: Fyre Drill window, holiday end date (Jan 3), Volcano Bay date.

## Image swap (2026-12-14)
- All three images (hero, Instagram, pin) are now real Wikimedia Commons photos of Epic Universe, replacing the generated art. The generated hero and pin had a castle that looked like Cinderella Castle; the castle flag is resolved. Credits: `ops/buffer/epic-universe-with-kids-rides-by-height-2026-12/CREDITS.md`.
- Sanity draft hero updated to the photo asset `image-9e6b8878f50ed90c74cfe0d89caa8e6f10d85f2f-1376x768-jpg` with new alt text. Draft only; nothing published.
