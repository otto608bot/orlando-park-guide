"""Upload real Wikimedia Commons hero photo to Sanity and attach to drafts.blogPost-<slug> ONLY (never publishes)."""
import json, os, urllib.request

P = "https://hd7qwtcq.api.sanity.io/v2023-10-01/"
tok = os.environ["SANITY_API_TOKEN"]
img_path = "../../buffer/universal-orlando-with-toddlers-2026-12/images/hero-1376x768.jpg"
draft_id = "drafts.blogPost-universal-orlando-with-toddlers"
alt_text = "Colorful Seuss Landing ride building topped with Dr. Seuss characters at Islands of Adventure, with a pink-blossomed tree under a bright blue sky"

with open(img_path, "rb") as f:
    img_bytes = f.read()

up_req = urllib.request.Request(
    P + "assets/images/production?filename=uo-toddlers-seuss-landing-hero-1376x768.jpg",
    data=img_bytes,
    headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"},
)
up_res = json.loads(urllib.request.urlopen(up_req).read().decode())
asset_id = up_res["document"]["_id"]
print("Uploaded asset:", asset_id)

patch = {
    "mutations": [{
        "patch": {
            "id": draft_id,
            "set": {
                "heroImage": {
                    "_type": "image",
                    "alt": alt_text,
                    "asset": {"_type": "reference", "_ref": asset_id},
                }
            }
        }
    }]
}
p_req = urllib.request.Request(
    P + "data/mutate/production?returnIds=true",
    data=json.dumps(patch).encode(),
    headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
)
print("Patch result:", urllib.request.urlopen(p_req).read().decode())
