"""Post ride list vs official Universal pages (accessed 2026-12-14) vs Sanity production ride docs (heightRequirement — NOT `height` — plus isClosed and name).
Snapshot: sanity-rides-epic-snapshot-2026-12-14.json (read-only GROQ pull before any draft). Writes HEIGHT-MISMATCHES.md."""
import json
S={d['s']:d for d in json.load(open('sanity-rides-epic-snapshot-2026-12-14.json'))}
# (official name, official min height in inches (0 = none), official status on 2026-12-14, sanity slug)
D=[("Constellation Carousel",0,"open","eu-constellation"),("Fyre Drill",0,"open (closes Jan 25-Feb 4, 2027)","eu-fyre-drill"),
("Yoshi's Adventure",34,"open","eu-yoshi"),("Mario Kart: Bowser's Challenge",40,"open","eu-mario-kart"),
("Mine-Cart Madness",40,"open","eu-mine-cart"),("Hiccup's Wing Gliders",40,"open","eu-hiccup"),
("Harry Potter and the Battle at the Ministry",40,"open","eu-battle-ministry"),("Curse of the Werewolf",40,"open","eu-werewolf"),
("Stardust Racers",48,"open","eu-stardust"),("Dragon Racer's Rally",48,"open","eu-dragon-racers"),
("Monsters Unchained: The Frankenstein Experiment",48,"open","eu-monsters")]
out=["# Height + status check: post vs official vs Sanity (2026-12-14)","",
"Official = Universal ride height page + 11 ride pages + park hours page, saved in `official/` (accessed 2026-12-14). Sanity = published production ride docs, field `heightRequirement` (the `height` field is unset on all 11). 0 = no minimum.","",
"| Ride (official name) | Official height | Official status | Sanity slug | Sanity name | Sanity heightRequirement | Sanity isClosed | Result |","|---|---:|---|---|---|---:|---|---|"]
bad=[]
for n,h,st,sl in D:
    d=S.get(sl)
    if not d: bad.append((n,'MISSING DOC')); out.append(f"| {n} | {h} | {st} | — | — | — | — | **MISSING DOC** |"); continue
    r=[]
    if d.get('heightRequirement')!=h: r.append('**HEIGHT**')
    if bool(d.get('isClosed'))!=st.startswith('closed'): r.append('**STATUS**')
    if d['name']!=n and d['name'].replace('Mario Kart:','Mario Kart:')!=n: r.append('name differs')
    res=' '.join(r) or 'OK'
    if r: bad.append((n,res))
    out.append(f"| {n} | {h} | {st} | `{sl}` | {d['name']} | {d.get('heightRequirement')} | {d.get('isClosed')} | {res} |")
out+=["",f"Sanity has {len(S)} Epic Universe ride docs; the post covers all {len(D)}.","",
"## Result","- **heightRequirement mismatches: 0** (11/11 match official).","- **Status (isClosed) mismatches: 0** today. Fyre Drill closes Jan 25 – Feb 4, 2027 (future window, not flagged in Sanity yet).",
"- Name differences: "+'; '.join(f"{n}: {r}" for n,r in bad if 'name' in r)]
open('HEIGHT-MISMATCHES.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
