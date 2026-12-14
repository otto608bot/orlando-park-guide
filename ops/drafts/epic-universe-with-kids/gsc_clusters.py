"""Weekly 2026-12-14 topic pick: GSC query clusters, 28d ending 2026-12-12 (2-day lag). Read-only."""
import sys,re; sys.path.insert(0,'scripts')
import seo_analytics_review as s
from googleapiclient.discovery import build
import datetime as dt
svc=build('searchconsole','v1',credentials=s.get_credentials(),cache_discovery=False)
end=dt.date(2026,12,12); start=end-dt.timedelta(days=27)
rows=svc.searchanalytics().query(siteUrl='sc-domain:planyourpark.com',body={'startDate':str(start),'endDate':str(end),'dimensions':['query'],'rowLimit':5000}).execute().get('rows',[])
rows.sort(key=lambda x:-x['impressions'])
print(f"28d {start}..{end} total queries={len(rows)}")
C={'closures/refurb':r'clos|refurb|reopen|maintenance|down for',
 'hollywood studios':r'hollywood studios|toy story|galaxy|slinky|tower of terror|rock .?n.? roller|smugglers|rise of the resistance|mickey.*runaway',
 'usf (universal studios florida) kids':r'universal studios(?! hollywood)(?!.*(parks|epic))|minion|e\.?t\.?|mummy|diagon|gringotts|simpsons|transformers|men in black|kidzone|dreamworks',
 'epic with kids/height':r'epic.*(kid|child|toddler|height|inch|family|families|year old|small|young)|(kid|child|toddler|height|family).*epic',
 'seaworld':r'sea ?world|sesame|aquatica|mako|manta',
 'winter/holiday/2027':r'christmas|holiday|december|january|february|winter|new year|2027|spring break|grinch',
 'tickets/deals family':r'(ticket|deal|discount|cheap|save|price|cost).*(family|kid|child)|(family|kid|child).*(ticket|deal|discount|cheap|save|price|cost)',
 'rider switch/child swap/baby':r'rider switch|child swap|swap|baby|infant|stroller|nursing',
 'first time/plan':r'first time|plan|itinerary|how many days|which park first|order',
 'rainy/weather':r'rain|weather|cold|hot|heat',
 'disney world kids generic':r'disney world.*(kid|child|family)|(kid|child|family).*disney world'}
for name,pat in C.items():
    sel=[x for x in rows if re.search(pat,x['keys'][0])]
    ti=sum(x['impressions'] for x in sel); tc=sum(x['clicks'] for x in sel)
    pos=(sum(x['position']*x['impressions'] for x in sel)/ti) if ti else 0
    print(f"\n--- [{name}] queries={len(sel)} impr={ti} clicks={tc} wpos={pos:.1f}")
    for x in sel[:30]: print(f"  {x['clicks']:3} {x['impressions']:5} {x['position']:5.1f} | {x['keys'][0][:150]}")
