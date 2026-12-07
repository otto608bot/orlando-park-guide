import sys,re; sys.path.insert(0,'scripts')
import seo_analytics_review as s
from googleapiclient.discovery import build
import datetime as dt
svc=build('searchconsole','v1',credentials=s.get_credentials(),cache_discovery=False)
site='sc-domain:planyourpark.com'; end=dt.date(2026,12,5)
pat=r'islands|ioa|jurassic|hagrid|velocicoaster|seuss|hulk|spider-?man|kong|toon lagoon|popeye|dudley|hogsmeade|cat in the hat|one fish|high in the sky|pteranodon|camp jurassic|flight of the hippogriff'
for days in (28,90):
    start=end-dt.timedelta(days=days-1)
    rows=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':['query'],'rowLimit':5000}).execute().get('rows',[])
    sel=sorted([x for x in rows if re.search(pat,x['keys'][0])],key=lambda x:-x['impressions'])
    ti=sum(x['impressions'] for x in sel); tc=sum(x['clicks'] for x in sel)
    wp=sum(x['position']*x['impressions'] for x in sel)/max(ti,1)
    print(f"=== IOA cluster {days}d {start}..{end}: queries={len(sel)} impr={ti} clicks={tc} wpos={wp:.1f}")
    for x in sel: print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0]}")
    pg=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':['page'],'dimensionFilterGroups':[{'filters':[{'dimension':'page','operator':'contains','expression':'islands-of-adventure'}]}]}).execute().get('rows',[])
    for x in pg: print(f"  PAGE {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0]}")
    # queries landing on the universal parks post
    q=svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':['query'],'dimensionFilterGroups':[{'filters':[{'dimension':'page','operator':'contains','expression':'universal-orlando-parks-with-kids'}]}],'rowLimit':50}).execute().get('rows',[])
    print('  -- queries on universal-orlando-parks-with-kids:',len(q),sum(x['impressions'] for x in q))
    for x in sorted(q,key=lambda x:-x['impressions'])[:15]: print(f"     {x['clicks']} {x['impressions']} {x['position']:.1f} | {x['keys'][0]}")
