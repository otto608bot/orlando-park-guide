# Ride image audit — 30 Nov 2026

Sitewide crawl of the 114 sitemap URLs (plus /links/ and /affiliate-disclosure/), live vs the PR 87 preview.

## What was broken

This was a pre-existing live issue, not introduced by PR 85, 86, or 87. Live and the PR 87 preview failed the same 27 ride-card images.

Root cause: ride cards always requested `/images/rides/{slug}.jpg` whenever a ride had a slug, even when that file did not exist. There was no `onerror` fallback, so the browser showed a broken image. No ride documents in Sanity have an image asset (0 of 146), so every card depends on those self-hosted files.

No third-party hotlinks were in use. The only image hosts on the live site were planyourpark.com and cdn.sanity.io. All 33 Sanity CDN URLs (blog heroes and related-post thumbnails) returned 200. Park hero photos, the logo, favicons, and og:images all loaded. `/logo.png` and `/universal-studios-florida.jpeg` 404 if requested directly, but no current page references them (the header uses `/logo-full.png`; Universal Studios uses `/Universal-Studios.jpeg`).

### 27 missing ride-card files (same on live and preview)

| Park | Missing | Rides with a file already |
| --- | ---: | ---: |
| LEGOLAND Florida | 16 | 12 of 28 |
| SeaWorld Orlando | 5 | 8 of 13 |
| Universal Studios Florida | 3 | 11 of 14 |
| Islands of Adventure | 2 | 16 of 18 |
| EPCOT | 1 | 14 of 15 |
| Magic Kingdom, Hollywood Studios, Animal Kingdom, Epic Universe | 0 | all present |

Missing slugs:

- LEGOLAND: ll-aquazone-wave-racers, ll-battle-of-bricksburg, ll-coast-guard-academy, ll-duplo-tractor, ll-galacticoaster, ll-grand-carousel, ll-great-lego-race, ll-kid-power-towers, ll-masters-of-flight, ll-mias-riding-adventure, ll-pirate-river-quest, ll-rescue-academy, ll-royal-joust, ll-safari-trek, ll-technicycle, ll-unikitty-disco-drop
- SeaWorld: sw-elmo-choo-choo, sw-expedition-odyssey, sw-grover-box-car, sw-ice-breaker, sw-penguin-trek
- Universal Studios: usf-kang-kodos, usf-trolls, usf-villain-con
- Islands of Adventure: ioa-caro-seuss-el, ioa-hippogriff
- EPCOT: epcot-journey-of-water

These 27 also appeared on /rides/ and the height-filter pages, because those views use the same card/table components.

## What we changed (repo only; no Sanity drafts)

- Added 27 original, self-hosted 800×600 JPEGs under `web/public/images/rides/`. They are photo-like illustrations of the ride type (coaster, boat ride, carousel, and so on) with original scenery and original people only — no official park photography, no copyrighted characters, logos, or ride signage.
- Shared `getRideImageSrc` now returns a URL only when the file is in the known list (or a Sanity CDN / self-hosted asset URL). Otherwise the UI shows a tidy placeholder and does not request a 404.
- `RidePhoto` adds an `onerror` fallback so a future missing file still does not show a broken image.
- After adding or removing files in `web/public/images/rides`, run `node web/scripts/generate-ride-image-manifest.mjs`.

No Sanity publishes or drafts. Existing ride photos already in the repo were left as they are.
