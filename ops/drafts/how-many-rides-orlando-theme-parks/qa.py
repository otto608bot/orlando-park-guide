"""Dual QA for how-many-rides-orlando-theme-parks (2026-11-30).
Pass 1 = author: links, anchors, format, SEO, disclosure, affiliate tag, brand/lore, internal-link coverage.
Pass 2 = independent facts: every count recomputed from rides_data.py, every ride named, and key claims matched to the saved official pages in official/ (accessed 2026-11-30)."""
import re,urllib.request,sys,os
from rides_data import D,counts,PARKS
t=open('post.md').read(); body=t.split('---',2)[2]
links=re.findall(r'\[([^\]]+)\]\(([^)]+)\)',body); R=[]
def chk(n,ok,info=''): R.append((n,bool(ok),info))
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
for a,h in dict.fromkeys(links):
    u=h if h.startswith('http') else 'https://planyourpark.com'+h
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).status
    except Exception as e: s=getattr(e,'code',0)
    am='amazon.com' in h
    chk(f'link {h}', s==200 or (am and s in (200,503)), s); chk(f'anchor<=60 "{a[:32]}"', len(a)<=60, len(a))
chk('internal links end with /', all(h.endswith('/') for a,h in links if h.startswith('/')))
chk('no empty headings', not re.search(r'^#+\s*$',body,re.M)); chk('no empty list items', not re.search(r'^\s*-\s*$',body,re.M))
chk('no markdown tables (renderer has no table type)', not re.search(r'^\|',body,re.M))
H2=re.findall(r'^## (.+)$',body,re.M); chk('no duplicate H2', len(set(H2))==len(H2), len(H2))
chk('balanced ** per line', all(l.count('**')%2==0 for l in body.split('\n')))
title=re.search(r'title: "(.+)"',t).group(1); exc=re.search(r'excerpt: "(.+)"',t).group(1)
chk('title <=70', len(title)<=70, len(title)); chk('excerpt <=200', len(exc)<=200, len(exc))
chk('title has primary query words', 'How Many Rides' in title and 'Orlando' in title)
chk('excerpt has query + check date', 'how many rides' in exc.lower() and 'November 30, 2026' in exc)
first=[l for l in body.strip().split('\n') if l.strip()][0]
chk('affiliate disclosure is first block + links /affiliate-disclosure/', 'affiliate' in first and '/affiliate-disclosure/' in first)
amz=[h for a,h in links if 'amazon.' in h]
chk('Amazon links all tag=planyourpar0a-20', amz and all('tag=planyourpar0a-20' in h for h in amz), len(amz))
chk('old tag planyourpark-20 absent', 'planyourpark-20' not in t)
chk('Amazon anchors <=60 + "affiliate links may apply" near gear', all(len(a)<=60 for a,h in links if 'amazon.' in h) and 'affiliate links may apply' in body)
chk('ride finder linked (/rides/)', any(h=='/rides/' for a,h in links)); chk('park chooser linked (/parks/)', sum(h=='/parks/' for a,h in links)>=2)
chk('under-40 landings linked', '/rides/for/disney-world-under-40/' in body and '/rides/for/universal-orlando-under-40/' in body)
chk('ticket CTA /deals/', '/deals/' in body)
chk('unpublished draft not linked', 'orlando-theme-parks-for-families' not in body)
lore=re.findall(r"\b(our kids|my kids|our daughter|our son|we visited|when we went|on our trip|our family|I rode|we rode)\b",body,re.I)
chk('no invented family anecdotes', not lore, lore)
chk('no Genie+ naming', 'Genie+' not in body and 'Genie Plus' not in body)
chk('no prices / no wait-time claims', not re.search(r'\$\d|minute wait|minutes? in line',body))
chk('no "Lightning Lane" policy claims', 'Lightning Lane' not in body)
chk('word count 1500-3200', 1500<=len(body.split())<=3200, len(body.split()))
n1=len(R)
# ---------- Pass 2: facts ----------
C={c['park']:c for c in counts()}; T=sum(c['total'] for c in C.values())
chk('total 130 matches data', f'**{T} rides**' in body, T)
names={'Magic Kingdom':'Magic Kingdom','EPCOT':'EPCOT','Hollywood Studios':'Hollywood Studios','Animal Kingdom':'Animal Kingdom','Universal Studios Florida':'Universal Studios Florida','Islands of Adventure':'Universal Islands of Adventure','Epic Universe':'Universal Epic Universe','LEGOLAND Florida':'LEGOLAND Florida','SeaWorld Orlando':'SeaWorld Orlando'}
for p,c in C.items():
    chk(f'quick answer count {p}={c["total"]}', f'**{names[p]}:** {c["total"]} rides' in body)
    chk(f'H2 count {p}', re.search(rf'^## {re.escape(names[p])}: {c["total"]} Rides$',body,re.M))
    chk(f'height bullet {p}', f'- **{p}:** {c["total"]} rides. No minimum: {c["nomin"]}. Under 40": {c["u40"]}. At 40": {c["at40"]}. At 44": {c["at44"]}. Needs 48"+: {c["need48"]}.' in body)
