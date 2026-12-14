"""Ride-doc NAME fixes as Sanity DRAFTS only (2026-12-14). Never publishes; published docs untouched.
Official names from Universal's ride height page + ride pages (accessed 2026-12-14). heightRequirement unchanged (already correct)."""
import json,os,urllib.request
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"; H={"Authorization":"Bearer "+os.environ["SANITY_API_TOKEN"],"Content-Type":"application/json"}
get=lambda i: json.load(urllib.request.urlopen(urllib.request.Request(P+"data/doc/production/"+i,headers=H)))['documents']
FIX={"UzjbPEJ4gI65TQn8dVaTDu":"Harry Potter and the Battle at the Ministry","r5PBb5Nahg2bY9oktiHnab":"Mine-Cart Madness"}
muts=[];man=[]
for i,name in FIX.items():
    pub=get(i)[0]; assert not get("drafts."+i), "draft already exists: "+i
    json.dump(pub,open(f"backup/{i}-published-BEFORE.json","w"),indent=1)
    d={k:v for k,v in pub.items() if not k.startswith('_') or k=='_type'}; d['_id']="drafts."+i; d['name']=name
    muts.append({"create":d}); man.append({"draft":"drafts."+i,"slug":pub['slug']['current'],"name_before":pub['name'],"name_after":name,"heightRequirement":pub.get('heightRequirement')})
json.dump(muts,open("mutations.json","w"),indent=1); json.dump(man,open("manifest.json","w"),indent=1)
r=urllib.request.Request(P+"data/mutate/production?returnIds=true",data=json.dumps({"mutations":muts}).encode(),headers=H)
res=urllib.request.urlopen(r).read().decode(); open("apply-result.json","w").write(res); print(res)
for m in man:
    d=get(m['draft'])[0]; p=get(m['draft'][7:])[0]
    print("verify",m['draft'],"draft name:",d['name'],"| published name still:",p['name'],"| hR",d.get('heightRequirement'))
