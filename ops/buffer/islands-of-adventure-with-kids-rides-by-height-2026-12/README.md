# Image specs + prompts: Islands of Adventure with Kids: Rides by Height, Best Picks, and a Simple Plan (2026)
Slug: `islands-of-adventure-with-kids-rides-by-height` · Pack written 2026-12-07 · Status: **real photos swapped in 2026-12-09 (see CREDITS.md); earlier generated art from 2026-12-07 was replaced** (new, original art made for this post by the parent bot and reviewed: no text, logos or characters). Hero set on the Sanity draft as asset `image-f1e3ce7ff5f67d74c41ba3075d9cc34978601eb0-1376x768-jpg`.
All art must be **new and original for this post**: never reused or cropped from another post's art (Bennett, Nov 2). Follow `ops/hero-image-style.md`.

## Exact target files (worktree `/workspace/pyp-wt-2026-12-07`)
| Use | Generate at | Final file (exact path) | Final size |
|---|---|---|---|
| Blog hero (`heroImage` on `drafts.blogPost-islands-of-adventure-with-kids-rides-by-height`) | 16:9 | `ops/buffer/islands-of-adventure-with-kids-rides-by-height-2026-12/images/hero-1376x768.jpg` | **1376×768 JPG, q85–90** (resize from 16:9; ~1.79:1, slight center crop) |
| Instagram (+ FB if an image post is used) | 1:1 | `ops/buffer/islands-of-adventure-with-kids-rides-by-height-2026-12/images/instagram-1x1.jpg` | **1080×1080 JPG** |
| Pinterest pin | 9:16, then center-crop to 2:3 | `ops/buffer/islands-of-adventure-with-kids-rides-by-height-2026-12/images/pin-1000x1500.jpg` | **1000×1500 JPG** (don't commit the uncropped 9:16) |
Delete `images/.gitkeep` once the files are in.

## Rules for every image (ops/hero-image-style.md + Bennett's rules)
- Photorealistic travel-photo look with AI-illustrated polish. Not flat, vector or cartoon.
- **No text, signs, readable words, logos or brand marks.** No real likenesses.
- **No trademarked or costumed characters** (no Grinch, Seuss characters, Cat in the Hat, Spider-Man, Hulk, Popeye, Harry Potter, King Kong, Jurassic Park logos/branded dinosaurs).
- **No copies of trademarked landmarks:** no Hogwarts-style dark gothic castle on a cliff, no Islands of Adventure lighthouse/archway copy, no Seuss-style curvy candy-striped buildings, no Hulk-green coaster, no Universal globe with lettering. Use the ORIGINAL designs given in the prompts.
- Generic families seen from behind or in profile, faces not prominent (hero). Social images may show happy, generic kids' faces.
- Check each output at full size and at card size (~16:9 crop). Redo anything with garbled text, extra limbs, logos or a landmark that looks like a real one.

## 1) HERO — 16:9 → 1376×768 JPG. Site look: castle + globe + palms + family, adventure-island feel, light holiday touch
```
Photorealistic travel photo with a polished illustrated look, warm golden-hour light, vivid saturated colors.
A generic family of four (two parents, a small child holding a parent's hand and an older grade-school child, seen from behind, faces not visible) walking along a warm stone bridge over a calm turquoise lagoon toward a lush island theme-park scene.
Center of frame: a large ORIGINAL open bronze ring-globe sculpture (interlocking rings, no lettering, no continents text) on a round stone plinth at the end of the bridge, catching the sunlight.
Upper/middle frame across the lagoon: an ORIGINAL fairytale castle in warm cream sandstone with coral and teal turret roofs on a gentle green hill (not any known castle, not gothic, not dark), a jungle-covered rocky island with a small waterfall, and a few distant colorful roller-coaster track curves weaving between tall palms.
A few red-and-gold holiday garlands and warm string lights on the bridge lamp posts for a subtle Christmas-season feel; pink and purple flower beds along the path.
Sky: peach and soft orange sunset glow with light clouds, horizon in the upper third, family in the lower third, globe as the clean focal point near center so a 16:9 card crop keeps it.
Wide establishing shot, 16:9. No text, no signs, no logos, no brand marks, no cartoon characters, no costumed characters, no dinosaurs, no readable words anywhere.
```
**Alt text (final, matches the real photo; set on the Sanity draft):** Hogwarts castle at Universal Islands of Adventure rises on its rocky cliff, with tall grey stone towers and pointed spires under a clear blue sky, an old-fashioned lamp post and evergreen trees in the foreground.

## 2) SOCIAL — Instagram/Facebook 1:1 → 1080×1080 JPG. Fun, dynamic: the big splash on a raft ride
```
Photorealistic close-up travel photo with a polished illustrated look, bright midday sun, extra-vivid saturated colors, fast shutter freezing water droplets.
Two delighted kids (generic children, not real people) and a parent in a round bright-yellow river raft, all laughing with mouths open as a big wave of sparkling water splashes over the side; one kid has both arms thrown up, the other wears a clear rain poncho with the hood half off.
Background: tropical greenery, tall palm trees, rocky waterfall edges and a deep blue sky with soft white clouds.
Square 1:1 composition, the kids' faces and raised arms in the upper-center, safe margins on all sides.
No text, no signs, no logos, no brand marks, no cartoon characters, no costumed characters, no readable words.
```
**Alt text (final, matches the real photo):** A log flume boat splashes down the final drop of Dudley Do-Right's Ripsaw Falls at Islands of Adventure, throwing up white water among orange rock mounds, with the colorful teal and purple ride building behind.

## 3) SOCIAL — Pinterest pin, 9:16 → center-crop to 1000×1500 JPG. A gentle kid ride in motion
```
Photorealistic travel photo with a polished illustrated look, warm late-afternoon golden light, extra-vivid saturated colors, vertical 9:16 composition.
A young child (generic, not a real person) grinning with arms out wide, riding beside a smiling parent in a two-seat suspended glider ride hanging from an overhead track, with wide ORIGINAL canvas wings painted sunset orange and teal (a simple kite-like glider, not an animal or dinosaur shape), gliding over a lush tropical jungle.
Below: palm tops, ferns, a winding blue river and a bronze ring-globe sculpture far in the distance; an ORIGINAL small sandstone tower with a coral roof on the horizon. Gentle motion blur in the foliage.
Keep the child and glider in the center two-thirds so a 2:3 center-crop loses nothing important; leave the top 15% as calm blue sky with soft clouds.
No text, no signs, no logos, no brand marks, no cartoon characters, no costumed characters, no dinosaurs, no readable words.
```
**Alt text (final, matches the real photo):** The tall, colorful Seuss Landing entrance sign at Islands of Adventure, with big white "Seuss Landing" lettering on a striped, whimsical stacked base against a bright blue sky.

## After generating (phase 2: parent resumes the executor)
1. Save the three files at the exact paths above (hero resized to 1376×768 JPG).
2. Upload the hero to Sanity as an image asset and set `heroImage` (+ `alt`) on `drafts.blogPost-islands-of-adventure-with-kids-rides-by-height` **only**. Never publish. (`save_draft.py` keeps an existing hero if the body is re-saved.)
3. Update alt text in `social-pack.md` to match the actual images, commit, push once, open the PR (never merge), get the Netlify deploy preview URL.

## Phase 2 log (2026-12-07)
- Sources: hero 1280×720 → resized to 1376×774, center-cropped to 1376×768; IG 1024×1024 → 1080×1080; pin 720×1280 → center-cropped to 720×1080 (2:3) → 1000×1500. All JPG q88. Uncropped 9:16 not committed.
- Hero uploaded and set on `drafts.blogPost-islands-of-adventure-with-kids-rides-by-height` only (`ops/drafts/islands-of-adventure-with-kids/set_hero.py`, output in `set-hero-output.txt`). Nothing published.

## Real-photo swap (2026-12-09)
- Bennett asked for real photos scraped from the web instead of generated art. All three files were replaced with real Wikimedia Commons photos of Islands of Adventure, cropped to the same sizes and filenames. Credits: `CREDITS.md`.
- The prompts and rules above about avoiding real landmarks applied to generated art only; they do not apply to these real photos.