qa_nomin={'Magic Kingdom':16,'EPCOT':7,'Hollywood Studios':2,'Animal Kingdom':3,'Universal Studios Florida':3,'Islands of Adventure':4,'Epic Universe':2,'LEGOLAND Florida':8,'SeaWorld Orlando':5}
for p,v in qa_nomin.items(): chk(f'no-minimum count {p}={v} in quick answer/section', C[p]['nomin']==v and (f'No minimum ({v})' in body or f'Ride with a supervising companion ({v})' in body))
def norm(x): return re.sub(r'[^a-z0-9]','',x.lower().replace('’',"'"))
B=norm(body)
for p,n,h,st,src,sl in D:
    core=re.sub(r'\s*\(.*\)$','',n)
    chk(f'ride named: {core[:40]}', norm(core) in B)
OFF={f[:-4]:open('official/'+f,errors='ignore').read().replace('\xa0',' ') for f in os.listdir('official') if f.endswith('.txt')}
OFFN={k:re.sub(r'[™®]','',v).replace('’',"'") for k,v in OFF.items()}
def off(k): return OFF.get(k,'')
# heights: confirm each data height appears in its source
def hs(txt,h):
    if h==0: return bool(re.search(r'Any Height|No Minimum Height|No Height Requirement|No minimum height requirement|Supervising Companion|accompanied by a supervising companion|responsible person|No restrictions|Family Fun|Ages \d',txt,re.I))
    return bool(re.search(rf'between {h} - \d\d inches|\b{h}\s*(in\b|"|”|″| inches)|at least {h}|{h} inches',txt))
for p,n,h,st,src,sl in D:
    txt=OFFN.get(src,'')
    if src in ('uo-heights','ll-rides','ll-heights','sw-rides','ll-closures','uo-park-hours'):
        core=re.sub(r'\s*\(.*\)$','',n).replace('LEGO ','LEGO '); key=re.sub(r'^The ','',re.sub(r'[™®]','',core)).split(':')[0][:12]
        k=[m.start() for m in re.finditer(re.escape(key),txt,re.I)]
        ok=any(hs(txt[i:i+420],h) for i in k) if k else False
        if src=='ll-closures': ok=bool(k)
        if src=='uo-park-hours': ok=bool(k)
        chk(f'height/status source {n[:34]}={h} [{src}]', ok)
    else: chk(f'height source {n[:34]}={h} [{src}]', hs(txt,h))
