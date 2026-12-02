# CEO review patches, 2026-11-30 (Sanity drafts only)

Do not publish these until Bennett approves a production deploy.

## Drafts touched
- `drafts.blogPost-how-many-rides-orlando-theme-parks` — already existed; body patched in place (hero kept, still unpublished). Amazon search links replaced with catalog `/dp/` ASINs and tag `pyp-heights-20`. Exact Associates disclosure added beside those links. Sky Tower sentence notes the official rides list marks it temporarily closed.
- `drafts.UzjbPEJ4gI65TQn8dT7z98` — new. Marks Antarctica: Empire of the Penguin closed, because it is gone from SeaWorld's official rides page (https://seaworld.com/orlando/rides/, checked November 30, 2026).

## Not changed
- Sky Tower height or closed flag. Official sources disagree (ride page: no height limit and no closure; rides list: temporarily closed and 48"). Sanity already has height 0 and isClosed true. The earlier "42 inches" reading was other ride cards on the same pages.
- Existing LEGOLAND drafts (`drafts.ride-legoland-kid-power-towers`, `drafts.ride-legoland-duplo-tractor`), which still match official pages.

Revert: `python3 revert.py` restores the blog draft backup and deletes only the Antarctica draft.
