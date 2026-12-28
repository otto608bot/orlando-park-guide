"""Verify all social-pack UTM URLs match ops/distribution.md approved scheme."""
import re, sys

slug = "universal-studios-florida-with-kids-rides-by-height"
txt = open("social-pack.md").read()
urls = re.findall(r"https://planyourpark\.com/blog/[^\s)]+", txt)
expected = {
    f"https://planyourpark.com/blog/{slug}/?utm_source={src}&utm_medium=social&utm_campaign=evergreen-2026-12&utm_content={slug}"
    for src in ("facebook", "instagram", "pinterest")
}
found = set(urls)
for u in sorted(found):
    print("OK:" if u in expected else "BAD:", u)
assert found == expected, f"Mismatch! missing={expected - found}, extra={found - expected}"
print("ALL 3 UTM LINKS VERIFIED (facebook, instagram, pinterest)")
