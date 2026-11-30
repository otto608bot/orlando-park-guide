import sys,re,json; sys.path.insert(0,'scripts')
import seo_analytics_review as s
from googleapiclient.discovery import build
import datetime as dt
creds=s.get_credentials()
svc=build('searchconsole','v1',credentials=creds,cache_discovery=False)
site='sc-domain:planyourpark.com'
end=dt.date(2026,11,28)
out={}
for days in (28,90):
    start=end-dt.timedelta(days=days-1)
    r=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':['query'],'rowLimit':5000}).execute()
    rows=sorted(r.get('rows',[]),key=lambda x:-x['impressions'])
    out[days]={'start':str(start),'end':str(end),'rows':rows}
    print(f"=== {days}d {start}..{end} rows={len(rows)} impr={sum(x['impressions'] for x in rows)} clicks={sum(x['clicks'] for x in rows)}")
    for x in rows[:120]:
        print(f"{x['clicks']:3} {x['impressions']:5} {x['ctr']*100:5.2f}% {x['position']:5.1f} | {x['keys'][0]}")
json.dump(out,open('/tmp/gsc/q.json','w'))
r=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(end-dt.timedelta(days=27)),'endDate':str(end),'dimensions':['query','page'],'rowLimit':10000}).execute()
json.dump(r.get('rows',[]),open('/tmp/gsc/qp.json','w'))
