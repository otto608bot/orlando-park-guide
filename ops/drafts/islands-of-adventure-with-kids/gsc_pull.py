import sys,re; sys.path.insert(0,'scripts')
import seo_analytics_review as s
from googleapiclient.discovery import build
import datetime as dt
creds=s.get_credentials()
svc=build('searchconsole','v1',credentials=creds,cache_discovery=False)
site='sc-domain:planyourpark.com'
end=dt.date(2026,12,5)
for days in (28,90):
    start=end-dt.timedelta(days=days-1)
    r=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':['query'],'rowLimit':5000}).execute()
    rows=sorted(r.get('rows',[]),key=lambda x:-x['impressions'])
    print(f"=== {days}d {start}..{end} rows={len(rows)}")
    for x in rows[:90]:
        print(f"{x['clicks']:3} {x['impressions']:5} {x['ctr']*100:5.2f}% {x['position']:5.1f} | {x['keys'][0]}")
    for name,pat in [('hollywood',r'hollywood|toy story|star wars|galaxy|slinky|tower of terror'),('seaworld',r'sea ?world|aquatica|sesame'),('magic kingdom',r'magic kingdom'),('epic',r'epic'),('islands/usf',r'islands|ioa|universal studios|velocicoaster|hagrid|jurassic|minion'),('animal kingdom',r'animal kingdom'),('epcot',r'epcot'),('legoland',r'lego'),('seasonal',r'christmas|holiday|december|january|crowd|busy|new year|winter|best time|2027|spring break|calendar'),('tickets/deals',r'ticket|deal|discount|cheap|price|cost|budget'),('height generic',r'height|inch|tall|\d\d ?in'),('age',r'year old|toddler|preschool|age|baby|infant|\d yo'),('rider switch/accessibility',r'rider switch|child swap|baby swap|das|disab|autism|sensory')]:
        sel=[x for x in rows if re.search(pat,x['keys'][0])]
        ti=sum(x['impressions'] for x in sel); tc=sum(x['clicks'] for x in sel)
        pos=(sum(x['position']*x['impressions'] for x in sel)/ti) if ti else 0
        print(f"--- [{name}] queries={len(sel)} impr={ti} clicks={tc} wpos={pos:.1f}")
        for x in sel[:20]:
            print(f"  {x['clicks']:3} {x['impressions']:5} {x['ctr']*100:5.2f}% {x['position']:5.1f} | {x['keys'][0]}")
    # page breakdown
    r=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':['page'],'rowLimit':200}).execute()
    print("--- pages")
    for x in sorted(r.get('rows',[]),key=lambda x:-x['impressions'])[:40]:
        print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0]}")
