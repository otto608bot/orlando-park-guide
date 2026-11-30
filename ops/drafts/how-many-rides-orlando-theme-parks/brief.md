# Brief: How Many Rides Are at Each Orlando Theme Park? 2026 Counts by Height (2026-11-30)
- **Slug:** `how-many-rides-orlando-theme-parks` · **Category:** General (`q5bQv6QFqWcAZeLNacatoE`) · **Monetization:** /deals/ ticket CTA + 3 Amazon search links (tag `planyourpar0a-20` only)
- **Format:** cross-park answer post: ride count for 9 parks (4 Disney, 3 Universal, LEGOLAND, SeaWorld), counts by height bucket, every ride named by height, December 2026 closures and Disney holiday ride overlays. Strong links into the ride finder (per-park `/rides/for/<park>-all/`, under-40 landings) and the park chooser.

## Demand (GSC sc-domain:planyourpark.com, read-only pull 2026-11-30)
Files: `analytics-review-2026-11-30.txt` (standard script), `gsc-top-queries-2026-11-30.txt`, `gsc-how-many-rides-cluster-2026-11-30.txt`. Windows: **28d = 2026-11-01 → 2026-11-28**, **90d = 2026-08-31 → 2026-11-28** (2-day GSC lag). Site 28d: 45 clicks / 7,657 impressions / CTR 0.59% / avg pos 14.6.

**"How many rides" cluster (no page built for this intent today):**
- 28d: **11 queries, 94 impressions, 0 clicks, CTR 0.00%, impression-weighted avg position 26.0**
- 90d: **14 queries, 137 impressions, 0 clicks, avg position 29.8**

| Query | 28d impr | 28d pos | 90d impr | 90d pos |
|---|---:|---:|---:|---:|
| how may rides are at epcot | 23 | 29.8 | 32 | 29.3 |
| how many rides are at animal kingdom | 17 | 19.5 | 17 | 19.5 |
| how many rides are at legoland florida | 15 | 35.5 | 34 | 39.0 |
| how many rides are at magic kingdom | 11 | 20.5 | 11 | 20.5 |
| how many rides at epic universe | 9 | 25.1 | 10 | 25.2 |
| epcot size | 5 | 27.6 | 10 | 29.0 |
| how many rides are at epic universe | 5 | 35.0 | 10 | 37.8 |
| how many rides will epic universe have | 5 | 16.6 | 5 | 16.6 |
| how many rides at epcot / are in animal kingdom? / does epic universe have | 4 | 1–28 | 5 | |
| (90d only) …islands of adventure / each park at disney world / universal studios orlando | — | | 3 | 29–65 |

- Ranking pages today (28d): `/parks/epcot/` 24, `epic-universe-rides-ranked-guide` 19, `/rides/for/legoland-48/` 12, MK post 11, AK post 18 (two URL variants), EPCOT post 9. Answers are scattered across 8 URLs at positions 17 to 34, none built for it.
- **Primary target:** "how many rides are at [park]" across parks. **Title/H1:** "How Many Rides Are at Each Orlando Theme Park? 2026 Counts by Height". FAQ answers each park query directly.
- **Timeliness (December):** dated closures through December (Tiana's Bayou Adventure refurb, expected back December 2026; Jurassic Park River Adventure reopens Dec 17; Monsters Unchained Dec 11–15; LEGOLAND NINJAGO and The Dragon Nov 30–Dec 18), Disney holiday ride overlays (Jingle Cruise, Glimmering Greenhouses Nov 27–Jan 6, Guardians/Saucers/Rock 'n' Roller holiday music), and early-2027 closures (Pirates of the Caribbean from Jan 11, 2027).
- Seasonal queries: still no Christmas/holiday demand for the site (28d: 2 queries, 2 impressions), so holidays are a section, not the topic.

## Why not the bigger clusters (honest call)
- **"Orlando parks / theme parks in Orlando" (28d: 128 queries, 986 impressions, 0 clicks, pos 26.7; 90d 1,946 impr)** is the biggest gap, but it is exactly what the parked, unpublished draft `drafts.blogPost-orlando-theme-parks-for-families` (PR #79, Nov 16) targets. A second post would cannibalize it. **Recommendation: publish/refresh PR #79** rather than write a duplicate.
- Epic Universe (28d 513 impr, pos 21.6): 3 Epic posts exist; it's a CTR/title fix on `epic-universe-rides-ranked-guide` (392 impr, pos 22.7), not a new post.
- Animal Kingdom (388), Magic Kingdom (191, pos 35), EPCOT (150, pos 40), toddler/preschool (154, pos 40.7), Universal non-Epic (299): existing posts cover these (toddler post Nov 18, Universal post Nov 23); give them time / GSC title reviews.
- Hollywood Studios: 1 impression in 28d/90d (no page exists, so no demonstrated demand).

## Cannibalization check (Sanity, 2026-11-30)
- Park posts (MK, EPCOT, AK, LEGOLAND, Universal parks, Epic ranked) each answer "how many rides" for one park in passing; this post is the cross-park answer and links to each of them.
- `drafts.blogPost-orlando-theme-parks-for-families` (unpublished): NOT linked; different intent (which park), but keep both titles distinct.

## Outline
Disclosure → quick answer (9 parks) → how we counted → counts by height (bullets; renderer has no table type) → closed/changed in December → holiday ride versions → one section per park listing every ride by height → tips (Rider Switch / Child Swap, closures, park chooser) → deals CTA + 3 Amazon links → FAQ (one per target query).
- **Rules:** official pages only (saved in `official/`, accessed 2026-11-30); no anecdotes; no prices; no wait-time or crowd claims; ages only where the park states an age rule.
- **Ride definition:** anything you board (vehicle, boat, train, seat, simulator). Excludes shows, films, play areas, splash pads, walk-throughs, character meets, extra-fee add-ons. Holiday overlays, multi-station trains and two-version rides count once. Data: `rides_data.py`.
