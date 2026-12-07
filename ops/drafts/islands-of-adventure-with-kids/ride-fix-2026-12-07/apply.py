"""Islands of Adventure ride-finder status fix, 2026-12-07. Sanity DRAFTS only (drafts.*), never publishes.
Usage: python3 apply.py [--apply]   (default: dry run). Backs up the published doc to backup/ first; asserts no draft exists.
1. Jurassic Park River Adventure (UzjbPEJ4gI65TQn8dT7iky): isClosed null -> true + closureNote. Universal's park hours page lists
   'Jurassic Park River Adventure: Reopening January 27, 2027' and the ride page says it 'will now reopen on January 27, 2027'
   (both checked Dec 7, 2026). Height 42 matches official; unchanged.
   After it reopens (on or after Jan 27, 2027), revert: python3 revert.py (deletes only this draft) or set isClosed false.
Revert: python3 revert.py (deletes only these drafts)."""
import json,os,sys,urllib.request
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"
def api(path,body=None):
    r=urllib.request.Request(P+path,data=json.dumps(body).encode() if body else None,headers={"Authorization":"Bearer "+os.environ["SANITY_API_TOKEN"],"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
def get(i):
    d=api("data/doc/production/"+i)["documents"]; return d[0] if d else None
SRC="https://www.universalorlando.com/web/en/us/plan-your-visit/hours-information/park-hours ; https://www.universalorlando.com/web/en/us/things-to-do/rides-attractions/jurassic-park-river-adventure"
FIX=[("UzjbPEJ4gI65TQn8dT7iky",{"isClosed":True,"closureNote":"Temporarily closed for scheduled maintenance; Universal says it will reopen on January 27, 2027 (official park hours page and ride page, checked Dec 7, 2026)."},[])]
muts,man=[],[]
for pid,setf,unset in FIX:
    pub=get(pid); assert pub,pid; assert get("drafts."+pid) is None,"draft exists: "+pid
    json.dump(pub,open(f"backup/{pid}-published-BEFORE.json","w"),indent=1,ensure_ascii=False)
    d={k:v for k,v in pub.items() if k not in ("_rev","_createdAt","_updatedAt")}; d["_id"]="drafts."+pid
    for k in unset: man.append({"draftId":d["_id"],"name":pub["name"],"field":k,"before":d.pop(k,None),"after":None,"source":SRC})
    for k,v in setf.items(): man.append({"draftId":d["_id"],"name":pub["name"],"field":k,"before":pub.get(k),"after":v,"source":SRC}); d[k]=v
    muts.append({"createOrReplace":d})
json.dump(muts,open("mutations.json","w"),indent=1,ensure_ascii=False); json.dump(man,open("manifest.json","w"),indent=1,ensure_ascii=False)
print(json.dumps(man,indent=1))
if "--apply" in sys.argv:
    r=api("data/mutate/production?returnIds=true",{"mutations":muts}); json.dump(r,open("apply-result.json","w"),indent=1); print(r)
