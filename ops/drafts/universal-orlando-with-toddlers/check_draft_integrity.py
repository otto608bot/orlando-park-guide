import sys, json
sys.path.insert(0, "scripts")
import content_integrity_check as cic

doc = json.load(open("/workspace/pyp-wt-2026-12-28/ops/drafts/universal-orlando-with-toddlers/sanity-doc.json"))
# Normalize slug for analyze_post (expects string slug, not {current: ...})
post = dict(doc)
if isinstance(post.get("slug"), dict):
    post["slug"] = post["slug"].get("current", "")
res = cic.analyze_post(post, min_chars=500)
print(json.dumps(res, indent=2))
