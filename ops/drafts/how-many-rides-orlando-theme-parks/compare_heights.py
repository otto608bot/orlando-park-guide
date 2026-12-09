"""Compare post ride list (rides_data.py, official pages 2026-11-30) with Sanity production ride docs (heightRequirement + isClosed).
Snapshot: sanity-rides-snapshot-2026-11-30.json (read-only GROQ pull). Writes HEIGHT-MISMATCHES.md."""
import json
from rides_data import D
S={d['s']:d for d in json.load(open('sanity-rides-snapshot-2026-11-30.json'))}
NOTE={'ll-kid-power-towers':"LEGOLAND's height chart says 30\"; its ride page says 38\" (post avoids a single number).",
 'sw-elmo-choo-choo':"SeaWorld ride page: 'at least 36 inches tall or accompanied by a supervising companion' (so no hard minimum with an adult); rides list card shows 36\".",
 'll-aquazone-wave-racers':"LEGOLAND: 'Minimum rider height is 52 inches. Guests between 40 - 52 inches must be accompanied' (40 with an adult).",
 'epcot-mission-green':"Green 40\", Orange 44\" (Sanity has two docs; Orange = 44 OK)."}
out=["# Height + status check: post vs official vs Sanity (2026-11-30)","",
"Official pages saved in `official/` (accessed 2026-11-30). Sanity = production ride docs (`heightRequirement`, `isClosed`). 0 = no minimum.","",
"| Park | Ride (post) | Official | Post status | Sanity slug | Sanity height | Sanity isClosed | Result |","|---|---|---:|---|---|---:|---|---|"]
bad=[]
for p,n,h,st,src,sl in D:
    d=S.get(sl) if sl else None
    if not d:
        res='**MISSING DOC**'; bad.append((p,n,res)); out.append(f"| {p} | {n} | {h} | {st.split(':')[0]} | — | — | — | {res} |"); continue
    sh=d.get('heightRequirement'); sc=bool(d.get('isClosed'))
    r=[]
    if sh!=h: r.append('**HEIGHT**')
    if sc != (st!='open'): r.append('**STATUS**' + (' (temporary)' if st.startswith('closed-temp') and 'no reopening' not in st else ''))
    res=' '.join(r) or 'OK'
    if r: bad.append((p,n,res))
    out.append(f"| {p} | {n} | {h} | {st.split(':')[0]} | `{sl}` | {sh} | {sc} | {res}{' — '+NOTE[sl] if sl in NOTE else ''} |")
# Sanity docs that are open but not in the official ride lists
used={r[5] for r in D if r[5]}
extra=[d for s,d in S.items() if s not in used and not d.get('isClosed')]
out+=["",f"## {len(bad)} row(s) need attention",""]+[f"- {p}: {n} → {r}" for p,n,r in bad]
out+=["","## Sanity docs marked open that are not in this post's ride list","(shows, walk-throughs, second Mission: SPACE doc, etc. are expected here; anything that should be closed is called out)",""]
for d in sorted(extra,key=lambda d:(d['park'],d['name'])): out.append(f"- {d['park']}: {d['name']} (`{d['s']}`, {d.get('rideType')}, h={d.get('heightRequirement')})")
open('HEIGHT-MISMATCHES.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out[-60:]))
