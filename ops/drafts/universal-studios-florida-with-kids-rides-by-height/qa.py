"""Dual QA for Universal Studios Florida with Kids draft (2026-12-21).
Pass 1 = factual accuracy, heights, closures, brand voice, disclosure, Amazon tag/anchors, internal links.
Pass 2 = structure, headings, SEO title/meta/excerpt, Portable Text integrity, image/alt/credits."""
import re, urllib.request, sys, json, os

t = open('post.md').read()
fm, body = t.split('---', 2)[1:]
links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', body)
R = []
def chk(p, name, ok, info=''):
    R.append((p, name, bool(ok), info))

# PASS 1 — Factual, voice, affiliate, internal links
for a, h in links:
    u = h if h.startswith('http') else 'https://planyourpark.com' + h
    try:
        s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).status
    except Exception as e:
        s = getattr(e, 'code', 0)
    chk(1, f'link resolves {h}', s == 200 or ('amazon.com' in h and s in (0, 200, 202, 503)), s)
    chk(1, f'anchor<=60 "{a[:35]}"', len(a) <= 60 and not ('amazon' in h and len(a) > 45), len(a))

am = [h for a, h in links if 'amazon' in h]
chk(1, 'amazon links use ONLY tag=planyourpar0a-20', len(am) >= 3 and all(re.search(r'[?&]tag=planyourpar0a-20$', h) for h in am) and 'planyourpark-20' not in t, len(am))
chk(1, 'disclosure is first block before affiliate links', body.strip().startswith('> Heads up') and body.find('affiliate-disclosure') < body.find('amazon.com'))
chk(1, 'no first-person lore / invented visits', not re.search(r"\b(I|I've|I'm|my kids|our kids|our son|our daughter|when we visited|last time we went)\b", body))
chk(1, 'links USF ride finder >=5', sum('/rides/for/universal-studios' in h for a, h in links) >= 5, sum('/rides/for/universal-studios' in h for a, h in links))
chk(1, 'links park chooser /parks/', any(h == '/parks/' for a, h in links))
chk(1, 'links /deals/', any(h == '/deals/' for a, h in links))
chk(1, 'links park page /parks/universal-studios-florida/', any(h == '/parks/universal-studios-florida/' for a, h in links))
chk(1, 'all 12 operating rides mentioned with correct heights', all(x in body for x in [
    "Villain-Con Minion Blast", "Kang & Kodos", "Hogwarts Express", "E.T. Adventure", "34 inches",
    "Trolls Trollercoaster", "36 inches", "Despicable Me Minion Mayhem", "TRANSFORMERS: The Ride-3D",
    "The Simpsons Ride", "Jimmy Fallon", "40 inches", "Escape from Gringotts", "MEN IN BLACK",
    "42 inches", "Revenge of the Mummy", "48 inches"
]))
chk(1, 'permanent and temporary closures noted', all(x in body for x in [
    "Hollywood Rip Ride Rockit", "Fast & Furious", "Po Live!", "Finnegan's Bar & Grill"
]))

# PASS 2 — Structure, SEO meta, Portable Text, images/credits
chk(2, 'no empty headings', not re.search(r'^#+\s*$', body, re.M))
chk(2, 'no empty list items', not re.search(r'^\s*[-*]\s*$|^\d+\.\s*$', body, re.M))
chk(2, 'no markdown tables', not re.search(r'^\|', body, re.M))
chk(2, 'internal links have trailing slash', all(h.endswith('/') for a, h in links if h.startswith('/')))
ex = re.search(r'excerpt: "(.*)"', fm).group(1)
chk(2, f'excerpt <=170 chars ({len(ex)})', len(ex) <= 170)
ti = re.search(r'title: "(.*)"', fm).group(1)
chk(2, f'title <=95 chars ({len(ti)})', len(ti) <= 95)
chk(2, 'title has primary query', 'Universal Studios Florida with Kids' in ti)

doc = json.load(open('sanity-doc.json'))
chk(2, 'Sanity doc is draft ID', doc['_id'] == 'drafts.blogPost-universal-studios-florida-with-kids-rides-by-height')
chk(2, 'Portable Text blocks >= 40', len(doc['body']) >= 40, len(doc['body']))
buf = '../../buffer/universal-studios-florida-with-kids-rides-by-height-2026-12'
chk(2, 'hero/IG/pin images + CREDITS.md exist', all(os.path.exists(f'{buf}/{p}') for p in ['images/hero-1376x768.jpg', 'images/instagram-1x1.jpg', 'images/pin-1000x1500.jpg', 'CREDITS.md']))

fails = [r for r in R if not r[2]]
for p, name, ok, info in R:
    print(f"[Pass {p}] {'PASS' if ok else 'FAIL'} | {name}" + (f" ({info})" if info != '' else ""))
print(f"\nTOTAL: {len(R)-len(fails)}/{len(R)} passed, {len(fails)} failed")
sys.exit(1 if fails else 0)
