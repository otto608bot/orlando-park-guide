# QA notes: islands-of-adventure-with-kids-rides-by-height (2026-12-07)
Sanity draft: `drafts.blogPost-islands-of-adventure-with-kids-rides-by-height` (102 blocks, ~2,640 words, readTime 11). Not published. Hero set on the draft 2026-12-07 (phase 2, asset image-f1e3ce7ff5f67d74c41ba3075d9cc34978601eb0-1376x768-jpg).

## Sources (all accessed 2026-12-07, saved in `official/`)
- Universal ride height requirements page (`uo-heights.txt`): every IOA height + supervising-companion rule + test-seat asterisks + Pteranodon 36–56" rule.
- Universal park hours page (`uo-park-hours.txt`): Temporary Closures list (JPRA "Reopening January 27, 2027"; Dudley Jan 4–8, 2027; Popeye Jan 9–Feb 2, 2027; Forbidden Journey Feb 8–19, 2027; Volcano Bay closed to on/before Apr 1, 2027).
- Ride pages (`ride-*.txt`, 16 pages): heights, descriptions quoted (JPRA "will now reopen on January 27, 2027", 85-ft drop; Dudley 75-ft drop, drying machines; Kong content warning; Hogwarts Express "Park-To-Park Ticket Required"; play areas).
- Theme park services (`uo-park-services.txt`): Child Swap, lockers (free at Hulk/FJ/Hagrid's/VelociCoaster; paid at JPRA/Popeye), nursing + companion restrooms, diaper stations.
- Rider safety (`uo-rider-safety.txt`): metal detectors at VelociCoaster/Hulk; loose articles.
- Holidays page (`uo-holidays.txt`) + Nov 11, 2026 press release (`uo-press-holidays-2026-11-11.txt`): Nov 14, 2026–Jan 3, 2027, included with ticket; Grinchmas Who-liday Spectacular, Grinch meet, Who-Ville Tree Lot, The Magic of Christmas at Hogwarts Castle, Seuss treats; Grinch breakfast + Holiday Tour (extra; tour needs two-park P2P).
- Park tickets FAQ (`uo-park-tickets.txt`): base vs Park-to-Park; Hogwarts Express needs P2P; prices vary by day.
- Note: the official "Holidays at Islands of Adventure" sub-page URL returned a soft 404 in headless Chrome, so the press release is the source for IOA holiday specifics.

## QA pass 1 (author: links, anchors, format, tag) + pass 2 (independent: facts vs official/, policy, brand, disclosure)
`python3 qa.py` → **92 checks, 0 fails** (`qa-output.txt`). Covers: all 27 links resolve 200 (Amazon timeouts tolerated), anchors ≤60 chars, Amazon tag only `planyourpar0a-20`, no tables/empty blocks, disclosure first; ≥5 ride-finder links (7), /parks/, /deals/, park page; no first-person lore, prices, Genie/LL, age mapping or crowd claims; 14 heights matched to the official page and to the right glance band; closure dates match the park hours page; holiday facts match official text.
Content integrity (`integrity-output.txt`): 23 published posts OK; draft doc run through `analyze_post` → severity ok, no flags.
Live rendered QA (`live-qa-baseline-2026-12-07.txt`): **production baseline only** (post isn't live). 11 high / 114 medium, all pre-existing on other posts (template "helpful links" cards with long anchors, e.g. `/rides/for/disney-world-under-40/` 124 chars). Not caused by this draft. Re-run on the deploy preview/production after publish.

Manual review fixes during QA: corrected the January water-ride overlap explanation (first draft wrongly said all three closed at once); Seuss Landing has 2 (not 3) no-minimum rides; replaced "kids-only" (Pteranodon allows adults with a child) and unsourced "spinning couch" / "often the first coaster" wording with Universal's own wording; removed a wrong claim that Toon Lagoon closures overlap the holidays.

## Ride finder (heightRequirement) check → `HEIGHT-MISMATCHES.md`
- 18/18 IOA heights match official. **No heightRequirement mismatches.**
- **Status mismatch:** Jurassic Park River Adventure published doc had `isClosed: null`. Draft `drafts.UzjbPEJ4gI65TQn8dT7iky` created (`isClosed: true` + closureNote, reopening Jan 27, 2027). Backup + `revert.py` in `ride-fix-2026-12-07/`. Not published.

## Flags for the CEO
1. **Live post now out of date:** `universal-orlando-parks-with-kids` (published) says JPRA is "closed January 5 to December 16, 2026" / "closed until December 16, 2026" and has a Dec 11–16 tip. Official now: reopening Jan 27, 2027; it also misses Dudley Jan 4–8, 2027. Needs a draft patch after approval (not done here).
2. Upcoming closures to flip in Sanity as they start: Dudley (Jan 4), Popeye (Jan 9), Forbidden Journey (Feb 8); revert JPRA draft after Jan 27, 2027.
3. Re-check on publish day: JPRA date, the 2027 closure windows, holiday dates.
