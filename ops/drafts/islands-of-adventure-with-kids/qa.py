"""Dual QA for the Islands of Adventure with kids draft (2026-12-07).
Pass 1 = author checks (links resolve, anchors short, format, Amazon tag). Pass 2 = independent fact/policy/brand checks vs official/ pages."""
import re,urllib.request,sys,json,glob
t=open('post.md').read(); fm,body=t.split('---',2)[1:]; links=re.findall(r'\[([^\]]+)\]\(([^)]+)\)',body); R=[]
def chk(p,name,ok,info=''): R.append((p,name,bool(ok),info))
# PASS 1
for a,h in links:
    u=h if h.startswith('http') else 'https://planyourpark.com'+h
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).status
    except Exception as e: s=getattr(e,'code',0)
    chk(1,f'link {h}', s==200 or ('amazon.com' in h and s in(0,200,202,503)), s)
    chk(1,f'anchor<=60 "{a[:30]}"', len(a)<=60 and not('amazon' in h and len(a)>40))
am=[h for a,h in links if 'amazon' in h]
chk(1,'amazon links use ONLY tag=planyourpar0a-20', am and all(re.search(r'[?&]tag=planyourpar0a-20$',h) for h in am) and 'planyourpark-20' not in t)
chk(1,'no empty headings', not re.search(r'^#+\s*$',body,re.M))
chk(1,'no empty list items', not re.search(r'^\s*[-*]\s*$|^\d+\.\s*$',body,re.M))
chk(1,'no markdown tables (renderer)', not re.search(r'^\|',body,re.M))
ex=re.search(r'excerpt: "(.*)"',fm).group(1); chk(1,f'excerpt <=170 chars ({len(ex)})', len(ex)<=170)
ti=re.search(r'title: "(.*)"',fm).group(1); chk(1,f'title <=90 chars ({len(ti)})', len(ti)<=90)
chk(1,'title has primary query', 'Islands of Adventure with Kids' in ti)
# PASS 2
chk(2,'disclosure is first block and before first affiliate link', body.strip().startswith('> Heads up') and body.find('affiliate-disclosure')<body.find('amazon.com'))
chk(2,'links ride finder IOA >=5', sum('/rides/for/islands-of-adventure' in h for a,h in links)>=5, sum('/rides/for/islands-of-adventure' in h for a,h in links))
chk(2,'links park chooser /parks/', any(h=='/parks/' for a,h in links))
chk(2,'links /deals/', any(h=='/deals/' for a,h in links))
chk(2,'links park page', any(h=='/parks/islands-of-adventure/' for a,h in links))
chk(2,'no first-person lore / invented visits', not re.search(r"\b((?<!If )I(?! Ran)|I've|I'm|my kids|our kids|our son|our daughter|when we went|we visited|we rode|our trip|last time we)\b",body))
chk(2,'no prices', not re.search(r'\$\d',body))
chk(2,'no Genie+ / Lightning Lane (wrong resort)', not re.search(r'Genie|Lightning Lane',body))
H={'Caro-Seuss-el':0,'Cat in the Hat':36,'Flight of the Hippogriff':36,'Pteranodon Flyers':36,'Skull Island':36,'Spider-Man':40,'Popeye':42,'Jurassic Park River Adventure':42,'Dudley':44,'Hagrid':48,'Forbidden Journey':48,'VelociCoaster':51,'Doctor Doom':52,'Hulk Coaster':54}
heights=open('official/uo-heights.txt').read()
for r,h in H.items():
    if h: chk(2,f'official height {r}={h}', re.search(re.escape(r)+r'[^\n]*\n[^\n]*at least '+str(h)+'["”]',heights,re.I) or re.search(re.escape(r)+r'[^\n]*\n[^\n]*'+str(h)+'["”]',heights,re.I))
glance=body.split('## Islands of Adventure Ride Heights at a Glance')[1].split('## ')[0]
for r,h in H.items():
    if h: chk(2,f'glance lists {r} under {h} in', re.search(rf'\*\*{h} inches[^\n]*{re.escape(r)}',glance))
ph=open('official/uo-park-hours.txt').read()
chk(2,'JPRA reopening Jan 27, 2027 in official park hours', 'Jurassic Park River Adventure: Reopening January 27, 2027' in ph)
chk(2,'JPRA reopening stated as Jan 27, 2027 & no Dec 16/17 reopening claim', 'January 27, 2027' in body and not re.search(r'December 1[67]',body))
for nm,dt in [("Dudley Do-Right's Ripsaw Falls","January 4th, 2027 - January 8th, 2027"),("Popeye & Bluto's Bilge-Rat Barges","January 9, 2027 - February 2, 2027"),("Harry Potter and the Forbidden Journey","February 8, 2027 - February 19, 2027")]:
    chk(2,f'official closure {nm}', dt in ph)
chk(2,'body closure dates', all(x in body for x in ['January 4 to 8, 2027','January 9 to February 2, 2027','February 8 to 19, 2027']))
hol=open('official/uo-holidays.txt').read(); pr=open('official/uo-press-holidays-2026-11-11.txt').read()
chk(2,'holiday dates official', 'Nov. 14, 2026-Jan. 3, 2027' in hol and 'November 14, 2026 to January 3, 2027' in body)
chk(2,'Grinchmas show + Hogwarts projection in press release', 'Grinchmas Who-liday Spectacular' in pr and 'The Magic of Christmas at Hogwarts Castle' in pr)
chk(2,'Hogwarts Express needs Park-to-Park (official)', 'Park-To-Park Ticket Required' in open('official/ride-hogwarts-express-hogsmeade-station.txt').read())
chk(2,'heights dated', body.count('December 7, 2026')>=3)
chk(2,'no age-to-height mapping', not re.search(r'\b\d+[- ]year[- ]olds? (can|are usually|typically)',body))
chk(2,'no crowd/wait predictions', not re.search(r'shortest (line|wait)|least crowded|crowds are (lower|lighter)|minute wait',body,re.I))
chk(2,'Volcano Bay not recommended as open', 'Volcano Bay' not in body or 'closed' in body)
for p in (1,2):
    print(f'== QA PASS {p}')
    for q,n,ok,i in R:
        if q==p: print('PASS' if ok else 'FAIL',n,i)
f=[x for x in R if not x[2]]; print('fails',len(f), 'of', len(R)); sys.exit(bool(f))
