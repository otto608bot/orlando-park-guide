"""Phase 2 (2026-12-07): upload hero JPG as a Sanity image asset and set heroImage(+alt) on the DRAFT only. Never publishes."""
import json,os,urllib.request
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"
T=os.environ["SANITY_API_TOKEN"]
DID="drafts.blogPost-islands-of-adventure-with-kids-rides-by-height"
IMG="../../buffer/islands-of-adventure-with-kids-rides-by-height-2026-12/images/hero-1376x768.jpg"
ALT=open('hero-alt.txt').read().strip()
H={"Authorization":"Bearer "+T}
get=lambda i: json.load(urllib.request.urlopen(urllib.request.Request(P+"data/doc/production/"+i,headers=H)))['documents']
assert get(DID), "draft missing"; assert not get(DID[7:]), "published doc exists"
r=urllib.request.Request(P+"assets/images/production?filename=hero-1376x768.jpg",data=open(IMG,'rb').read(),headers={**H,"Content-Type":"image/jpeg"})
a=json.load(urllib.request.urlopen(r))['document']; print("asset",a['_id'],a['metadata']['dimensions']['width'],a['metadata']['dimensions']['height'])
m={"mutations":[{"patch":{"id":DID,"set":{"heroImage":{"_type":"image","alt":ALT,"asset":{"_type":"reference","_ref":a['_id']}}}}}]}
r=urllib.request.Request(P+"data/mutate/production?returnIds=true",data=json.dumps(m).encode(),headers={**H,"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode())
d=get(DID)[0]; print("verify",json.dumps(d['heroImage'])); assert not get(DID[7:])
