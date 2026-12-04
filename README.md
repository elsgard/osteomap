# Skeletal Region Mapper

> ⚠️ **Not yet scientifically validated.** The quantification method, region definitions and the perch drawing
> are awaiting review by a zooarchaeologist, the code awaits independent technical verification,
> and the results have not yet been checked against peer-reviewed data.
> See `docs/scientific-validation.md` and `docs/technical-verification.md`. Don't use the results in publications yet.

Shade a skeleton picture by the share of NISP in each body region.

**Use it online:** once GitHub Pages is switched on (see below), the app is at `https://<user>.github.io/<repo>/`.
It can be installed from the browser as an app and then works offline.
Locally: open `src/region-mapper.html` in a browser. It starts with a schematic perch. Click **Sample data** to see it work,
or load your own data: CSV, Excel (.xlsx/.ods) or a SQLite database, with columns like `taxon, context, element, nisp`. You can also drag files onto the page.

- **Regions:** select one to rename it or edit its element list (one name per line, `*` = anything). Use **Draw** to outline new regions.
- **Not mapped:** element names in your data that no region claims. Select a region and press **Add**.
- **Save:** picture as PNG or SVG, results as CSV, and the template (picture + outlines + element lists) as JSON to reuse later.

Everything runs in your browser; no data is uploaded.

## Publishing on GitHub Pages

1. Push this repository to GitHub.
2. Settings → Pages → Source: **GitHub Actions**.
3. Every push to `main` runs `.github/workflows/pages.yml`, which copies `src/` to the site
   (`region-mapper.html` becomes `index.html`) and the `samples/` folder alongside it.

The same HTML also runs as a claude.ai artifact. It detects that it is inside an iframe and falls back
to copy-to-clipboard instead of downloads.

For developers and Claude Code: start with `CLAUDE.md`.
