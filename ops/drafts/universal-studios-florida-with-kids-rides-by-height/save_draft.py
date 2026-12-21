"""Write sanity-doc.json to Sanity as a DRAFT only (drafts.blogPost-<slug>). Never publishes. Asserts no published doc with this id exists."""
import json, os, urllib.request

P = "https://hd7qwtcq.api.sanity.io/v2023-10-01/"
H = {"Authorization": "Bearer " + os.environ["SANITY_API_TOKEN"], "Content-Type": "application/json"}
doc = json.load(open('sanity-doc.json'))
assert doc['_id'].startswith('drafts.'), "Must be a draft ID"
pub = json.load(urllib.request.urlopen(urllib.request.Request(P + "data/doc/production/" + doc['_id'][7:], headers=H)))['documents']
assert not pub, "Published doc already exists!"
old = json.load(urllib.request.urlopen(urllib.request.Request(P + "data/doc/production/" + doc['_id'], headers=H)))['documents']
if old and old[0].get('heroImage'):
    doc['heroImage'] = old[0]['heroImage']
r = urllib.request.Request(P + "data/mutate/production?returnIds=true", data=json.dumps({"mutations": [{"createOrReplace": doc}]}).encode(), headers=H)
print(urllib.request.urlopen(r).read().decode())
