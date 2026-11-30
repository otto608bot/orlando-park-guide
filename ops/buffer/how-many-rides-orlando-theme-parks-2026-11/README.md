# Image specs + prompts: How Many Rides Are at Each Orlando Theme Park? 2026 Counts by Height
Slug: `how-many-rides-orlando-theme-parks` · Pack written 2026-11-30 · Status: **images generated 2026-11-30** (new, original). Pinterest pin regenerated later on 2026-11-30 during CEO review so it matches the photo-like style of the hero and Instagram images; the first pin was too cartoonish. Hero set on the Sanity draft only (asset `image-9820c977dff950557a123ce5c5c9055d0d65009e-1376x768-jpg`).
All art must be **new and original for this post**: never reused or cropped from another post's art (Bennett, Nov 2). Follow `ops/hero-image-style.md`.

## Exact target files (worktree `/workspace/pyp-wt-2026-11-30`)
| Use | Generate at | Final file (exact path) | Final size |
|---|---|---|---|
| Blog hero (`heroImage` on `drafts.blogPost-how-many-rides-orlando-theme-parks`) | 16:9 | `ops/buffer/how-many-rides-orlando-theme-parks-2026-11/images/hero-1376x768.jpg` | **1376×768 JPG, q85–90** (resize from 16:9; ~1.79:1, slight center crop) |
| Instagram (+ FB if an image post is used) | 1:1 | `ops/buffer/how-many-rides-orlando-theme-parks-2026-11/images/instagram-1x1.jpg` | **1080×1080 JPG** |
| Pinterest pin | 9:16, then center-crop to 2:3 | `ops/buffer/how-many-rides-orlando-theme-parks-2026-11/images/pin-1000x1500.jpg` | **1000×1500 JPG** (don't commit the uncropped 9:16) |
`images/.gitkeep` deleted (files are in). Sources were 1280×720 / 1024×1024 / 720×1280, so all three are slight Lanczos upscales (pin ~1.39× after the 2:3 crop).

## Rules for every image (ops/hero-image-style.md + Bennett's rules)
- Photorealistic travel-photo look with AI-illustrated polish. Not flat, vector or cartoon. Warm golden hour or bright blue sky.
- **No text, signs, readable words, numbers, logos or brand marks** (no "height stick" signs with numbers). No real likenesses.
- **No trademarked or costumed characters** (no Mickey/ears, princesses, Minions, Mario, LEGO minifigures or LEGO logo bricks, Sesame Street characters, Shamu/orcas).
- **No copies of real landmarks:** no Cinderella Castle or Hogwarts look-alike, no Spaceship Earth, no Tree of Life, no Universal globe with lettering. Use the ORIGINAL designs in the prompts.
- Hero: generic families from behind or in profile, faces not prominent. Social images may show happy, generic kids' faces.
- Check each output at full size and at card size (~16:9 crop). Redo anything with garbled text, extra limbs, logos or a landmark that looks like a real one.

## 1) HERO — 16:9 → 1376×768 JPG. Site look (castle + globe + palms + family), theme: "a park full of rides"
```
Photorealistic travel photo with a polished illustrated look, warm golden-hour light, vivid saturated colors.
A generic family of four (two parents, a preschool-age child on one parent's shoulders and a school-age child holding the other parent's hand; all seen from behind, faces not visible) standing at a stone overlook railing on a warm brick plaza, looking out over a sprawling theme-park valley full of different rides.
Across the valley, many ride types are visible at once: a colorful vintage carousel with a striped canopy, a gentle boat ride on a winding turquoise river, a looping family roller-coaster track in teal and coral weaving between palms, a spinning flying-seat ride, and a small steam train crossing a trestle bridge.
Upper-middle frame: an ORIGINAL fairytale hilltop castle in warm sandstone with terracotta and teal turret roofs (not any known castle, not gothic), and in the mid-ground an ORIGINAL open bronze armillary-sphere globe sculpture on a fountain (interlocking rings, no lettering).
Tall palm trees, pink and purple flower beds along the plaza; a subtle holiday touch: warm string lights wrapped on a few palms and red-and-gold garlands on lamp posts.
Sky: peach and soft orange sunset glow with light clouds. Horizon in the upper third, family in the lower third, the ride-filled valley and globe as the focal point near center so a 16:9 card crop keeps them.
Wide establishing shot, 16:9. No text, no signs, no numbers, no logos, no brand marks, no cartoon or costumed characters, no readable words anywhere.
```
**Alt text (final):** "A family of four seen from behind at a brick plaza railing, a child on dad's shoulders, looks out over a theme-park valley with a striped carousel, a turquoise river with boats, a looping coaster, a swing tower, a steam train on a trestle, a bronze globe fountain and a sandstone castle with teal turrets at sunset."

## 2) SOCIAL — Instagram/Facebook 1:1 → 1080×1080 JPG. Fun, close-up kids' delight on a ride
```
Photorealistic close-up travel photo with a polished illustrated look, bright late-afternoon sun, extra-vivid saturated colors, shallow depth of field.
Two delighted young kids (generic children, not real people), about 4 and 7 years old, laughing with arms thrown up as they ride side by side on an ORIGINAL hand-painted carousel animal (a whimsical teal-and-gold sea horse and a coral-pink flamingo, original designs, not any known character), a smiling parent standing beside them holding a pole.
Carousel canopy overhead with warm round bulbs glowing and a few red-and-gold holiday garlands; motion blur in the background showing other carousel animals and palm trees beyond.
Square 1:1 composition, the kids' faces and raised arms in the upper-center, safe margins on all sides.
No text, no signs, no numbers, no logos, no brand marks, no cartoon or costumed characters, no readable words.
```
**Alt text (final):** "Two laughing kids throw their arms up while riding a teal sea-horse and a pink flamingo on a carousel, as a smiling dad holds the pole beside them under glowing bulbs and red-and-gold holiday garlands."

## 3) SOCIAL — Pinterest pin, 9:16 → center-crop to 1000×1500 JPG. A ride-in-motion moment
```
Photorealistic travel photo with a polished illustrated look, bright sunny day with a deep blue sky, extra-vivid saturated colors, vertical 9:16 composition.
A small family roller-coaster train in teal and coral cresting a gentle hill on a track that curves between tall palm trees; in the front car two kids (generic children, not real people) squeal with joy, hands up, with a grinning parent behind them; slight motion blur on the track and background.
Below and behind: a winding turquoise river with a small boat ride, pink and purple flower beds, an ORIGINAL sandstone fairytale tower with a teal roof, and a bronze ring-globe sculpture in the distance.
Keep the coaster car and kids in the center two-thirds so a 2:3 center-crop loses nothing important; leave the top 15% as calm sky.
No text, no signs, no numbers, no logos, no brand marks, no cartoon or costumed characters, no readable words.
```
**Alt text (final):** "Two kids and a grinning parent ride a teal-and-coral family coaster car with hands up, passing palm trees, a turquoise river with a boat, a sandstone tower with a teal roof, and a bronze ring-globe sculpture."

## After generating (parent resumes the executor)
1. Save the three files at the exact paths above (hero resized to 1376×768; pin center-cropped to 1000×1500).
2. `cd ops/drafts/how-many-rides-orlando-theme-parks && python3 set_hero.py "<final alt text>"` (uploads the asset and patches `heroImage` on the **draft only**; never publish).
3. Write the final alt text into `social-pack.md` (IG + Pin) and here, delete `images/.gitkeep`, commit, push once, open the PR (never merge), get the Netlify deploy preview URL.
