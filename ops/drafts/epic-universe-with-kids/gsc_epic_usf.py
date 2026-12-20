"""Weekly 2026-12-14: Epic Universe vs USF family-intent demand + page breakdown, 28d ending 2026-12-12. Read-only."""
import sys,re; sys.path.insert(0,'scripts')
import seo_analytics_review as s
from googleapiclient.discovery import build
import datetime as dt
svc=build('searchconsole','v1',credentials=s.get_credentials(),cache_discovery=False)
site='sc-domain:planyourpark.com'
end=dt.date(2026,12,12); start=end-dt.timedelta(days=27)
q=lambda dims,flt=None,lim=5000: svc.searchanalytics().query(siteUrl=site,body={'startDate':str(start),'endDate':str(end),'dimensions':dims,'rowLimit':lim,**({'dimensionFilterGroups':[{'filters':flt}]} if flt else {})}).execute().get('rows',[])
rows=q(['query'])
def show(name,pat,n=60):
    sel=sorted([x for x in rows if re.search(pat,x['keys'][0])],key=lambda x:-x['impressions'])
    ti=sum(x['impressions'] for x in sel); tc=sum(x['clicks'] for x in sel)
    pos=(sum(x['position']*x['impressions'] for x in sel)/ti) if ti else 0
    print(f"\n--- [{name}] {start}..{end} queries={len(sel)} impr={ti} clicks={tc} wpos={pos:.1f}")
    for x in sel[:n]: print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0][:140]}")
show('epic universe ALL',r'epic')
show('USF proper',r'universal studios (florida|orlando)(?! parks)|\busf\b|minion land|kidzone|dreamworks|mummy|gringotts|diagon|simpsons|men in black|e\.t\. adventure')
print("\n--- pages with epic/universal in URL (query x page)")
for x in sorted(q(['page','query'],[{'dimension':'page','operator':'contains','expression':'epic'}]),key=lambda x:-x['impressions'])[:60]:
    print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0].replace('https://planyourpark.com','')} | {x['keys'][1][:80]}")
print("\n--- epic pages")
for x in sorted(q(['page'],[{'dimension':'page','operator':'contains','expression':'epic'}]),key=lambda x:-x['impressions']):
    print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0]}")
