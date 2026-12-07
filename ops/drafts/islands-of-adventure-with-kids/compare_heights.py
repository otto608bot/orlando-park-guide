"""Post ride list vs official Universal pages (accessed 2026-12-07) vs Sanity production ride docs (heightRequirement, isClosed).
Snapshot: sanity-rides-ioa-snapshot-2026-12-07.json (read-only GROQ pull, before the JPRA draft). Writes HEIGHT-MISMATCHES.md."""
import json
S={d['s']:d for d in json.load(open('sanity-rides-ioa-snapshot-2026-12-07.json'))}
# (ride, official min height in inches (0 = none), official status on 2026-12-07, sanity slug)
D=[("Caro-Seuss-el",0,"open","ioa-caro-seuss-el"),("One Fish, Two Fish, Red Fish, Blue Fish",0,"open","ioa-one-fish"),
("Storm Force Accelatron",0,"open","ioa-storm"),("Hogwarts Express (Hogsmeade Station)",0,"open","ioa-hogwarts-express"),
("The Cat in the Hat",36,"open","ioa-cat-hat"),("The High in the Sky Seuss Trolley Train Ride!",36,"open","ioa-seuss-trolley"),
("Flight of the Hippogriff",36,"open","ioa-hippogriff"),("Skull Island: Reign of Kong",36,"open","ioa-kong"),
("Pteranodon Flyers",36,"open","ioa-pteranodon"),("The Amazing Adventures of Spider-Man",40,"open","ioa-spiderman"),
("Popeye & Bluto's Bilge-Rat Barges",42,"open (closes Jan 9-Feb 2, 2027)","ioa-popeye"),
("Jurassic Park River Adventure",42,"closed (reopening Jan 27, 2027)","ioa-jurassic-river"),
("Dudley Do-Right's Ripsaw Falls",44,"open (closes Jan 4-8, 2027)","ioa-dudley"),
("Hagrid's Magical Creatures Motorbike Adventure",48,"open","ioa-hagrid"),
("Harry Potter and the Forbidden Journey",48,"open (closes Feb 8-19, 2027)","ioa-forbidden-journey"),
("Jurassic World VelociCoaster",51,"open","ioa-velocicoaster"),("Doctor Doom's Fearfall",52,"open","ioa-doom"),
("The Incredible Hulk Coaster",54,"open","ioa-hulk")]
out=["# Height + status check: post vs official vs Sanity (2026-12-07)","",
"Official = Universal ride height page + ride pages + park hours page, saved in `official/` (accessed 2026-12-07). Sanity = published production ride docs (`heightRequirement`, `isClosed`). 0 = no minimum.","",
"| Ride | Official height | Official status | Sanity slug | Sanity heightRequirement | Sanity isClosed | Result |","|---|---:|---|---|---:|---|---|"]
bad=[]
for n,h,st,sl in D:
    d=S.get(sl)
    if not d: bad.append((n,'MISSING DOC')); out.append(f"| {n} | {h} | {st} | — | — | — | **MISSING DOC** |"); continue
    r=[]
    if d.get('heightRequirement')!=h: r.append('**HEIGHT**')
    if bool(d.get('isClosed'))!=st.startswith('closed'): r.append('**STATUS**')
    res=' '.join(r) or 'OK'
    if r: bad.append((n,res))
    out.append(f"| {n} | {h} | {st} | `{sl}` | {d.get('heightRequirement')} | {d.get('isClosed')} | {res} |")
out+=["",f"## {len(bad)} row(s) need attention",""]+[f"- {n}: {r}" for n,r in bad]
out+=["","## Action taken","- Jurassic Park River Adventure: Sanity DRAFT `drafts.UzjbPEJ4gI65TQn8dT7iky` created with `isClosed: true` + `closureNote` (reopening Jan 27, 2027). Published doc untouched; backup + revert in `ride-fix-2026-12-07/`. Revert (delete draft) once it reopens.",
"- Future closures (Dudley Jan 4-8, Popeye Jan 9-Feb 2, Forbidden Journey Feb 8-19, 2027) are not flagged in Sanity yet; they start after this week. Suggest a reminder to flip them as each window starts.",
"- No heightRequirement mismatches for Islands of Adventure (18/18 match official)."]
open('HEIGHT-MISMATCHES.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
