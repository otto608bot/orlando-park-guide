# Backlog

## P0 — this sprint
- [ ] **Universal Orlando with toddlers (2026-12-28)** — Sanity draft `drafts.blogPost-universal-orlando-with-toddlers` (hero set, dual QA 64/64 PASS, integrity + draft live QA 0 findings) + Buffer pack `ops/buffer/universal-orlando-with-toddlers-2026-12/` await CEO approval — `ops/drafts/universal-orlando-with-toddlers/QA-NOTES.md`
- [ ] **Popeye & Bluto's Bilge-Rat Barges closure Jan 15 – Feb 15, 2027** — Sanity draft `drafts.r5PBb5Nahg2bY9oktfr2V4` (`isClosed: true`) staged; publish on Jan 15, 2027 and revert `isClosed` after Feb 15, 2027 (note: Dudley Do-Right's Ripsaw Falls moved to Feb 17–21, 2027 on official park hours page)
- [ ] **Epic Universe with kids (2026-12-14)** — Sanity draft `drafts.blogPost-epic-universe-with-kids-rides-by-height` + ride-name drafts (Battle at the Ministry, Mine-Cart Madness) await review; original hero/IG/pin pending (`ops/buffer/epic-universe-with-kids-rides-by-height-2026-12/README.md`) — `ops/drafts/epic-universe-with-kids/QA-NOTES.md`
- [ ] **CTR refresh: `epic-universe-rides-ranked-guide`** (1,023 impr / 0 clicks / pos 16.0, 28d to 2026-12-12) — retarget to "best rides ranked", add heights summary + link to the Epic with-kids post to avoid cannibalization
- [ ] **Fyre Drill closure Jan 25 – Feb 4, 2027** — flip `eu-fyre-drill` isClosed as a draft when it starts; revert after
- [ ] **Topic candidate: Orlando theme park tickets for families** (tickets/deals cluster 158 queries / 544 impr / 0 clicks / pos 29; family subset 17 / 44, 28d to 2026-12-12)
- [ ] **live_blog_qa vs Amazon pick boxes** — PR #85 pick-box cards now trip `overlong_amazon_anchor` (55 high on production 2026-12-14); adjust the rule or the card markup
- [x] **Deploy GA4 affiliate-click tracking** — live 2026-09-25 (`408cc2c`, Netlify `6ab67243c35a3a0008e66abc`); first event review due after 7–14 days — `ops/weekly/2026-09-25-affiliate-tracking-deploy.md`
- [x] **Parks hub mobile decision chooser + Disney vs Universal kids post** — live 2026-09-25 (`cf74148`, Netlify `6ab6f4b389ed7300089baf7a`); watch `park_decision_click` + CTR — `ops/weekly/2026-09-25-parks-mobile-disney-vs-universal-deploy.md`
- [ ] **CTR package: parks hub** (229 impr / 0 clk / pos 29.1) — title/H1/intro + height-landing + ticket links (draft→dual QA→approve)
- [ ] **CTR package: Epic tickets guide** (178 impr / 0 clk / pos 10.4) — meta/title + ticket CTA audit
- [ ] **CTR snippet: MK under-40 post** (52 impr / 0 clk / pos 7.4) — title/excerpt only if integrity green
- [x] Refresh meta/H1/intro/CTAs: Epic Universe rides ranked (titles + body integrity) — re-open if 83 impr stay 0-click after parks/tickets CTR
- [x] Refresh `/parks/` for “all parks in Orlando” intent  
- [x] CTR pass: packing list kids + Universal height requirements (titles/excerpts)  
- [x] Dual-QA content SOP dry run on Phase 1 refresh  
- [x] Post-deploy: Buffer social packs for Phase 1 URLs (ideas → **queued 2026-07-22**)  
- [x] Content integrity script (flag cliffhanger bodies before publish) — `scripts/content_integrity_check.py`  
- [x] Fix/reduce `/404` traffic — redirects deployed 2026-07-17 (`web/public/_redirects` short/alias park + epic-universe paths)  
- [x] Amplify epic-universe-1-day-plan (best CTR) — parks hub, rides-ranked guide, and tickets guide inbound links live  
- [x] **DEPLOY** Sanity integrity patches + redirects rebuild — **APPROVED 2026-07-17**  
- [x] CTR package v2 + Amazon renderer — **APPROVED + DEPLOYED 2026-07-22** (`60dc2d9`)  
- [x] **DEPLOY** Height-filter SEO + homepage CTR meta + Amazon list-body + helpful-links MK amplify + Sanity MK inbound rebuild — **APPROVED + DEPLOYED 2026-07-23** (`b23b2af`) — see `ops/weekly/2026-07-23-deploy.md`
- [x] **Re-auth Google SEO token** — restored 2026-09-11 after Sep 10 `invalid_grant`; GSC/GA4 pull OK (prior restore 2026-09-01)
- [x] **DEPLOY** Utility SEO + conversion pack 2026-07-24→08-05 — **APPROVED + DEPLOYED 2026-08-05** tip `d6365ea` Netlify `6a735cc1` — live smoke 0 findings; aliases/titles/schema verified — `ops/weekly/2026-08-05-deploy.md`
- [x] Deals page FTC disclosure (header + affiliate-disclosure link) — staged 2026-07-28
- [x] Buffer idea packs Epic tickets / baby-toddler / beat crowds / character dining — **created 2026-07-28** (review only)
- [x] Park page height chips + deals CTA + ticket disclosure — staged 2026-07-29
- [x] Post-deploy smoke script — `scripts/post_deploy_smoke.py` (2026-07-29; **`--local-out` 2026-07-30**)
- [x] Buffer product idea packs MK/Epic park + height=40 + parks hub — **created 2026-07-29** (review only)
- [x] Park JSON-LD (TouristAttraction/FAQ/Breadcrumb) + sponsored CTA compliance — staged 2026-07-30
- [x] Buffer product idea packs IOA / USF / EPCOT / AK — **created 2026-07-30** (review only)
- [x] Local smoke PASS on staged pack — 2026-07-30 / **reconfirmed through 2026-08-08** (`--local-out web/out`)
- [x] Extra short aliases hs/mk/ak/ioa + smoke coverage — staged 2026-07-31
- [x] Buffer product idea packs HS / SeaWorld / LEGOLAND / rides height=40 — **created 2026-07-31** (review only)
- [x] Ride preset expansion (12 deep links) + sitemap presets + park-aware helpful links — staged 2026-08-01
- [x] Buffer product idea packs home / dining / Epic 1-day+height / park×height share pack — **created 2026-08-01** (review only)
- [x] Sitewide Organization/WebSite JSON-LD + root family meta + blog earner aliases + home smoke gate — staged 2026-08-02
- [x] Buffer product idea packs free things / beat crowds / Epic tickets / Universal heights — **created 2026-08-02** (review only)
- [x] Parks/rides hub CollectionPage+ItemList+FAQ JSON-LD + BlogPosting publisher logo + epic-1-day/tickets-epic aliases — staged 2026-08-03
- [x] Buffer product idea packs parks hub / rides height=40 / MK under-40 / Epic 1-day+tickets — **created 2026-08-03** (review only)
- [x] Blog/deals/dining hub JSON-LD+FAQ + H1 alignment + sponsored deals CTAs + tickets/dining aliases + Disney/Universal helpful amplify — staged 2026-08-04
- [x] Buffer product idea packs deals/tickets / character dining / blog hub / free-things→height — **created 2026-08-04** (review only)
- [x] Rides hub FAQ + about/contact/disclosure trust schema + height/ride-finder/packing-list/disclosure aliases + all-park title smoke — staged 2026-08-05
- [x] Buffer product idea packs IOA/USF heights / packing kids / ride-finder trust — **created 2026-08-05** (review only)
- [x] Ride preset expansion v2 (HS/SeaWorld/LEGOLAND/EPCOT48/MK-calm) + blog aliases baby/toddler/crowds/free/rides-ranked + SeaWorld guide cards — **staged 2026-08-06** (local smoke PASS)
- [x] Buffer product idea packs HS heights / LEGOLAND / short links / SeaWorld — **created 2026-08-06** (review only)
- [x] **USF filter park-name fix** — FilterSidebar/presets/blog/home use `Universal Studios Florida`; FiltersContext aliases legacy `Universal Studios`; typed aliases `/usf` `/compare` etc. — **staged 2026-08-07** (local smoke PASS)
- [x] Buffer product idea packs USF fixed filter / MK calm+40 / Epic tickets pack / compare short links — **created 2026-08-07** (review only)
- [x] **Static height SEO landings** `/rides/for/[slug]/` (18 pages) + sitemap + hub cards — **staged 2026-08-08** (local smoke PASS)
- [x] **Calm filter fix** (thrill≤2; was 0 matches on accessibility tags) — **staged 2026-08-08**
- [x] Buffer product idea packs height landings / MK calm / Epic heights / USF vs MK — **created 2026-08-08** (review only)
- [x] **SEO-link amplify** — home/parks/blog helpful → crawlable `/rides/for/*` via `rideLinkFor`; **+4 presets** (AK under-40, MK/IOA/USF 48) — **staged 2026-08-09** (local smoke PASS, 61 pages)
- [x] Buffer product idea packs crawlable heights / Epic+MK / park chips / packing+deals — **created 2026-08-09** (review only)
- [x] **Height landing conversion polish** — ranked related presets + park-aware next-step guides (Epic 1-day / MK under-40 / Universal heights / packing / deals) + expanded FAQ + BreadcrumbList JSON-LD — **staged 2026-08-10** (local smoke PASS)
- [x] Buffer product idea packs Epic 1-day / packing+deals / MK under-40 / parks hub — **created 2026-08-10** (review only; live-safe URLs)
- [x] **+4× 44″ height landings** (Epic/MK/IOA/USF) + mid-list ticket CTA on `/rides/for/*` + park calm chips + short height aliases + guides expand — **staged 2026-08-11** (local smoke PASS, 65 pages / 26 landings)
- [x] Buffer product idea packs Epic tickets / Universal heights / packing+deals / crowds+heights — **created 2026-08-11** (review only; live-safe URLs)
- [x] **HS/EPCOT 44″ landings** + short height aliases expand + blog hub start-here → `/rides/for/*` — **staged 2026-08-21** (local smoke PASS, 67 pages / 28 landings)
- [x] Buffer product idea packs Epic 1-day / MK under-40 / packing+deals / parks+rides — **created 2026-08-21** (review only; live-safe URLs)
- [x] **AK 48 + SeaWorld/LEGOLAND 44/48 landings** + short aliases — **staged 2026-08-22** (local smoke PASS, 72 pages / 33 landings)
- [x] Buffer product idea packs Epic 1-day / MK under-40 / packing+deals / Universal heights — **created 2026-08-22** (review only; live-safe URLs)
- [x] **Park calm-under-40 landings (8)** + calm short aliases + park-chip smoke — **staged 2026-08-23** (local smoke PASS, 80 pages / 41 landings)
- [x] Buffer product idea packs Epic 1-day / MK under-40 / packing+deals — **created 2026-08-23** (review only; 4th hit Ideas limit)
- [x] **Park-all landings (9)** + short aliases + park All heights SEO hrefs — **staged 2026-08-25** (local smoke PASS, 89 pages / 50 landings)
- [x] **Multi-resort landings (6)** Disney World + Universal Orlando (under-40 / 48 / all) + home/parks/blog amplify + short aliases — **staged 2026-08-26** (local smoke PASS, 95 pages / 56 landings)
- [x] **Multi-resort matrix completion (4)** Disney World + Universal Orlando (44″ / calm-under-40) + rides-hub links + aliases — **staged 2026-08-28** (local smoke PASS, 99 pages / 60 landings)
- [x] **Multi-resort 52″ landings (2)** + blog helpful amplify → multi-resort SEO paths + home/parks/rides hub links + aliases — **staged 2026-08-29** (local smoke PASS, 101 pages / 62 landings)
- [x] **Park-level 52″ landings (7)** MK/EPCOT/HS/AK/USF/IOA/Epic + park chips 52″+ + rides hub amplify + short aliases — **staged 2026-08-30** (local smoke PASS, 108 pages / 69 landings)
- [x] **SeaWorld + LEGOLAND 52″ landings (2)** + short aliases + rides hub amplify + smoke park-52 overwrite fix — **staged 2026-08-31** (local smoke PASS, 110 pages / 71 landings)
- [ ] Buffer product idea packs 2026-08-25/26/29/30/31 — **blocked** (Ideas board limit; offline drafts in `ops/buffer/ideas-offline-2026-08-26.md` + `ops/buffer/ideas-offline-2026-08-29.md` + `ops/buffer/ideas-offline-2026-08-30.md` + `ops/buffer/ideas-offline-2026-08-31.md`)
- [x] **DEPLOY** Ride preset expansion v2 + USF filter fix + static height landings (**71**) + calm filter + SEO-link amplify + landing conversion polish + 44″ band + mid-CTA + calm chips + short height aliases + HS/EPCOT 44 + blog hub amplify + AK 48 + SeaWorld/LEGOLAND 44/48/52 + park calm-under-40 + park-all + multi-resort + park-level 52″ all parks + blog amplify — **APPROVED + DEPLOYED 2026-09-01** tip `c6868a6` Netlify `6a970db3` — live smoke 0 — `ops/weekly/2026-09-01-deploy.md`
- [ ] Queue 2026-07-28 + 2026-07-29 + 2026-07-30 + 2026-07-31 + 2026-08-01 + 2026-08-02 + 2026-08-03 + 2026-08-04 + 2026-08-05 + 2026-08-06 + 2026-08-07 + 2026-08-08 + 2026-08-09 + 2026-08-10 + 2026-08-11 + 2026-08-21 + 2026-08-22 + 2026-08-23 Buffer idea packs when ready (Ideas board at limit — prune or queue; offline 08-26/08-29/08-30/08-31 packs ready; height URLs now live)
- [x] After utility deploy: `python3 scripts/post_deploy_smoke.py --fail-on high` → **exit 0** (2026-08-05 live)
- [x] After ride-preset deploy: live smoke **exit 0** + 71 sitemap landings + sample titles 200 (2026-09-01)

