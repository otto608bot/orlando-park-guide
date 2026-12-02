# Packing-list affiliate links (2026-12-02)

Preview only. Do not publish these Sanity drafts or merge to main without Bennett's approval.

Adds catalog ASINs for every reasonably buyable checklist item on:

- `drafts.disney-world-packing-list` (family, tracking ID `pyp-pack-20`)
- `drafts.disney-world-packing-list-kids` (kids, tracking ID `pyp-pack-kids-20`)

Hrefs stored in Sanity use `planyourpar0a-20`. The renderer swaps in the page tag. Every ASIN must stay in `web/src/config/amazon-products.ts` or `resolveAmazonHref` will drop the link.

Mid-article "Our picks" boxes were left compact and unchanged.

## Apply

```bash
# dry run (also patches the catalog file)
python3 ops/drafts/packing-list-links-2026-12-02/patch_catalog_and_apply.py

# write the two existing drafts only
python3 ops/drafts/packing-list-links-2026-12-02/patch_catalog_and_apply.py --apply
```

Requires `SANITY_API_TOKEN`. Never prints the token.
