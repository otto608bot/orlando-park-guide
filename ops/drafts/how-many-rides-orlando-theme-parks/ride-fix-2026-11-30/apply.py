"""LEGOLAND ride-finder status fixes, 2026-11-30. Sanity DRAFTS only (drafts.*), never publishes.
Usage: python3 apply.py [--apply]   (default: dry run). Backs up the published docs to backup/ first; asserts no draft exists.
1. Kid Power Towers: isClosed true -> false (LEGOLAND's temporary closures page no longer lists it and its rides page shows it without a closed tag, checked Nov 30, 2026). Height left at 38 (official chart 30 vs ride page 38; flagged, not changed).
2. DUPLO Tractor: isClosed -> true + closureNote (temporary closures page: 'DUPLO Tractor (Starting 11/2)', no end date, checked Nov 30, 2026).
Revert: python3 revert.py (deletes only these drafts)."""
import json,os,sys,urllib.request
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"
def api(path,body=None):
    r=urllib.request.Request(P+path,data=json.dumps(body).encode() if body else None,headers={"Authorization":"Bearer "+os.environ["SANITY_API_TOKEN"],"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
def get(i):
    d=api("data/doc/production/"+i)["documents"]; return d[0] if d else None
CL="https://www.legoland.com/florida/plan-your-visit/know-before-you-go/temporary-closures/"
FIX=[("ride-legoland-kid-power-towers",{"isClosed":False},["closureNote"]),
     ("ride-legoland-duplo-tractor",{"isClosed":True,"closureNote":"Temporarily closed starting Nov 2, 2026, with no reopening date given, per LEGOLAND Florida's official temporary closures page (checked Nov 30, 2026)."},[])]
muts,man=[],[]
for pid,setf,unset in FIX:
    pub=get(pid); assert pub,pid; assert get("drafts."+pid) is None,"draft exists: "+pid
    json.dump(pub,open(f"backup/{pid}-published-BEFORE.json","w"),indent=1,ensure_ascii=False)
    d={k:v for k,v in pub.items() if k not in ("_rev","_createdAt","_updatedAt")}; d["_id"]="drafts."+pid
    for k in unset: man.append({"draftId":d["_id"],"name":pub["name"],"field":k,"before":d.pop(k,None),"after":None,"source":CL})
    for k,v in setf.items(): man.append({"draftId":d["_id"],"name":pub["name"],"field":k,"before":pub.get(k),"after":v,"source":CL}); d[k]=v
    muts.append({"createOrReplace":d})
json.dump(muts,open("mutations.json","w"),indent=1,ensure_ascii=False); json.dump(man,open("manifest.json","w"),indent=1,ensure_ascii=False)
print(json.dumps(man,indent=1))
if "--apply" in sys.argv:
    r=api("data/mutate/production?returnIds=true",{"mutations":muts}); json.dump(r,open("apply-result.json","w"),indent=1); print(r)
