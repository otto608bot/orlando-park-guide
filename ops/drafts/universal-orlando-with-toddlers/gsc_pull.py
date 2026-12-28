import sys, re, datetime as dt
sys.path.insert(0, 'scripts')
import seo_analytics_review as s
from googleapiclient.discovery import build

creds = s.get_credentials()
svc = build('searchconsole', 'v1', credentials=creds, cache_discovery=False)
site = 'sc-domain:planyourpark.com'
end = dt.date(2026, 12, 26)
start = end - dt.timedelta(days=27)

r = svc.searchanalytics().query(siteUrl=site, body={
    'startDate': str(start), 'endDate': str(end), 'dimensions': ['query'], 'rowLimit': 5000
}).execute()
rows = sorted(r.get('rows', []), key=lambda x: -x['impressions'])
tot_i = sum(x['impressions'] for x in rows)
tot_c = sum(x['clicks'] for x in rows)
print(f"=== 28d {start}..{end} queries={len(rows)} sum_impr={tot_i} sum_clicks={tot_c}")

clusters = [
    ('universal_toddler_preschool', r'(universal|islands of adventure|ioa|seuss|epic universe).*(toddler|preschool|baby|infant|1 year|2 year|3 year|4 year|under 3|under 4|little kids|young kids)|(toddler|preschool|baby|infant|2 year|3 year|4 year|little kids|young kids).*(universal|islands of adventure|ioa|seuss|epic universe)'),
    ('toddler_all', r'toddler|preschool|baby|infant|1 year old|2 year old|3 year old|4 year old|2yo|3yo|4yo|under 36|under 40'),
    ('universal_kids_family', r'(universal|islands of adventure|ioa|seuss).*(kid|child|family|height|tall|inch|ride)|(kid|child|family|height|tall|inch).*(universal|islands of adventure|ioa|seuss)'),
    ('universal_all', r'universal|islands of adventure|ioa|seuss|dreamworks|epic universe'),
    ('disney_vs_universal', r'disney.*universal|universal.*disney'),
]
for name, pat in clusters:
    sel = [x for x in rows if re.search(pat, x['keys'][0], re.I)]
    ti = sum(x['impressions'] for x in sel)
    tc = sum(x['clicks'] for x in sel)
    wpos = (sum(x['position']*x['impressions'] for x in sel)/ti) if ti else 0
    print(f"--- [{name}] queries={len(sel)} impr={ti} clicks={tc} wpos={wpos:.1f}")
    for x in sel[:40]:
        print(f"  {x['clicks']:3} {x['impressions']:5} {x['ctr']*100:5.2f}% {x['position']:5.1f} | {x['keys'][0]}")

# Query x page for universal + toddler/under-40/kids
rp = svc.searchanalytics().query(siteUrl=site, body={
    'startDate': str(start), 'endDate': str(end), 'dimensions': ['page'], 'rowLimit': 200
}).execute()
print("--- top pages (Universal & toddler/under-40 related)")
for x in sorted(rp.get('rows', []), key=lambda x: -x['impressions']):
    p = x['keys'][0]
    if re.search(r'universal|toddler|preschool|under-40|islands|epic|parks|rides/for', p, re.I):
        print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {p}")
