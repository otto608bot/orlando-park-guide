"""Fetch official Walt Disney World attraction list pages (public HTML), parse each listing's type tags, height tag and today's status. Read-only. 2026-11-30."""
import re,json,subprocess
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36'
PARKS={'magic-kingdom':'Magic Kingdom Park','epcot':'EPCOT','hollywood-studios':"Disney's Hollywood Studios",'animal-kingdom':"Disney's Animal Kingdom Theme Park"}
def get(u): return subprocess.run(['curl','-sL','-m','60','-A',UA,u],capture_output=True,text=True).stdout
def text(h):
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); t=re.sub(r'<[^>]+>','\n',t)
    for a,b in [('&nbsp;',' '),('&amp;','&'),('&#39;',"'"),('&rsquo;','’'),('&quot;','"')]: t=t.replace(a,b)
    return [l.strip() for l in t.split('\n') if l.strip()]
TYPES=r'(Slow Rides|Thrill Rides|Small Drops|Big Drops|Water Rides|Spinning|Dark|Loud|Scary|Stage Shows|Live Entertainment|Streetmosphere|Character Experiences|Parades|Fireworks|Tours|Play Areas|Films|Attractions)'
if __name__=='__main__':
    out={}
    for slug,pname in PARKS.items():
        h=get(f'https://disneyworld.disney.go.com/attractions/{slug}/'); open(f'official/wdw_list_{slug}.html','w').write(h)
        L=text(h); open(f'official/wdw_list_{slug}.txt','w').write('\n'.join(L))
        items=[]
        for i,l in enumerate(L):
            if l==pname and i>0:
                name=L[i-1]; types=L[i-2] if i>1 and re.match(TYPES,L[i-2]) else ''
                tags=L[i+1] if i+1<len(L) else ''
                status=' | '.join(L[i+2:i+4])
                items.append({'name':name,'types':types,'tags':tags,'status':status})
        out[slug]=items
        print(slug,len(items),'ride-typed',sum(1 for x in items if 'Rides' in x['types'] or 'Drops' in x['types'] or 'Spinning' in x['types']))
    json.dump(out,open('official/wdw_lists_parsed.json','w'),indent=1)
