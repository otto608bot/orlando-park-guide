# Height + status check: post vs official vs Sanity (2026-12-21)

Official = Universal Orlando Ride Height Requirements page + Park Hours (Temporary Closures) page + individual ride pages, saved in `official/` (accessed 2026-12-21).
Sanity = published production ride docs for `park == "Universal Studios Florida"`, field `heightRequirement` (the ride finder reads `heightRequirement`; `height` is unset). `0` = no minimum height.

| Ride (official name) | Official height | Official status | Sanity `_id` | Sanity name | Sanity `heightRequirement` | Sanity `isClosed` | Result |
|---|---:|---|---|---|---:|---|---|
| Illumination's Villain-Con Minion Blast | 0 (no hand-held infants) | open | `ride-usf-villain-con-minion-blast` | Illumination's Villain-Con Minion Blast | 0 | None | OK (`thrillLevel` unset) |
| Kang & Kodos' Twirl 'n' Hurl | 0 | open | `ride-usf-kang-kodos-twirl-n-hurl` | Kang & Kodos' Twirl 'n' Hurl | 0 | None | OK |
| Hogwarts Express: King's Cross Station | 0 (Park-to-Park required) | open | `r5PBb5Nahg2bY9oktfqUyn` | Hogwarts Express (King's Cross) | 0 | None | OK (minor display-name shorthand) |
| E.T. Adventure | 34 | open | `UzjbPEJ4gI65TQn8dT7HDt` | E.T. Adventure | 34 | None | OK |
| Trolls Trollercoaster | 36 | open | `ride-usf-trolls-trollercoaster` | Trolls Trollercoaster | 36 | None | OK (`thrillLevel` unset) |
| Despicable Me Minion Mayhem | 40 (stationary seat <40") | open | `r5PBb5Nahg2bY9oktfqUWY` | Despicable Me Minion Mayhem | 40 | None | OK |
| TRANSFORMERS: The Ride-3D | 40 | open | `r5PBb5Nahg2bY9oktfqVoI` | TRANSFORMERS: The Ride-3D | 40 | None | OK |
| The Simpsons Ride | 40 | open | `UzjbPEJ4gI65TQn8dT7I4d` | The Simpsons Ride | 40 | None | OK |
| Race Through New York Starring Jimmy Fallon | 40 | open | `r5PBb5Nahg2bY9oktfqVFP` | Race Through New York | 40 | None | OK (shortened display name) |
| Harry Potter and the Escape from Gringotts | 42 | open | `r5PBb5Nahg2bY9oktfqUs9` | Harry Potter: Escape from Gringotts | 42 | None | OK (shortened display name) |
| MEN IN BLACK Alien Attack | 42 | open | `q5bQv6QFqWcAZeLNaYa93Q` | MEN IN BLACK Alien Attack | 42 | None | OK |
| Revenge of the Mummy | 48 | open | `UzjbPEJ4gI65TQn8dT7Hxb` | Revenge of the Mummy | 48 | None | OK |
| Hollywood Rip Ride Rockit | — | permanently closed | `q5bQv6QFqWcAZeLNaYa8qq` | Hollywood Rip Ride Rockit | 51 | **True** | OK (already flagged `isClosed: true`) |
| Fast & Furious – Supercharged | — | permanently closed | `q5bQv6QFqWcAZeLNaYa8Up` | Fast & Furious | 40 | **True** | OK (already flagged `isClosed: true`) |

## Result
- **`heightRequirement` mismatches: 0** (12/12 operating rides match Universal Orlando's official height minimums).
- **Closure (`isClosed`) mismatches: 0** (both permanently closed rides — Hollywood Rip Ride Rockit and Fast & Furious – Supercharged — are already marked `isClosed: true` in Sanity with detailed `closureNote` explanations).
- **Non-blocking metadata notes:** `ride-usf-trolls-trollercoaster` and `ride-usf-villain-con-minion-blast` have `thrillLevel: null`; three rides use slightly shortened display names (`Race Through New York`, `Harry Potter: Escape from Gringotts`, `Hogwarts Express (King's Cross)`). No factual height or closure errors exist, so **no Sanity ride-doc patch drafts were required**.
