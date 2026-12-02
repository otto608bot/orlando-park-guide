"""Delete only the CEO-review drafts created 2026-11-30 (blog body patch + Antarctica closed). Does not touch the LEGOLAND ride-fix drafts."""
import json,os,urllib.request
P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"
IDS=["drafts.blogPost-how-many-rides-orlando-theme-parks","drafts.UzjbPEJ4gI65TQn8dT7z98"]
# For the blog draft, reverting means restoring the BEFORE backup, not deleting (the draft pre-existed).
# For Antarctica, delete the draft.
import pathlib
BACKUP=pathlib.Path(__file__).parent/"backup"
token=os.environ["SANITY_API_TOKEN"]
def api(path,body=None):
    r=urllib.request.Request(P+path,data=json.dumps(body).encode() if body else None,headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
blog=json.load(open(BACKUP/"drafts.blogPost-how-many-rides-orlando-theme-parks-BEFORE.json"))
blog={k:v for k,v in blog.items() if k not in ("_rev","_createdAt","_updatedAt")}
muts=[{"createOrReplace":blog},{"delete":{"id":"drafts.UzjbPEJ4gI65TQn8dT7z98"}}]
print(api("data/mutate/production?returnIds=true",{"mutations":muts}))
