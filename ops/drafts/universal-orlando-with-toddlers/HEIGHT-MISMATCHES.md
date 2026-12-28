# Height + status check: post vs official vs Sanity (2026-12-28)

Official = Universal Orlando ride height requirements page (`uo-heights.txt`), rider safety guide (`uo-rider-safety.txt`), park hours / temporary closures page (`uo-park-hours.txt`), and individual ride pages, all saved in `official/` (accessed 2026-12-28).
Sanity = published production ride docs (`sanity-rides-universal-snapshot-2026-12-28.json`), field `heightRequirement` (0 = no minimum).

| Park | Ride (official name) | Official height | Official status (2026-12-28) | Sanity slug | Sanity ID | Sanity heightRequirement | Sanity isClosed | Result |
|---|---|---:|---|---|---|---:|---|---|
| USF | Kang & Kodos' Twirl 'n' Hurl | 0 | open (no hand-held infants) | `usf-kang-kodos` | `ride-usf-kang-kodos-twirl-n-hurl` | 0 | null | OK |
| USF | Illumination's Villain-Con Minion Blast | 0 | open (no hand-held infants) | `usf-villain-con` | `ride-usf-villain-con-minion-blast` | 0 | null | OK |
| USF | Hogwarts Express (King's Cross Station) | 0 | open (Park-to-Park required) | `usf-hogwarts-express` | `r5PBb5Nahg2bY9oktfqUyn` | 0 | null | OK |
| USF | E.T. Adventure | 34 | open | `usf-et` | `UzjbPEJ4gI65TQn8dT7HDt` | 34 | null | OK |
| USF | Trolls Trollercoaster | 36 | open | `usf-trolls` | `ride-usf-trolls-trollercoaster` | 36 | null | OK |
| USF | Despicable Me Minion Mayhem | 40 | open (stationary seat under 40") | `usf-minion` | `r5PBb5Nahg2bY9oktfqUWY` | 40 | null | OK |
| IOA | Caro-Seuss-el | 0 | open (infants in chariot only) | `ioa-caro-seuss-el` | `ride-ioa-caro-seuss-el` | 0 | null | OK |
| IOA | One Fish, Two Fish, Red Fish, Blue Fish | 0 | open | `ioa-one-fish` | `q5bQv6QFqWcAZeLNaYaWHu` | 0 | null | OK (short name in Sanity: `One Fish, Two Fish`) |
| IOA | Storm Force Accelatron | 0 | open (no hand-held infants) | `ioa-storm` | `UzjbPEJ4gI65TQn8dT7xaR` | 0 | null | OK |
| IOA | Hogwarts Express (Hogsmeade Station) | 0 | open (Park-to-Park required) | `ioa-hogwarts-express` | `q5bQv6QFqWcAZeLNaYaUJF` | 0 | null | OK |
| IOA | The Cat in the Hat | 36 | open | `ioa-cat-hat` | `q5bQv6QFqWcAZeLNaYaBXX` | 36 | null | OK |
| IOA | The High in the Sky Seuss Trolley Train Ride! | 36 | open | `ioa-seuss-trolley` | `q5bQv6QFqWcAZeLNaYaTqw` | 36 | null | OK (short name in Sanity: `The High in the Sky Seuss Trolley`) |
| IOA | Flight of the Hippogriff | 36 | open | `ioa-hippogriff` | `ride-ioa-flight-of-the-hippogriff` | 36 | null | OK |
| IOA | Skull Island: Reign of Kong | 36 | open | `ioa-kong` | `UzjbPEJ4gI65TQn8dT7xH6` | 36 | null | OK |
| IOA | Pteranodon Flyers | 36 | open (36–56" with companion >56") | `ioa-pteranodon` | `r5PBb5Nahg2bY9oktfr4DO` | 36 | null | OK |
| IOA | Jurassic Park River Adventure | 42 | closed (reopening Jan 27, 2027) | `ioa-jurassic-river` | `UzjbPEJ4gI65TQn8dT7iky` | 42 | true | OK |
| IOA | Popeye & Bluto's Bilge-Rat Barges | 42 | open today; **closes Jan 15 – Feb 15, 2027** | `ioa-popeye` | `r5PBb5Nahg2bY9oktfr2V4` | 42 | null | **Upcoming closure — draft patch staged** |
| IOA | Dudley Do-Right's Ripsaw Falls | 44 | open today; closes Feb 17 – Feb 21, 2027 | `ioa-dudley` | `r5PBb5Nahg2bY9oktfqeXs` | 44 | null | OK today (future closure Feb 17–21) |
| Epic | Constellation Carousel | 0 | open (no hand-held infants) | `eu-constellation` | `UzjbPEJ4gI65TQn8dVaSlm` | 0 | null | OK |
| Epic | Fyre Drill | 0 | open today; closes Jan 25 – Feb 4, 2027 | `eu-fyre-drill` | `q5bQv6QFqWcAZeLNadCxqZ` | 0 | null | OK today (future closure Jan 25–Feb 4) |
| Epic | Yoshi's Adventure | 34 | open | `eu-yoshi` | `r5PBb5Nahg2bY9oktiHnwC` | 34 | null | OK |

Sanity has 43 published Universal Orlando ride docs total (14 USF, 18 IOA, 11 Epic Universe); the 21 rides above cover all toddler/preschooler rides (under 40" + Minion Mayhem stationary) and all winter-closure rides referenced in the post.

## Summary
- **heightRequirement mismatches: 0** (21/21 match Universal's official pages).
- **Status (`isClosed`) mismatches today (2026-12-28): 0.** Jurassic Park River Adventure (`UzjbPEJ4gI65TQn8dT7iky`) is already `isClosed: true` with a reopening note for Jan 27, 2027.
- **Upcoming winter closures to schedule:**
  - **Popeye & Bluto's Bilge-Rat Barges (`r5PBb5Nahg2bY9oktfr2V4`):** scheduled closure **January 15 – February 15, 2027** (note: earlier backlog entry listed Jan 9; official park hours page on 2026-12-28 lists **Jan 15 – Feb 15, 2027**).
  - **Fyre Drill (`q5bQv6QFqWcAZeLNadCxqZ`):** scheduled closure **January 25 – February 4, 2027** (already tracked in backlog).
  - **Dudley Do-Right's Ripsaw Falls (`r5PBb5Nahg2bY9oktfqeXs`):** scheduled closure **February 17 – February 21, 2027** (updated from earlier Jan 4–8 listing on official park hours page 2026-12-28).

## Proposed Sanity `drafts.*` patch (staged as draft only — NOT published)
- **Draft ID:** `drafts.r5PBb5Nahg2bY9oktfr2V4` (`ioa-popeye`, Popeye & Bluto's Bilge-Rat Barges)
- **Changes vs published doc `r5PBb5Nahg2bY9oktfr2V4`:**
  - `isClosed`: `null` → `true`
  - `closureNote`: `"Temporarily closed for scheduled maintenance January 15 – February 15, 2027 (official Universal Orlando park hours page, checked Dec 28, 2026). Revert isClosed when it reopens after February 15, 2027."`
  - All other fields (`heightRequirement: 42`, `name`, `park`, `slug`, `accessibility`, `description`, `rideDuration`, `rideType`, `thrillLevel`) copied verbatim. Published doc untouched.
- **When to publish / revert:** Publish `drafts.r5PBb5Nahg2bY9oktfr2V4` on **January 15, 2027** when the closure starts. **Revert `isClosed` to `false` (or remove `isClosed`/`closureNote`) when the ride reopens after February 15, 2027.**
- **Backup & revert script:** `ride-fix-2026-12-28/backup-r5PBb5Nahg2bY9oktfr2V4.json`, `ride-fix-2026-12-28/draft-r5PBb5Nahg2bY9oktfr2V4.json`, `ride-fix-2026-12-28/revert.py` (deletes only the draft).
