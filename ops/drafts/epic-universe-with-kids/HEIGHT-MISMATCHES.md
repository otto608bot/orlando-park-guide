# Height + status check: post vs official vs Sanity (2026-12-14)

Official = Universal ride height page + 11 ride pages + park hours page, saved in `official/` (accessed 2026-12-14). Sanity = published production ride docs, field `heightRequirement` (the `height` field is unset on all 11). 0 = no minimum.

| Ride (official name) | Official height | Official status | Sanity slug | Sanity name | Sanity heightRequirement | Sanity isClosed | Result |
|---|---:|---|---|---|---:|---|---|
| Constellation Carousel | 0 | open | `eu-constellation` | Constellation Carousel | 0 | None | OK |
| Fyre Drill | 0 | open (closes Jan 25-Feb 4, 2027) | `eu-fyre-drill` | Fyre Drill | 0 | None | OK |
| Yoshi's Adventure | 34 | open | `eu-yoshi` | Yoshi's Adventure | 34 | None | OK |
| Mario Kart: Bowser's Challenge | 40 | open | `eu-mario-kart` | Mario Kart: Bowser's Challenge | 40 | None | OK |
| Mine-Cart Madness | 40 | open | `eu-mine-cart` | Donkey Kong Mine Cart Madness | 40 | None | name differs |
| Hiccup's Wing Gliders | 40 | open | `eu-hiccup` | Hiccup's Wing Gliders | 40 | None | OK |
| Harry Potter and the Battle at the Ministry | 40 | open | `eu-battle-ministry` | Battle of the Ministry of Magic | 40 | None | name differs |
| Curse of the Werewolf | 40 | open | `eu-werewolf` | Curse of the Werewolf | 40 | None | OK |
| Stardust Racers | 48 | open | `eu-stardust` | Stardust Racers | 48 | None | OK |
| Dragon Racer's Rally | 48 | open | `eu-dragon-racers` | Dragon Racer's Rally | 48 | None | OK |
| Monsters Unchained: The Frankenstein Experiment | 48 | open | `eu-monsters` | Monsters Unchained: The Frankenstein Experiment | 48 | None | OK |

Sanity has 11 Epic Universe ride docs; the post covers all 11.

## Result
- **heightRequirement mismatches: 0** (11/11 match official).
- **Status (isClosed) mismatches: 0** today. Fyre Drill closes Jan 25 – Feb 4, 2027 (future window, not flagged in Sanity yet).
- Name differences: Mine-Cart Madness: name differs; Harry Potter and the Battle at the Ministry: name differs

## Action taken (Sanity drafts only, for review)
- `drafts.UzjbPEJ4gI65TQn8dVaTDu` (`eu-battle-ministry`): name "Battle of the Ministry of Magic" → **"Harry Potter and the Battle at the Ministry"** (Universal's official name).
- `drafts.r5PBb5Nahg2bY9oktiHnab` (`eu-mine-cart`): name "Donkey Kong Mine Cart Madness" → **"Mine-Cart Madness"** (official).
- Only `name` changed; heightRequirement and all other fields copied as-is. Published docs untouched. Backups + `revert.py` (deletes only the two drafts) in `ride-fix-2026-12-14/`.
- Not done: Fyre Drill `isClosed` flip. Its closure (Jan 25 – Feb 4, 2027) hasn't started; flip it as a draft when the window starts and revert after Feb 4, 2027.