## P1
- [x] Itinerary builder one-pager spec (uses ride DB + kid constraints) — `ops/specs/itinerary-builder.md`  
- [x] Height-filter SEO: shareable URLs or landing copy — **live** `/rides/` presets + **71** static `/rides/for/*` landings (**DEPLOYED 2026-09-01** `c6868a6`)
- [x] Queue Buffer posts from idea packs — 15 posts FB/IG/Pinterest queued 2026-07-22 (addToQueue)  
- [x] Affiliate inventory audit on top posts — 2026-07-20; Amazon wiring live 2026-07-22; list-body complete 2026-07-23  
- [x] Review packing-list Portable Charger Amazon gear path — list/heading processor **live** (57 tags on packing kids)  
- [ ] Apply remaining ticket/hotel programs  
- [x] Inbound internal links → epic-universe-1-day-plan from high-impr pages  
- [x] Rotate/revoke legacy Sanity token — **Rufus New deleted 2026-07-23** (kept Herman Editor); scripts env-only
- [x] Amplify MK under-40 (earning clicks) with inbound Sanity links + helpful-links routing + 3 Buffer ideas — **HTML live 2026-07-23**
- [ ] Queue MK under-40 Buffer ideas when ready (ideas created 2026-07-22 + 2026-07-23 + 2026-07-25)
- [x] Buffer idea packs for Epic 1-day / packing kids / Universal heights / parks hub — **created 2026-07-24** (review only; not queued)
- [x] Buffer idea packs MK under-40 / Epic tickets / height=40 product — **created 2026-07-25** (review only)
- [x] Buffer idea packs rides ranked / free things / deals / Disney guide — **created 2026-07-26** (review only)
- [ ] Queue 2026-07-24 + 2026-07-25 + 2026-07-26 + 2026-07-28 + 2026-07-29 + 2026-07-30 + 2026-07-31 + 2026-08-01 + 2026-08-02 + 2026-08-03 + 2026-08-04 + 2026-08-05 + 2026-08-06 + 2026-08-07 + 2026-08-08 + 2026-08-09 + 2026-08-10 + 2026-08-11 + 2026-08-21 + 2026-08-22 + 2026-08-23 Buffer idea packs when ready
- [ ] Watch CTR v2 + height SEO 14d post-deploy (ranked guide, parks, packing, home, rides)
- [x] After utility SEO deploy: watch park landing CTR (esp. Magic Kingdom, Epic Universe) + verify `/epic-universe` 301 + home/dining conversion paths + helpful 404 + park height chips + JSON-LD + short aliases + sitemap height presets + home Organization/WebSite + blog earner aliases + parks/rides/blog/deals/dining hub FAQ/ItemList + BlogPosting publisher logo + `/tickets` `/dining` + about/disclosure trust schema + `/height` `/ride-finder` — **live verify PASS 2026-08-05** (`d6365ea`); CTR watch still needs GSC re-auth; **reconfirmed live smoke 0 on 2026-08-06**
- [ ] After ride preset v2 + USF fix + height landings + SEO-link amplify + landing conversion polish + 44″ band + mid-CTA + calm chips + HS/EPCOT 44 + AK48/SW/LL + park calm-under-40 + park-all + multi-resort + park-level 52 (all 9 parks) deploy: verify HS/LEGOLAND/SeaWorld presets on `/rides/` + USF preset uses `Universal Studios Florida` + filter checkbox selects rides + new aliases 301 (`/usf` `/compare` `/under-40` `/rides/epic-44` `/rides/hs-44` `/rides/epcot-44` `/rides/epic-calm` `/rides/mk-all` `/disney-under-40` `/universal-under-40` `/rides/mk-52` `/rides/epic-52` `/rides/seaworld-52` `/rides/legoland-52` …) + sitemap includes SEO `/rides/for/*` (71) + calm filter returns rides + home/parks/blog link to SEO paths + park calm chips → `/rides/for/*-calm-under-40/` + park All heights → `/rides/for/*-all/` + park 52 chips → `/rides/for/*-52/` (incl. SW/LL) + multi-resort landings list correct parks + height landings show BreadcrumbList + mid-CTA + park-aware guides + live smoke 0

