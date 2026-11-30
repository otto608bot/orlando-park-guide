# preview/how-many-rides-2026-11-30 — do not merge

This branch exists only so Bennett can review the unpublished post and ride-finder drafts on a free Netlify deploy preview. It combines PR 85 (affiliate update) and PR 86 (this post), plus a build-time switch that, on `CONTEXT=deploy-preview` only:

- Renders a snapshot of `drafts.blogPost-how-many-rides-orlando-theme-parks` (checked in as JSON; Netlify's token cannot read Sanity drafts live)
- Overlays snapshots of three ride drafts: Kid Power Towers (reopened), DUPLO Tractor (closed), and Antarctica: Empire of the Penguin (closed)
- Maps the post slug to tracking ID `pyp-heights-20`
- Adds `noindex` so the preview is not indexed
- Skips a second Associates disclosure if the draft body already has the exact sentence

It never activates in a production build (`CONTEXT=production`). Still, do not merge this branch. After approval, merge PR 85 and PR 86 as planned, publish the listed Sanity drafts, and run the one production build hook.
