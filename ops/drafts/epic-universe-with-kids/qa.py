"""Dual QA for the Epic Universe with kids draft (2026-12-14).
Pass 1 = author checks (links resolve, anchors short, format, Amazon tag). Pass 2 = independent fact/policy/brand checks vs official/ pages (accessed 2026-12-14)."""
import re,urllib.request,sys,json
t=open('post.md').read(); fm,body=t.split('---',2)[1:]; links=re.findall(r'\[([^\]]+)\]\(([^)]+)\)',body); R=[]
def chk(p,name,ok,info=''): R.append((p,name,bool(ok),info))
# PASS 1 — author: links, anchors, format, tag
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
chk(1,'internal links have trailing slash', all(h.endswith('/') for a,h in links if h.startswith('/')))
ex=re.search(r'excerpt: "(.*)"',fm).group(1); chk(1,f'excerpt <=170 chars ({len(ex)})', len(ex)<=170)
ti=re.search(r'title: "(.*)"',fm).group(1); chk(1,f'title <=90 chars ({len(ti)})', len(ti)<=90)
chk(1,'title has primary query', 'Epic Universe with Kids' in ti)
# PASS 2 — independent facts / policy / brand
chk(2,'disclosure is first block and before first affiliate link', body.strip().startswith('> Heads up') and body.find('affiliate-disclosure')<body.find('amazon.com'))
nf=sum('/rides/for/epic-universe' in h for a,h in links); chk(2,'links ride finder Epic >=5', nf>=5, nf)
chk(2,'links park chooser /parks/', any(h=='/parks/' for a,h in links))
chk(2,'links /deals/', any(h=='/deals/' for a,h in links))
chk(2,'links park page', any(h=='/parks/epic-universe/' for a,h in links))
chk(2,'links ranked guide + 1-day plan (cannibalization mgmt)', any('rides-ranked-guide' in h for a,h in links) and any('1-day-plan' in h for a,h in links))
chk(2,'no first-person lore / invented visits', not re.search(r"\b(I|I've|I'm|my kids|our kids|our son|our daughter|when we went|we visited|we rode|our trip|last time we)\b",body))
chk(2,'no prices', not re.search(r'\$\d',body))
chk(2,'no Genie+ / Lightning Lane (wrong resort)', not re.search(r'Genie|Lightning Lane',body))
H={"Yoshi's Adventure":34,"Mario Kart":40,"Mine-Cart Madness":40,"Hiccup's Wing Gliders":40,"Battle at the Ministry":40,"Curse of the Werewolf":40,"Stardust Racers":48,"Dragon Racer's Rally":48,"Monsters Unchained":48}
heights=open('official/uo-heights.txt').read().replace('’',"'")
for r,h in H.items():
    chk(2,f'official height page {r}={h}', re.search(re.escape(r)+r'[^\n]*\n[^\n]*'+str(h)+r'["”]',heights,re.I))
RP={"Yoshi's Adventure":'yoshis-adventure',"Mario Kart":'mario-kart-bowsers-challenge',"Mine-Cart Madness":'mine-cart-madness',"Hiccup's Wing Gliders":'hiccups-wing-gliders',"Battle at the Ministry":'harry-potter-and-the-battle-at-the-ministry',"Curse of the Werewolf":'curse-of-the-werewolf',"Stardust Racers":'stardust-racers',"Dragon Racer's Rally":'dragon-racers-rally',"Monsters Unchained":'monsters-unchained-the-frankenstein-experiment'}
for r,s in RP.items():
    chk(2,f'official ride page {r}={H[r]}', re.search(rf'Minimum Height {H[r]}["”]',open(f'official/ride-{s}.txt').read()))
for s in ['constellation-carousel','fyre-drill']:
    chk(2,f'official ride page {s} no minimum', re.search(r'No (Minimum )?Height( Requirement)?',open(f'official/ride-{s}.txt').read()))
