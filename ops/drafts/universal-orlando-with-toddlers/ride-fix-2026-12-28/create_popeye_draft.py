import os, json, urllib.request, urllib.parse
from pathlib import Path

token = os.environ.get("SANITY_API_TOKEN", "")
if not token:
    raise SystemExit("SANITY_API_TOKEN not set")

headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
out_dir = Path("/workspace/pyp-wt-2026-12-28/ops/drafts/universal-orlando-with-toddlers/ride-fix-2026-12-28")
out_dir.mkdir(parents=True, exist_ok=True)

# 1. Backup current published doc
q = urllib.parse.quote('*[_id == "r5PBb5Nahg2bY9oktfr2V4"][0]')
url = f"https://hd7qwtcq.api.sanity.io/v2024-01-01/data/query/production?query={q}"
req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
with urllib.request.urlopen(req, timeout=30) as r:
    doc = json.loads(r.read().decode()).get("result")

if not doc:
    raise SystemExit("Published doc r5PBb5Nahg2bY9oktfr2V4 not found")

(out_dir / "backup-r5PBb5Nahg2bY9oktfr2V4.json").write_text(json.dumps(doc, indent=2) + "\n")

# 2. Build drafts.r5PBb5Nahg2bY9oktfr2V4 (NEVER publish; copy all fields + set isClosed & closureNote)
draft = {k: v for k, v in doc.items() if k not in ("_rev", "_createdAt", "_updatedAt")}
draft["_id"] = "drafts.r5PBb5Nahg2bY9oktfr2V4"
draft["isClosed"] = True
draft["closureNote"] = "Temporarily closed for scheduled maintenance January 15 – February 15, 2027 (official Universal Orlando park hours page, checked Dec 28, 2026). Revert isClosed when it reopens after February 15, 2027."

(out_dir / "draft-r5PBb5Nahg2bY9oktfr2V4.json").write_text(json.dumps(draft, indent=2) + "\n")

mut_url = "https://hd7qwtcq.api.sanity.io/v2024-01-01/data/mutate/production"
payload = json.dumps({"mutations": [{"createOrReplace": draft}]}).encode("utf-8")
mreq = urllib.request.Request(mut_url, data=payload, headers=headers, method="POST")
with urllib.request.urlopen(mreq, timeout=30) as r:
    res = r.read().decode()
(out_dir / "create-draft-output.txt").write_text(res + "\n")
print("MUTATE RESULT:", res)
