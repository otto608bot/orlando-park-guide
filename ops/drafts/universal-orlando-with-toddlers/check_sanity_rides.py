import os, json, urllib.request, urllib.parse

token = os.environ.get("SANITY_API_TOKEN", "")
headers = {"Authorization": f"Bearer {token}"} if token else {}

def groq(q, perspective="published"):
    url = f"https://hd7qwtcq.api.sanity.io/v2024-01-01/data/query/production?perspective={perspective}&query=" + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode()).get("result", [])

popeye = groq('*[_id in ["r5PBb5Nahg2bY9oktfr2V4","drafts.r5PBb5Nahg2bY9oktfr2V4"]]', "raw")
print("=== POPEYE ===")
print(json.dumps(popeye, indent=2))

# Inspect all parks to see exact park ref / slug fields
parks = groq('*[_type == "park"]{_id, name, "slug": slug.current}')
print("=== PARKS ===")
for p in parks:
    print(p)

# Fetch all Universal rides
rides = groq('*[_type == "ride" && park->slug.current in ["universal-studios-florida","islands-of-adventure","epic-universe","universal-epic-universe","universal-islands-of-adventure"]]{_id, name, "slug": slug.current, "park": park->slug.current, "parkName": park->name, heightRequirement, height, isClosed, closureNote, rideType}')
print(f"=== UNIVERSAL RIDES (by park slug): {len(rides)} ===")
if not rides:
    rides = groq('*[_type == "ride"]{_id, name, "slug": slug.current, park, heightRequirement, height, isClosed, closureNote}')
    print(f"=== ALL RIDES: {len(rides)} ===")
    if rides:
        print("Sample ride:", json.dumps(rides[0], indent=2))
with open("/workspace/pyp-wt-2026-12-28/ops/drafts/universal-orlando-with-toddlers/sanity-rides-universal-snapshot-2026-12-28.json", "w") as f:
    json.dump(rides, f, indent=2)