Q=[('Tiana refurb + Dec 2026','wdw_magic-kingdom__tianas-bayou-adventure','temporarily close for routine refurbishment on November 2 and is expected to reopen in December 2026'),
('Pirates refurb Jan 11, 2027','wdw_magic-kingdom__pirates-of-the-caribbean','closed for refurbishment beginning January 11, 2027, and will return near the end of the year'),
('Jingle Cruise limited time','wdw_magic-kingdom__jingle-cruise','Jungle Cruise has been transformed into the jolly Jingle Cruise for a limited time'),
('Jungle Cruise returns early next year','wdw_magic-kingdom__jingle-cruise','will return early next year'),
('Glimmering Greenhouses dates','wdw_epcot__glimmering-greenhouses','From November 27, 2026 to January 6, 2027'),
('Glimmering Greenhouses lights','wdw_epcot__glimmering-greenhouses','greenhouses decorated with dazzling lights'),
('Guardians seasonal songs dates','wdw_epcot__guardians-of-the-galaxy-cosmic-rewind','from November 25, 2026, to January 6, 2027'),
('Saucers holiday tunes dates','wdw_hollywood-studios__alien-swirling-saucers','From November 4 to January 6'),
('RnRC holiday tracks dates','wdw_hollywood-studios__rock-and-roller-coaster-starring-muppets','From November 4, 2026, to January 6, 2027, The Electric Mayhem is bringing 4 new holiday-inspired tracks'),
('Mission SPACE Orange 44 / Green 40','wdw_epcot__mission-space','44” and taller'),
('Mission SPACE Green 40','wdw_epcot__mission-space','40” and taller'),
('Soarin two films listed (Across America)','wdw_list_epcot',"Soarin' Across America"),('Soarin Around the World listed','wdw_list_epcot',"Soarin' Around the World"),
('Main Street Vehicles 9-4 on Nov 30','wdw_list_magic-kingdom','9:00 AM to 4:00 PM'),
('Rider Switch take turns','wdw_rider-switch','take turns'),('Rider Switch most attractions','wdw_rider-switch','Rider Switch is available at most attractions'),
('Child Swap wording','uo-park-services','wait in a designated area along with any children who are unable or unwilling to participate'),
('JPRA reopens Dec 17','uo-ride-jurassic-park-river-adventure','will now reopen on December 17, 2026'),
('Monsters Dec 11-15','uo-park-hours','Monsters Unchained: December 11, 2026 - December 15, 2026'),
('Fyre Drill Jan 25-Feb 4','uo-park-hours','Fyre Drill: January 25th, 2027 - February 4th, 2027'),
('Popeye Jan 9-Feb 2','uo-park-hours',"Popeye & Bluto's Bilge-Rat Barges: January 9, 2027 - February 2, 2027"),
('Forbidden Journey Feb 8-19','uo-park-hours','Harry Potter and the Forbidden Journey™: February 8, 2027 - February 19, 2027'),
('Volcano Bay April 1, 2027','uo-park-hours','planned reopening on or before April 1, 2027'),
('Minion Mayhem stationary seat','uo-heights','Persons under 40" (102cm) must experience this attraction from an adjacent stationary seat'),
('Pteranodon 36-56','uo-heights','is designed for children 36"–56"'),
('Hogwarts Express Park-to-Park','uo-list-usf','Park-to-Park admission ticket'),
('USF list = 16 results incl. 4 non-rides','uo-list-usf','16 of 16 Results'),('IOA list = 23 results','uo-list-ioa','23 of 23 Results'),
('F&F not on USF list','uo-list-usf',None),
('LEGOLAND over 50 rides and attractions','ll-rides','over 50 LEGOLAND Florida rides and attractions'),
('LEGOLAND NINJAGO 11/30-12/18','ll-closures','LEGO® NINJAGO® The Ride (11/30 - 12/18)'),('LEGOLAND Dragon 11/30-12/18','ll-closures','The Dragon (11/30 - 12/18)'),
('LEGOLAND Battle starting 11/2','ll-closures','Battle of Bricksburg (Starting 11/2)'),('LEGOLAND DUPLO Tractor starting 11/2','ll-closures','DUPLO® Tractor  (Starting 11/2)'.replace('\xa0',' ')),
('LEGOLAND Pirate River Quest closed','ll-closures','Pirate River Quest'),('LEGOLAND may close without notice','ll-closures','Additional attractions may be closed without notice'),
('LEGOLAND water park closed for season','ll-closures','Closed for the Season'),
('KPT height chart 30','ll-heights','Kid Power Towers\nMinimum rider height is 30 inches'),('KPT ride page 38','ll-ride-kid-power-towers','Minimum rider height is 38 inches'),
('AQUAZONE 40-52 with responsible rider 14+','ll-rides','Guests between 40 - 52 inches must be accompanied by a responsible rider 14 years of age or older'),
('Driving School ages 6-13','ll-heights','Ages 6-13'),('Jr Driving School ages 3-5','ll-heights','Ages 3-5'),('Royal Joust ages 4-12','ll-heights','All riders must be between ages 4 - 12'),
('SeaWorld Infinity Falls closed annual maintenance','sw-rides','Closed for Annual Maintenance'),
('SeaWorld Abby closed (list card)','sw-rides',"Abby's Flower Tower\nJust a sprinkle of magic from Abby Cadabby’s wand will send you up, up, up in colorful flower pots aboard Abby’s Flower Tower!\nClosed for Annual Maintenance"),
('SEAQuest opening 2027','sw-rides','Opening in 2027'),('SeaWorld additional fees may apply','sw-rides','*additional fees may apply'),
('Grover 38-41 with companion','sw-ride-grover','Guests between 38 inches tall and 41 inches tall must be accompanied by a supervising companion'),
('Abby 42 or companion','sw-ride-abbys','at least 42 inches tall or accompanied by a supervising companion'),('Cookie Drop 48 or companion','sw-ride-cookie-drop','at least 48 inches tall or accompanied by a supervising companion'),
('Slimey 42 or companion','sw-ride-slimeys','at least 42 inches tall or accompanied by a supervising companion'),('Elmo 36 or companion','sw-ride-elmo','at least 36 inches tall or accompanied by a supervising companion'),
('Carousel under 42 companion','sw-ride-carousel','Guests under 42 inches tall must be accompanied by a supervising companion'),
('Universal dates subject to change','uo-park-hours','Dates are subject to change'),
]
for n,k,ph in Q:
    if ph is None: chk(n, 'Fast & Furious' not in off(k) and 'Rip Ride' not in off(k)); continue
    chk(n, ph in off(k), k)
