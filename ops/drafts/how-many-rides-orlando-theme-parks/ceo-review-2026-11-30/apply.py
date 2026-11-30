"""Re-apply CEO-review drafts from mutations.json (drafts only). Default is dry run; pass --apply to mutate."""
import json,os,sys,urllib.request
from pathlib import Path
here=Path(__file__).parent
muts=json.load(open(here/"mutations.json"))
print(json.dumps([{"_id":m.get("createOrReplace",{}).get("_id"),"keys":list(m.keys())} for m in muts],indent=1))
if "--apply" in sys.argv:
    P="https://hd7qwtcq.api.sanity.io/v2023-10-01/"
    r=urllib.request.Request(P+"data/mutate/production?returnIds=true",data=json.dumps({"mutations":muts}).encode(),headers={"Authorization":"Bearer "+os.environ["SANITY_API_TOKEN"],"Content-Type":"application/json"})
    print(json.load(urllib.request.urlopen(r)))
