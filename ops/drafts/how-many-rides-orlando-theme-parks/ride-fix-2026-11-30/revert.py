"""Delete ONLY the drafts created by apply.py (published docs untouched)."""
import json,os,urllib.request
ids=[m["createOrReplace"]["_id"] for m in json.load(open("mutations.json"))]; assert all(i.startswith("drafts.") for i in ids)
r=urllib.request.Request("https://hd7qwtcq.api.sanity.io/v2023-10-01/data/mutate/production",data=json.dumps({"mutations":[{"delete":{"id":i}} for i in ids]}).encode(),headers={"Authorization":"Bearer "+os.environ["SANITY_API_TOKEN"],"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode())