chk('derived: 38-inch child 20 of 23 at MK', sum(1 for r in D if r[0]=='Magic Kingdom' and r[2]<=38)==20 and '20 of Magic Kingdom' in body)
chk('derived: 38-inch child 5 of 9 at HS', sum(1 for r in D if r[0]=='Hollywood Studios' and r[2]<=38)==5)
lk=lambda p:sum(1 for r in D if r[0]==p and 30<=r[2]<=38)
chk('derived: LEGOLAND most 30-38 rides (10)', lk('LEGOLAND Florida')==10 and all(lk(p)<10 for p in PARKS if p!='LEGOLAND Florida'))
chk('derived: 40" exact counts 3-5 at EPCOT/HS/USF/Epic', all(3<=sum(1 for r in D if r[0]==p and r[2]==40)<=5 for p in ['EPCOT','Hollywood Studios','Universal Studios Florida','Epic Universe']))
chk('derived: MK most under-40, LEGOLAND 2nd', sorted(C,key=lambda p:-C[p]['u40'])[:2]==['Magic Kingdom','LEGOLAND Florida'])
chk('derived: IOA and SeaWorld most 48+ (5 each)', C['Islands of Adventure']['need48']==5==C['SeaWorld Orlando']['need48'] and max(c['need48'] for c in C.values())==5)
chk('derived: HS fewest no-min at WDW', min(['Magic Kingdom','EPCOT','Hollywood Studios','Animal Kingdom'],key=lambda p:C[p]['nomin'])=='Hollywood Studios')
chk('derived: 44 opens all EPCOT + AK', C['EPCOT']['at44']==C['EPCOT']['total'] and C['Animal Kingdom']['at44']==C['Animal Kingdom']['total'])
chk('derived: LEGOLAND 5 closed now', C['LEGOLAND Florida']['closed']==5)
for i,(n,ok,inf) in enumerate(R):
    if i==n1: print('-- pass 2 --')
    print('PASS' if ok else 'FAIL',n,inf)
print('pass1 fails',sum(not ok for n,ok,i in R[:n1]),'| pass2 fails',sum(not ok for n,ok,i in R[n1:]),'| checks',len(R))
sys.exit(any(not ok for n,ok,i in R))
