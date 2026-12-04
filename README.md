# Skeletal Region Mapper

Shade a skeleton picture by the share of NISP in each body region.

Open `src/region-mapper.html` in a browser. It starts with a schematic perch. Click **Sample data** to see it work,
or load your own CSV export (columns like `taxon, context, element, nisp`) or a SQLite database.

- **Regions:** select one to rename it or edit its element list (one name per line, `*` = anything). Use **Draw** to outline new regions.
- **Not mapped:** element names in your data that no region claims. Select a region and press **Add**.
- **Save:** "Picture to save" (PNG), "Copy results CSV", "Copy template" (picture + outlines + element lists, reusable).

Everything runs in your browser; no data is uploaded.

For developers and Claude Code: start with `CLAUDE.md`.
