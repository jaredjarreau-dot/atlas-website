# atlas-website — notes for Claude

Static site for atlas-strategies.co (GitHub Pages, `CNAME`). **A push to `main` is live**, so only push when the user asks.

- Field Notes: posts are written in `_notes/`; `build_notes.py` rebuilds `field-notes/*.html` and `field-notes.html` **from `_notes` only**. A hand edit to a built page is overwritten on the next build: edit the source in `_notes/`.
- Test a build in a copy of the repo first (`cp -R` to the scratchpad), diff, then build here.
- Every page carries the GA tag; keep it when adding a page. Update `sitemap.xml` for new pages.
- `downloads/` holds public files (the talk slides PDF); `_drafts/` is unpublished work.
- Work on a branch, then merge to `main` only on the user's say-so.
- Check links on the live site with `curl -s -o /dev/null -w "%{http_code}"` after a deploy.
- After a push to `main` is live, run `.venv/bin/python3 indexnow_ping.py` to tell Bing and the other IndexNow engines which pages changed (it checks the key file is live first; `--dry-run` to preview).
