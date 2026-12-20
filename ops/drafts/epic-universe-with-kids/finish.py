"""Phase 2 (run after the 3 original images exist): verify image files/sizes, then upload the hero as a Sanity asset and set heroImage(+alt) on the DRAFT only. Never publishes.
Usage (from this folder): python3 finish.py   — edit hero-alt.txt first so the alt text matches the final hero."""
import json,os,urllib.request,subprocess
B="../../buffer/epic-universe-with-kids-rides-by-height-2026-12/images/"
want={"hero-1376x768.jpg":(1376,768),"instagram-1x1.jpg":(1080,1080),"pin-1000x1500.jpg":(1000,1500)}
for f,(w,h) in want.items():
    out=subprocess.run(["python3","-c",f"from PIL import Image;i=Image.open('{B+f}');print(i.size[0],i.size[1],i.format)"],capture_output=True,text=True).stdout.split()
    assert out and (int(out[0]),int(out[1]))==(w,h) and out[2]=="JPEG", f"{f}: expected {w}x{h} JPEG, got {out}"
    print("ok",f,out)
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"; T=os.environ["SANITY_API_TOKEN"]; H={"Authorization":"Bearer "+T}
DID="drafts.blogPost-epic-universe-with-kids-rides-by-height"; ALT=open('hero-alt.txt').read().strip()
get=lambda i: json.load(urllib.request.urlopen(urllib.request.Request(P+"data/doc/production/"+i,headers=H)))['documents']
assert get(DID), "draft missing"; assert not get(DID[7:]), "published doc exists"
r=urllib.request.Request(P+"assets/images/production?filename=hero-1376x768.jpg",data=open(B+"hero-1376x768.jpg",'rb').read(),headers={**H,"Content-Type":"image/jpeg"})
a=json.load(urllib.request.urlopen(r))['document']; print("asset",a['_id'])
m={"mutations":[{"patch":{"id":DID,"set":{"heroImage":{"_type":"image","alt":ALT,"asset":{"_type":"reference","_ref":a['_id']}}}}}]}
r=urllib.request.Request(P+"data/mutate/production?returnIds=true",data=json.dumps(m).encode(),headers={**H,"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode()); print("verify",json.dumps(get(DID)[0]['heroImage'])); assert not get(DID[7:])
