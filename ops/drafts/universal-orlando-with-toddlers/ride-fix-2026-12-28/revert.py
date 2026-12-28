#!/usr/bin/env python3
"""Deletes only drafts.r5PBb5Nahg2bY9oktfr2V4; published doc untouched."""
import os, json, urllib.request

token = os.environ.get("SANITY_API_TOKEN", "")
if not token:
    raise SystemExit("SANITY_API_TOKEN not set")

url = "https://hd7qwtcq.api.sanity.io/v2024-01-01/data/mutate/production"
payload = json.dumps({"mutations": [{"delete": {"id": "drafts.r5PBb5Nahg2bY9oktfr2V4"}}]}).encode("utf-8")
req = urllib.request.Request(url, data=payload, headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"}, method="POST")
with urllib.request.urlopen(req, timeout=30) as r:
    print(r.read().decode())
