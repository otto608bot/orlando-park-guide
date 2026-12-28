# Content pipeline

Stages: `idea` → `brief` → `drafting` → `qa1` → `qa2` → `awaiting_approval` → `published` → `distributed` → `30d_review`

## Now

**Status 2026-09-25:** Analytics OAuth restored. Parks hub mobile chooser + Disney vs Universal kids post **published** (`cf74148` / Netlify `6ab6f4b389ed7300089baf7a`). Integrity 15/15 and live blog QA 15/15 PASS. Next = watch `park_decision_click` / affiliate events and remaining Phase-1 CTR pages (Epic tickets, Epic ranked, MK under-40). Buffer Ideas still full.

| slug / topic | Stage | Why | Monetization | Links |
|---|---|---|---|---|
| universal-orlando-with-toddlers | **qa2 done, images + hero set → awaiting approval (Sanity draft only)** | GSC Universal toddler/young-kids cluster 13 queries / 99 impr / 0 clicks / wpos 30.2; Universal family/kids 69 / 273 / 0 / 21.0; site-wide toddler 108 / 627 / 0 / 35.5 (28d 2026-11-29→12-26); Jan–Feb 2027 closures | tickets + Amazon | `drafts.blogPost-universal-orlando-with-toddlers` · `ops/drafts/universal-orlando-with-toddlers/` · buffer `ops/buffer/universal-orlando-with-toddlers-2026-12/` · Popeye closure draft `drafts.r5PBb5Nahg2bY9oktfr2V4` |
| universal-studios-florida-with-kids-rides-by-height | **qa2 done, real CC images + hero set → awaiting approval (Sanity draft only)** | GSC USF cluster 38 queries / 95 impr / 0 clicks / pos 13.1 (28d 2026-11-21→12-19, up ~3× WoW) + GA4 /parks/universal-studios-florida/ 19 views; completes Universal dry-park trio; Rip Ride Rockit & Fast & Furious permanently closed, Po Live! temp closed | tickets + Amazon | `drafts.blogPost-universal-studios-florida-with-kids-rides-by-height` · `ops/drafts/universal-studios-florida-with-kids-rides-by-height/` · buffer `ops/buffer/universal-studios-florida-with-kids-rides-by-height-2026-12/` |
| epic-universe-with-kids-rides-by-height | **qa2 done (Sanity draft only) → awaiting original images (hero/IG/pin), then approval** | GSC Epic kids/height cluster 12 queries / 41 impr / 0 clicks / pos 13.7; whole Epic cluster 192 / 738 / 0 / 18.6 (28d 2026-11-15→12-12); ranked guide 1,023 impr / 0 clicks has no heights; Fyre Drill closed Jan 25–Feb 4, 2027 | tickets + Amazon | `drafts.blogPost-epic-universe-with-kids-rides-by-height` · `ops/drafts/epic-universe-with-kids/` · buffer `ops/buffer/epic-universe-with-kids-rides-by-height-2026-12/` · ride-name drafts `drafts.UzjbPEJ4gI65TQn8dVaTDu`, `drafts.r5PBb5Nahg2bY9oktiHnab` |
| islands-of-adventure-with-kids-rides-by-height | **qa2 done, images + hero set → awaiting approval (Sanity draft only)** | GSC IOA cluster 8 queries / 35 impr / 0 clicks / pos 45.9 (28d to 2026-12-05) + IOA finder pages 117 impr/0 clicks (90d); JPRA reopening moved to Jan 27, 2027; Grinchmas | tickets + Amazon | `drafts.blogPost-islands-of-adventure-with-kids-rides-by-height` · `ops/drafts/islands-of-adventure-with-kids/` · buffer `ops/buffer/islands-of-adventure-with-kids-rides-by-height-2026-12/` |
| universal-orlando-parks-with-kids | **qa2 done → awaiting images, then approval (Sanity draft only)** | GSC "Universal parks" cluster 137 impr / 0 clicks / pos 29.5 (28d to 2026-11-21); holiday timing | tickets + Amazon | `drafts.blogPost-universal-orlando-parks-with-kids` · `ops/drafts/universal-orlando-parks-with-kids/` · buffer `ops/buffer/universal-orlando-parks-with-kids-2026-11/` |
| magic-kingdom-with-kids-rides-by-height | **awaiting_approval (Sanity draft + PR)** | GSC ~50 impr/0 clicks (MK with kids cluster 2026-09-20→10-17) | tickets + Amazon | `drafts.blogPost-magic-kingdom-with-kids-rides-by-height` · `ops/drafts/magic-kingdom-with-kids/` · buffer `ops/buffer/magic-kingdom-with-kids-2026-10/` |
| parks hub CTR v2 | published + distributed | live; mobile height chooser shipped 2026-09-25 | tickets | https://planyourpark.com/parks/ |
| disney-vs-universal-with-kids-2026 | published | height/energy/interests decision post | tickets | https://planyourpark.com/blog/disney-vs-universal-with-kids-2026/ |
| epic-universe-rides-ranked-guide CTR v2 | published + distributed | live; high-impr 0-click focus | tickets | https://planyourpark.com/blog/epic-universe-rides-ranked-guide/ |
| disney-world-packing-list-kids CTR v2 | published + distributed | live; Amazon tags verified | Amazon + tickets | https://planyourpark.com/blog/disney-world-packing-list-kids/ |
| universal-orlando-height-requirements CTR v2 | published + distributed | live + MK cross-link; Epic 1-day amplify **staged** | tool + tickets + Amazon | https://planyourpark.com/blog/universal-orlando-height-requirements/ |
| epic-universe-1-day-plan | published + distributed | best CTR amplifier; BlogPosting logo **staged** | tickets + Amazon | https://planyourpark.com/blog/epic-universe-1-day-plan/ |
| epic-universe-tickets-guide | published | conversion trust | tickets + Amazon | https://planyourpark.com/blog/epic-universe-tickets-guide/ |
| best-magic-kingdom-rides-kids-under-40-inches | published + amplified | inbound + height tool **live**; more Disney footers **staged** | tickets | https://planyourpark.com/blog/best-magic-kingdom-rides-kids-under-40-inches/ |
| Full catalog product-naming QA (14 posts) | **published** | LL Multi/Single; Genie historical only | trust | all blog URLs |
| Height-filter SEO (`/rides/` + home) | **published** | `?height=` presets live; hub ItemList+**FAQ staged** | tickets via finder | https://planyourpark.com/rides/ · https://planyourpark.com/ |
| Amazon list/heading keyword wiring | **published** | packing conversion | Amazon | blog renderer + `blogAffiliates.tsx` |
| Helpful-links MK/height priority | **published** + Disney amplify staged | footers prioritize earners | tickets | `web/src/lib/blog.ts` |
| Phase 1 Buffer packs | queued | 15 posts 2026-07-22 | — | https://publish.buffer.com/ |
| Utility SEO + conversion pack (park SERP/OG + guides + height CTA + hub/deals/dining meta + short redirects incl. hs/mk/ak/ioa/**tickets/dining/height/ride-finder/disclosure** + blog earner amplify + home/rides/dining/about routes + helpful noindex 404 + deals FTC + park height chips / deals CTA / ticket disclosure + park JSON-LD + sponsored CTAs + local smoke + **ride preset expansion 12 deep links + sitemap presets + park-aware blog helpful links + sitewide Organization/WebSite JSON-LD + blog earner aliases + parks/rides/**blog/deals/dining** hub CollectionPage+ItemList+FAQ JSON-LD + BlogPosting publisher logo + epic-1-day/tickets-epic aliases + Disney/Universal helpful amplify + rides FAQ + about/contact/disclosure trust schema**) | **published** | **DEPLOYED 2026-08-05** `d6365ea` Netlify `6a735cc1` — live smoke **0 findings**; aliases 301; family titles + hub/home schema verified | tickets via parks/home/deals/rides | `ops/weekly/2026-08-05-deploy.md` |
| Buffer ideas 2026-07-24 (Epic 1-day / packing / heights / parks) | idea (review) | 4 packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| Buffer ideas 2026-07-25 (MK under-40 / Epic tickets / height=40) | idea (review) | 3 packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-07-26 (rides ranked / free things / deals / Disney guide) | idea (review) | 4 packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| Buffer ideas 2026-07-28 (Epic tickets / baby-toddler / beat crowds / character dining) | idea (review) | 4 packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-07-29 (MK park / Epic park / height=40 / parks hub) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-07-30 (IOA / USF / EPCOT / AK park pages) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-07-31 (HS / SeaWorld / LEGOLAND / rides height=40) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-08-01 (home / dining / Epic 1-day+height / park×height presets) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-08-02 (free things / beat crowds / Epic tickets / Universal heights) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-08-03 (parks hub / rides height=40 / MK under-40 / Epic 1-day+tickets) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-08-04 (deals/tickets / character dining / blog hub / free-things→height) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-08-05 (IOA/USF heights / packing kids / ride-finder trust) | idea (review) | 4 product packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| Ride preset expansion v2 + **USF filter park-name fix** + typed aliases (`/usf` `/compare` `/blog/epic-tickets` …) + blog park-aware helpful links | **awaiting_approval** (bundled w/ 08-08 landings) | local smoke PASS 2026-08-07/08; **critical USF fix** (presets/sidebar matched 0 rides before) | tickets via finder | `ops/weekly/2026-08-07-daily.md` |
| Buffer ideas 2026-08-06 (HS heights / LEGOLAND / short links / SeaWorld) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Buffer ideas 2026-08-07 (USF fixed filter / MK calm+40 / Epic tickets / compare short links) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| Static height SEO landings `/rides/for/[slug]/` (18→**22**) + **calm filter fix** (thrill≤2) | **awaiting_approval** | build **61** pages; local smoke PASS 2026-08-08/09; includes prior USF fix + preset v2 | tickets via finder | `ops/weekly/2026-08-08-daily.md` |
| Buffer ideas 2026-08-08 (height landings / MK calm / Epic heights / USF vs MK) | idea (review) | 4 product packs — not queued | tickets | https://publish.buffer.com/ |
| SEO-link amplify home/parks/blog helpful → `/rides/for/*` + 4 presets (AK40/MK48/IOA48/USF48) | **awaiting_approval** (bundled w/ ride presets) | local smoke PASS 2026-08-09; compounds landings via internal links | tickets via finder | `ops/weekly/2026-08-09-daily.md` |
| Buffer ideas 2026-08-09 (crawlable heights / Epic+MK / park chips / packing+deals) | idea (review) | 4 product packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| Height landing conversion polish (ranked related + park-aware guides + FAQ + BreadcrumbList JSON-LD) | **awaiting_approval** (bundled w/ ride presets) | local smoke PASS 2026-08-10; Epic→1-day, MK→under-40 blog, USF→heights | tickets + Amazon via guides | `ops/weekly/2026-08-10-daily.md` |
| Buffer ideas 2026-08-10 (Epic 1-day / packing+deals / MK under-40 / parks hub) | idea (review) | 4 live-safe packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| **+4× 44″ height landings** (Epic/MK/IOA/USF) + mid-list ticket CTA + park calm chips + short height aliases (`/under-40` `/rides/epic-44` …) + guides expand | **awaiting_approval** (bundled w/ ride presets) | build **65** pages / **26** landings (superseded: 67/28 on 08-21); local smoke PASS 2026-08-11 | tickets via finder + deals | `ops/weekly/2026-08-11-daily.md` |
| Buffer ideas 2026-08-11 (Epic tickets / Universal heights / packing+deals / crowds+heights) | idea (review) | 4 live-safe packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| **HS/EPCOT 44″ landings** + short aliases expand + blog hub → `/rides/for/*` | **awaiting_approval** (bundled w/ ride presets) | build **67** pages / **28** landings; local smoke PASS 2026-08-21 | tickets via finder | `ops/weekly/2026-08-21-daily.md` |
| Buffer ideas 2026-08-21 (Epic 1-day / MK under-40 / packing+deals / parks+rides) | idea (review) | 4 live-safe packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| Buffer ideas 2026-08-22 (Epic 1-day / MK under-40 / packing+deals / Universal heights) | idea (review) | 4 live-safe packs — not queued | tickets + Amazon | https://publish.buffer.com/ |
| **AK 48 + SeaWorld/LEGOLAND 44/48 landings** + short aliases | **awaiting_approval** (bundled w/ ride presets) | build **72** pages / **33** landings; local smoke PASS 2026-08-22 | tickets via finder | `ops/weekly/2026-08-22-daily.md` |
| Buffer ideas 2026-08-23 (Epic 1-day / MK under-40 / packing+deals) | idea (review) | 3 live-safe packs — not queued; 4th Ideas limit | tickets + Amazon | https://publish.buffer.com/ |
| **Park calm-under-40 landings (8)** + calm short aliases + park-chip SEO hrefs | **awaiting_approval** (bundled w/ ride presets) | build **80** pages / **41** landings; local smoke PASS 2026-08-23 | tickets via finder | `ops/weekly/2026-08-23-daily.md` |
| **Park-all landings (9)** + short aliases + park All heights SEO hrefs | **awaiting_approval** (bundled w/ ride presets) | build **89** pages / **50** landings (superseded: 95/56 on 08-26); local smoke PASS 2026-08-25 | tickets via finder | `ops/weekly/2026-08-25-daily.md` |
| **Multi-resort landings (6)** Disney World + Universal Orlando under-40/48/all + home/parks/blog amplify | **awaiting_approval** (bundled w/ ride presets) | build **95** pages / **56** landings; local smoke PASS 2026-08-26 | tickets via finder | `ops/weekly/2026-08-26-daily.md` |
| **Multi-resort matrix completion (4)** Disney World + Universal Orlando 44″/calm-under-40 + rides-hub amplify | **awaiting_approval** (bundled w/ ride presets) | build **99** pages / **60** landings (superseded: 101/62 on 08-29); local smoke PASS 2026-08-28 | tickets via finder | `ops/weekly/2026-08-28-daily.md` |
| **Multi-resort 52″ + blog helpful amplify** Disney/Universal near-full access + earner footers → multi-resort SEO | **awaiting_approval** (bundled w/ ride presets) | build **101** pages / **62** landings (superseded: 108/69 on 08-30); local smoke PASS 2026-08-29 | tickets via finder | `ops/weekly/2026-08-29-daily.md` |
| **Park-level 52″ landings (7)** MK/EPCOT/HS/AK/USF/IOA/Epic + park chips 52″+ + rides hub amplify | **awaiting_approval** (bundled w/ ride presets) | build **108** pages / **69** landings (superseded: 110/71 on 08-31); local smoke PASS 2026-08-30 | tickets via finder | `ops/weekly/2026-08-30-daily.md` |
| **SeaWorld + LEGOLAND 52″ landings (2)** + short aliases + rides hub amplify + smoke park-52 key overwrite fix | **awaiting_approval** (bundled w/ ride presets) | build **110** pages / **71** landings; local smoke PASS 2026-08-31; **all 9 parks** have 52″ SEO | tickets via finder | `ops/weekly/2026-08-31-daily.md` |
| Buffer offline packs 2026-08-26 + 2026-08-29 + 2026-08-30 + 2026-08-31 | idea (offline) | Ideas board full — drafts in repo | tickets + Amazon | `ops/buffer/ideas-offline-2026-08-26.md` · `ops/buffer/ideas-offline-2026-08-29.md` · `ops/buffer/ideas-offline-2026-08-30.md` · `ops/buffer/ideas-offline-2026-08-31.md` |
| Post-deploy smoke script (+ `--local-out`) | tool ready | local PASS; live PASS post utility deploy | — | `scripts/post_deploy_smoke.py` |
| animal-kingdom-with-kids-rides-by-height | **drafting → qa2 done (Sanity draft)** | GSC 62 impr/0 clicks pos 31 (AK cluster) | tickets + Amazon | `drafts.blogPost-animal-kingdom-with-kids-rides-by-height` · `ops/drafts/animal-kingdom-with-kids/` |
| epcot-with-kids-rides-by-height | **drafting → qa2 done (Sanity draft)** | GSC 52 impr/0 clicks pos 39.9 (EPCOT kid cluster, 28d to 10-24) | tickets + Amazon | `drafts.blogPost-epcot-with-kids-rides-by-height` · `ops/drafts/epcot-with-kids/` · social `ops/buffer/epcot-with-kids-2026-10/` |
| legoland-florida-rides-by-height | **qa2 done (Sanity draft, no hero)** | GSC LEGOLAND cluster 123 impr/0 clicks pos 42.2 (28d to 11-07) | tickets (UT LEGOLAND) | `drafts.blogPost-legoland-florida-rides-by-height` · `ops/drafts/legoland-florida-with-kids/` · social `ops/buffer/legoland-florida-rides-by-height-2026-11/` |
| disney-world-rides-for-toddlers-and-preschoolers | **qa2 done (Sanity draft, hero set, images done)** | Toddler/preschooler + "rides at each Disney park" cluster ~97 impr/90d, 0 clicks, pos ~30-70 (GSC 08-17→11-14); best query "animal kingdom rides for toddlers" 47 impr pos 68 | tickets (/deals/) + Amazon | `drafts.blogPost-disney-world-rides-for-toddlers-and-preschoolers` · `ops/drafts/disney-rides-toddlers-preschoolers/` · social `ops/buffer/disney-world-rides-for-toddlers-and-preschoolers-2026-11/` |
| orlando-theme-parks-list-families (brief) | brief | GSC 319 impr/0 clicks pos 28 (cannibalization risk with /parks/) | tickets | `ops/drafts/briefs-2026-10-16/02-orlando-theme-parks-list-for-families.md` |
| magic-kingdom-with-kids-all-ages (brief) | brief | GSC 45 impr/0 clicks pos 38 | tickets + Amazon | `ops/drafts/briefs-2026-10-16/03-magic-kingdom-with-kids-all-ages.md` |
| Itinerary builder | brief/spec | parked until CTR data | tickets | `ops/specs/itinerary-builder.md` |

## Dual QA checklist (every draft)
- [x] Family-with-kids angle clear
- [x] Heights/policies not newly asserted without sources
- [x] Affiliate CTAs + disclosure on parks hub
- [x] Internal links to rides/parks tools
- [ ] Hero refresh (not in this batch)
- [x] Meta title/description CTR-oriented
- [x] No contradictory family lore
- [x] Second QA pass
- [x] Content integrity clean (14/14, 2026-08-06)
- [x] Live HTML verify after deploy / full QA (2026-08-06 production blog clean; utility pack live smoke 0; **ride preset v2 + USF fix + height landings + SEO-link amplify local smoke PASS 2026-08-09** — awaiting deploy)
- [x] Deals commercial disclosure staged (2026-07-28)
- [x] Park page height chips + ticket disclosure staged (2026-07-29)
- [x] Park JSON-LD + sponsored ticket CTAs staged (2026-07-30)
- [x] Extra short aliases hs/mk/ak/ioa staged (2026-07-31)
- [x] Ride preset expansion + sitemap presets + park-aware helpful links staged (2026-08-01)
- [x] Sitewide Organization/WebSite JSON-LD + blog earner aliases staged (2026-08-02)
- [x] Parks/rides hub CollectionPage+ItemList+FAQ JSON-LD + BlogPosting publisher logo staged (2026-08-03)
- [x] Blog/deals/dining hub schema+FAQ + tickets/dining aliases + Disney/Universal helpful amplify + deals sponsored CTAs staged (2026-08-04)
- [x] Rides FAQ + about/contact/disclosure trust schema + height/ride-finder/packing-list/disclosure aliases staged (2026-08-05)
- [x] Ride preset expansion v2 (HS/SeaWorld/LEGOLAND/EPCOT48/MK-calm) + blog aliases + SeaWorld guides staged (2026-08-06)
- [x] USF filter park-name fix + FiltersContext aliases + home USF card + typed aliases + smoke needles staged (2026-08-07)
- [x] Static `/rides/for/[slug]/` SEO landings (18) + calm filter thrill≤2 fix + sitemap/smoke staged (2026-08-08)
- [x] Content integrity reconfirmed 14/14 (2026-08-08); live blog QA 14/14 PASS
- [x] SEO-link amplify home/parks/blog → `/rides/for/*` + 4 presets (22 landings, 61 pages) + smoke needles staged (2026-08-09)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-09)
- [x] Height landing conversion polish — ranked related + park-aware guides + expanded FAQ + BreadcrumbList JSON-LD + smoke needles (2026-08-10)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-10); local smoke 0 on 61 pages
- [x] +4× 44″ landings (Epic/MK/IOA/USF) + mid-list ticket CTA + park calm chips + short height aliases + guides expand (2026-08-11)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-11); local smoke 0 on 65 pages / 26 landings
- [x] HS/EPCOT 44″ landings + short aliases expand + blog hub amplify (2026-08-21)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-21); local smoke 0 on 67 pages / 28 landings
- [x] AK 48 + SeaWorld/LEGOLAND 44/48 landings + short aliases (2026-08-22)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-22); local smoke 0 on 72 pages / 33 landings
- [x] Park calm-under-40 landings (8) + calm short aliases + park-chip smoke (2026-08-23)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-23); local smoke 0 on 80 pages / 41 landings
- [x] Park-all landings (9) + short aliases + park All heights SEO hrefs (2026-08-25)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-25); local smoke 0 on 89 pages / 50 landings
- [x] Multi-resort Disney World + Universal Orlando landings (6) + home/parks/blog amplify + short aliases (2026-08-26)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-26); local smoke 0 on 95 pages / 56 landings
- [x] Disney World + Universal Orlando 44″ and calm-under-40 landings + aliases + rides-hub links (2026-08-28)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-28); local smoke 0 on 99 pages / 60 landings
- [x] Multi-resort 52″ landings + blog helpful amplify to multi-resort SEO + home/parks/rides hub links (2026-08-29)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-29); local smoke 0 on 101 pages / 62 landings
- [x] Park-level 52″ landings (7) + park chips 52″+ + rides hub amplify + short aliases (2026-08-30)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-30); local smoke 0 on 108 pages / 69 landings
- [x] SeaWorld + LEGOLAND 52″ landings (2) + short aliases + rides hub amplify + smoke park-52 overwrite fix (2026-08-31)
- [x] Content integrity + live blog QA reconfirmed 14/14 (2026-08-31); local smoke 0 on 110 pages / 71 landings
