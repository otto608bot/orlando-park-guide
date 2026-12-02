# Packing list format drafts (2026-11-30)

Rewrites the family and kids packing lists into one consistent format. **Drafts only. Do not publish until Bennett approves a deploy.**

- Pattern: short section intro, then a checklist (bold item name + one-line why-it-matters note), then an optional compact "Our picks: <theme>" box after the section heading (boxes stay in the Next.js catalog, not in these drafts).
- Every checklist item has a description. Inline Amazon links use catalog `/dp/ASIN` URLs with the fallback tag `planyourpar0a-20`; the page renderer applies the per-page tracking ID.
- Removes leftover sections: family "Order Everything on Amazon Before You Leave"; kids "Quick Checklist", the `---` separators, and the duplicate "Plan Your Disney World Trip With Kids" closer.
- Does not touch published documents or parked drafts (`drafts.disney-vs-universal-with-kids-2026`, `drafts.blogPost-orlando-theme-parks-for-families`).

```bash
python3 apply.py          # dry run
python3 apply.py --apply  # write drafts
python3 revert.py --apply # delete these drafts only
```
