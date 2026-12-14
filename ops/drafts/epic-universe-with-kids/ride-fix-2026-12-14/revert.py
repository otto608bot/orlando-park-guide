"""Revert the 2026-12-14 ride-name drafts: deletes ONLY the two drafts.* docs. Published docs were never touched."""
import json,os,urllib.request
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"; H={"Authorization":"Bearer "+os.environ["SANITY_API_TOKEN"],"Content-Type":"application/json"}
ids=[m['draft'] for m in json.load(open('manifest.json'))]; assert all(i.startswith('drafts.') for i in ids)
r=urllib.request.Request(P+"data/mutate/production",data=json.dumps({"mutations":[{"delete":{"id":i}} for i in ids]}).encode(),headers=H)
print(urllib.request.urlopen(r).read().decode())
