# Height + status check: post vs official vs Sanity (2026-12-07)

Official = Universal ride height page + ride pages + park hours page, saved in `official/` (accessed 2026-12-07). Sanity = published production ride docs (`heightRequirement`, `isClosed`). 0 = no minimum.

| Ride | Official height | Official status | Sanity slug | Sanity heightRequirement | Sanity isClosed | Result |
|---|---:|---|---|---:|---|---|
| Caro-Seuss-el | 0 | open | `ioa-caro-seuss-el` | 0 | None | OK |
| One Fish, Two Fish, Red Fish, Blue Fish | 0 | open | `ioa-one-fish` | 0 | None | OK |
| Storm Force Accelatron | 0 | open | `ioa-storm` | 0 | None | OK |
| Hogwarts Express (Hogsmeade Station) | 0 | open | `ioa-hogwarts-express` | 0 | None | OK |
| The Cat in the Hat | 36 | open | `ioa-cat-hat` | 36 | None | OK |
| The High in the Sky Seuss Trolley Train Ride! | 36 | open | `ioa-seuss-trolley` | 36 | None | OK |
| Flight of the Hippogriff | 36 | open | `ioa-hippogriff` | 36 | None | OK |
| Skull Island: Reign of Kong | 36 | open | `ioa-kong` | 36 | None | OK |
| Pteranodon Flyers | 36 | open | `ioa-pteranodon` | 36 | None | OK |
| The Amazing Adventures of Spider-Man | 40 | open | `ioa-spiderman` | 40 | None | OK |
| Popeye & Bluto's Bilge-Rat Barges | 42 | open (closes Jan 9-Feb 2, 2027) | `ioa-popeye` | 42 | None | OK |
| Jurassic Park River Adventure | 42 | closed (reopening Jan 27, 2027) | `ioa-jurassic-river` | 42 | None | **STATUS** |
| Dudley Do-Right's Ripsaw Falls | 44 | open (closes Jan 4-8, 2027) | `ioa-dudley` | 44 | None | OK |
| Hagrid's Magical Creatures Motorbike Adventure | 48 | open | `ioa-hagrid` | 48 | None | OK |
| Harry Potter and the Forbidden Journey | 48 | open (closes Feb 8-19, 2027) | `ioa-forbidden-journey` | 48 | None | OK |
| Jurassic World VelociCoaster | 51 | open | `ioa-velocicoaster` | 51 | None | OK |
| Doctor Doom's Fearfall | 52 | open | `ioa-doom` | 52 | None | OK |
| The Incredible Hulk Coaster | 54 | open | `ioa-hulk` | 54 | None | OK |

## 1 row(s) need attention

- Jurassic Park River Adventure: **STATUS**

## Action taken
- Jurassic Park River Adventure: Sanity DRAFT `drafts.UzjbPEJ4gI65TQn8dT7iky` created with `isClosed: true` + `closureNote` (reopening Jan 27, 2027). Published doc untouched; backup + revert in `ride-fix-2026-12-07/`. Revert (delete draft) once it reopens.
- Future closures (Dudley Jan 4-8, Popeye Jan 9-Feb 2, Forbidden Journey Feb 8-19, 2027) are not flagged in Sanity yet; they start after this week. Suggest a reminder to flip them as each window starts.
- No heightRequirement mismatches for Islands of Adventure (18/18 match official).
