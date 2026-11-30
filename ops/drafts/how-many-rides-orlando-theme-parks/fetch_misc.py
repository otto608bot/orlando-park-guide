"""Fetch official pages (Universal, LEGOLAND, SeaWorld) as text. Read-only. 2026-11-30. Usage: python3 fetch_misc.py name=url ..."""
import sys,re,subprocess
from fetch_disney import text,UA
for a in sys.argv[1:]:
    n,u=a.split('=',1)
    r=subprocess.run(['curl','-sL','-m','60','-A',UA,'-H','Accept-Language: en-US','-w','\n__HTTP__%{http_code}__%{url_effective}',u],capture_output=True,text=True).stdout
    m=re.search(r'__HTTP__(\d+)__(\S+)',r); h=r.split('__HTTP__')[0]
    open(f'official/{n}.html','w').write(h)
    L=text(h); open(f'official/{n}.txt','w').write(f'SOURCE: {u}\nHTTP {m.group(1)} final={m.group(2)}\nACCESSED: 2026-11-30\n\n'+'\n'.join(L))
    print(n,m.group(1),m.group(2),len(L))