glance=body.split('## Epic Universe Ride Heights at a Glance')[1].split('## ')[0]
for r,h in H.items(): chk(2,f'glance lists {r} under {h} in', re.search(rf'\*\*{h} inches[^\n]*{re.escape(r)}',glance))
chk(2,'glance no-minimum = Carousel + Fyre Drill', re.search(r'\*\*No minimum height:\*\* Constellation Carousel and Fyre Drill',glance))
chk(2,'counts 2 / 3 / 8 / 11 consistent', all(x in body for x in ['under 34 inches can ride two','34 to 39 inches can ride three','40-inch child can ride eight','11 rides']))
ph=open('official/uo-park-hours.txt').read()
chk(2,'Fyre Drill closure official Jan 25-Feb 4 2027', 'Fyre Drill: January 25th, 2027 - February 4th, 2027' in ph)
chk(2,'body Fyre Drill closure dates', body.count('January 25 to February 4, 2027')>=3)
chk(2,'Epic: only Fyre Drill on closures list', len(re.findall(r'Universal Epic Universe [^\n]*',ph))==1 and 'Universal Epic Universe Fyre Drill' in ph)
chk(2,'JPRA Jan 27, 2027 official + body', 'Jurassic Park River Adventure: Reopening January 27, 2027' in ph and 'January 27, 2027' in body)
chk(2,'Volcano Bay closure official + mentioned', 'on or before April 1, 2027' in ph and 'on or before April 1, 2027' in body)
hol=open('official/uo-holidays.txt').read()
chk(2,'holiday dates official', 'Nov. 14, 2026-Jan. 3, 2027' in hol and 'November 14, 2026 to January 3, 2027' in body)
chk(2,'Snoggletog + SNW decor official', 'Snoggletog at How to Train Your Dragon – Isle of Berk' in hol and 'festive décor at SUPER NINTENDO WORLD' in hol)
sv=open('official/uo-theme-park-services.txt').read()
chk(2,'free queue lockers Hiccup/Monsters/Stardust official', all(x in sv for x in ['Hiccup’s Wing Gliders','Monster’s Unchained','Stardust Racers']))
chk(2,'Family Care Center by Ministry official', 'Family Care Center located adjacent to The Wizarding World' in sv)
rs=open('official/uo-rider-safety.txt').read()
chk(2,'Stardust metal detector official', 'Stardust Racers, Jurassic World VelociCoaster' in rs and 'metal detector' in rs)
chk(2,'infant list official (Astronomica, Cirque, Untrainable Dragon, Viking)', re.search(r'Universal Epic Universe Astronomica\nLe Cirque Arcanus\nThe Untrainable Dragon\nViking Training Camp',rs))
for s in ['constellation-carousel','fyre-drill']: chk(2,f'{s} no hand-held infants official','Hand-held infants are not permitted' in open(f'official/ride-{s}.txt').read())
tk=open('official/uo-park-tickets.txt').read()
chk(2,'P2P incl Epic + Express Unlimited not at Epic official', 'including Universal Epic Universe' in tk and 'not applicable at Universal Epic Universe' in tk)
sh=open('official/du-epic-shows.txt').read()
chk(2,'two indoor sit-down stage shows (official blog)', 'two indoor, sit-down stage shows' in sh and 'Le Cirque Arcanus' in sh and 'The Untrainable Dragon' in sh)
chk(2,'quotes verbatim in official pages', all(q in open(f).read() for q,f in [('Soak or Be Soaked Sea Battle','official/ride-fyre-drill.txt'),('thrilling family coaster','official/ride-mine-cart-madness.txt'),('a fun coaster','official/ride-hiccups-wing-gliders.txt'),('glowing eyes and gnashing teeth','official/ride-curse-of-the-werewolf.txt'),('a world of myth and mystery','official/ride-curse-of-the-werewolf.txt')]))
chk(2,'heights dated', body.count('December 14, 2026')>=4)
chk(2,'no age-to-height mapping', not re.search(r'\b\d+[- ]year[- ]olds? (can|are usually|typically)',body))
chk(2,'no crowd/wait predictions', not re.search(r'shortest (line|wait)|least crowded|crowds are (lower|lighter)|minute wait',body,re.I))
chk(2,'no Disney trademarks / wrong-resort names', not re.search(r'Mickey|Disney World rides|Magic Kingdom',body))
for p in (1,2):
    print(f'== QA PASS {p}')
    for q,n,ok,i in R:
        if q==p: print('PASS' if ok else 'FAIL',n,i)
f=[x for x in R if not x[2]]; print('fails',len(f), 'of', len(R)); sys.exit(bool(f))
