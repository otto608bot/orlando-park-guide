"""Verify every planyourpark.com link in social-pack.md matches the approved UTM scheme (ops/distribution.md)."""
import re,sys
slug='islands-of-adventure-with-kids-rides-by-height'; camp='evergreen-2026-12'
t=open('social-pack.md').read(); urls=re.findall(r'https://planyourpark\.com/blog/[^\s)`]+',t); bad=[]
for u in urls:
    m=re.fullmatch(rf'https://planyourpark\.com/blog/{slug}/\?utm_source=(facebook|instagram|pinterest)&utm_medium=social&utm_campaign={camp}&utm_content={slug}',u)
    print('OK ' if m else 'BAD',u); bad+= [] if m else [u]
srcs={re.search(r'utm_source=(\w+)',u).group(1) for u in urls}
print('sources',sorted(srcs)); ok=not bad and srcs=={'facebook','instagram','pinterest'}; print('PASS' if ok else 'FAIL'); sys.exit(not ok)
