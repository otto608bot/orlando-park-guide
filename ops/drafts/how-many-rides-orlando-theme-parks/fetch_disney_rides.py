"""Fetch official WDW ride pages (public HTML); save text; extract height line and closure/refurb mentions. Read-only. 2026-11-30."""
import re,json,subprocess,concurrent.futures as cf
from fetch_disney import text,UA
R={'magic-kingdom':'astro-orbiter barnstormer big-thunder-mountain-railroad buzz-lightyear-space-ranger-spin dumbo-the-flying-elephant haunted-mansion its-a-small-world jungle-cruise jingle-cruise mad-tea-party magic-carpets-of-aladdin main-street-vehicles many-adventures-of-winnie-the-pooh peter-pan-flight pirates-of-the-caribbean prince-charming-regal-carrousel seven-dwarfs-mine-train space-mountain tomorrowland-speedway tomorrowland-transit-authority-peoplemover tron-lightcycle-run under-the-sea-journey-of-the-little-mermaid walt-disney-world-railroad tianas-bayou-adventure liberty-square-riverboat swiss-family-treehouse',
'epcot':'frozen-ever-after gran-fiesta-tour-starring-three-caballeros guardians-of-the-galaxy-cosmic-rewind journey-into-imagination-with-figment living-with-the-land mission-space remys-ratatouille-adventure seas-with-nemo-and-friends soarin-across-america soarin-around-world spaceship-earth test-track journey-of-water',
'hollywood-studios':'alien-swirling-saucers mickey-minnies-runaway-railway millennium-falcon-smugglers-run rock-and-roller-coaster-starring-muppets slinky-dog-dash star-tours star-wars-rise-of-the-resistance twilight-zone-tower-of-terror toy-story-mania muppet-vision-3d',
'animal-kingdom':'avatar-flight-of-passage expedition-everest kali-river-rapids kilimanjaro-safaris navi-river-journey wildlife-express-train dinosaur triceratop-spin'}
def one(pk):
    p,s=pk; u=f'https://disneyworld.disney.go.com/attractions/{p}/{s}/'
    r=subprocess.run(['curl','-sL','-m','60','-A',UA,'-w','\n__HTTP__%{http_code}__%{url_effective}',u],capture_output=True,text=True).stdout
    m=re.search(r'__HTTP__(\d+)__(\S+)',r); code,fin=(m.group(1),m.group(2)) if m else ('?','?')
    L=text(r.split('__HTTP__')[0])
    open(f'official/wdw_{p}__{s}.txt','w').write(f'URL: {u}\nHTTP {code} final={fin}\naccessed 2026-11-30\n\n'+'\n'.join(L))
    title=L[0] if L else ''
    h=[l for l in L if re.search(r'^\d\d"|or taller|Any Height',l)][:2]
    cl=[l for l in L if re.search(r'refurb|closed|reopen|temporarily|will return|coming soon',l,re.I)][:4]
    return {'park':p,'slug':s,'http':code,'final':fin,'title':title[:70],'height':h,'closure':cl}
res=list(cf.ThreadPoolExecutor(6).map(one,[(p,s) for p,v in R.items() for s in v.split()]))
json.dump(res,open('official/wdw_rides_extract.json','w'),indent=1)
for x in res: print(x['park'][:6],x['slug'][:34].ljust(34),x['http'],'|',x['title'][:40].ljust(40),'|',x['height'],'|',[c[:80] for c in x['closure']], '' if x['final'].rstrip('/').endswith(x['slug']) else 'REDIR '+x['final'])