- [ ] **EPCOT with kids (2026-10-26)** — approve publish of `drafts.blogPost-epcot-with-kids-rides-by-height` + social pack `ops/buffer/epcot-with-kids-2026-10/`; ride finder flags (Soarin' Around the World closed → Across America, missing Journey of Water doc, Living with the Land closed 11-27→12-30) in `ops/drafts/epcot-with-kids/RIDE-FINDER-FLAGS.md`
- [ ] **GSC token scope regression (2026-10-26)** — `.hermes/google_seo_token.json` rewritten 09:06 CT with read-only scopes only; `scripts/seo_analytics_review.py get_credentials()` writes refreshed creds with readonly SCOPES. Re-auth with webmasters write scope + stop the script from rewriting the token

- [ ] **Universal ride-finder data (2026-11-23)** — Sanity shows Fast & Furious (Supercharged) `q5bQv6QFqWcAZeLNaYa8Up` and Hollywood Rip Ride Rockit `q5bQv6QFqWcAZeLNaYa8qq` as open (neither on Universal's height page); Jurassic Park River Adventure `UzjbPEJ4gI65TQn8dT7iky` closed until Dec 16, 2026 (isClosed null); no docs for Caro-Seuss-el / Kang & Kodos' Twirl 'n' Hurl. Details: `ops/drafts/universal-orlando-parks-with-kids/HEIGHT-MISMATCHES.md`. Drafts only after approval.
- [ ] **CTR refresh: epic-universe-rides-ranked-guide (2026-11-23)** — Epic rides cluster 409 impr / 0 clicks (28d to 2026-11-21), page 683 impr / 1 click / pos 17.9; title/meta/FAQ pass via draft+approval.

## P2
- [ ] Lead magnet PDF + light email welcome (after traffic)  
- [ ] Reddit/Quora draft engine  
- [ ] X channel  
- [ ] Expand programmatic “rides for height X at park Y” beyond current 18 presets  
- [ ] Itinerary builder v1 after height SEO live + 2w CTR data (see spec)

## Parking lot
- Media kit, sponsorships, multi-language  

- [ ] **Later (conditional): Universal Orlando character dining** (e.g., character breakfasts at Universal hotels). Keep the Disney character-dining cluster Disney-only. Only brief this if search data supports it: GSC shows impressions on Universal character-dining queries, or autocomplete/Trends shows steady demand. As of 2026-10-26, GSC (Jul 27–Oct 24) shows no Universal character dining queries. Added 2026-10-26.

- [ ] **IOA with kids post + JPRA status (2026-12-07)** — approve publish of `drafts.blogPost-islands-of-adventure-with-kids-rides-by-height` + pack `ops/buffer/islands-of-adventure-with-kids-rides-by-height-2026-12/`; ride-finder draft `drafts.UzjbPEJ4gI65TQn8dT7iky` (Jurassic Park River Adventure isClosed true, reopens Jan 27, 2027; revert after). Live `universal-orlando-parks-with-kids` still says JPRA reopens after Dec 16, 2026 and misses Dudley Jan 4–8, 2027 closure: needs a draft patch. Flip Dudley (Jan 4), Popeye (Jan 9), Forbidden Journey (Feb 8) in Sanity as each closure starts. Details: `ops/drafts/islands-of-adventure-with-kids/QA-NOTES.md`.
