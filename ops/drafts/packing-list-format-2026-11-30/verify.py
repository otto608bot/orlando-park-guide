"""Sanity checks on the packing-list format drafts (does not publish)."""
import json, os, sys, urllib.request

P = "https://hd7qwtcq.api.sanity.io/v2023-10-01/"
DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
IDS = [
    "drafts.disney-world-packing-list",
    "drafts.disney-world-packing-list-kids",
]

def api(path):
    req = urllib.request.Request(
        P + path,
        headers={"Authorization": "Bearer " + os.environ["SANITY_API_TOKEN"]},
    )
    return json.load(urllib.request.urlopen(req))

def text(b):
    return "".join(c.get("text") or "" for c in (b.get("children") or []))

ok = True
for i in IDS:
    docs = api("data/doc/production/" + i)["documents"]
    if not docs:
        print("MISSING", i); ok = False; continue
    d = docs[0]
    blob = json.dumps(d)
    print("==", i)
    if "planyourpark-20" in blob:
        print("  OLD TAG"); ok = False
    else:
        print("  old tag: 0")
    if "amazon.com/s?" in blob:
        print("  SEARCH LINK"); ok = False
    else:
        print("  search links: 0")
    print("  disclosure:", DISCLOSURE in blob)
    if DISCLOSURE not in blob:
        ok = False
    missing = 0
    for b in d.get("body") or []:
        if not b.get("listItem"):
            continue
        note = "".join(c.get("text") or "" for c in (b.get("children") or []) if "description" in (c.get("marks") or []))
        if not note.strip():
            missing += 1
    print("  items missing notes:", missing)
    if missing:
        ok = False
    print("  /dp/ links:", blob.count("amazon.com/dp/"))

print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
