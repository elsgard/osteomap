"""Smoke test for src/region-mapper.html.

Runs the page in headless Chromium and checks the main data paths:
default template, sample data, CSV (comma and semicolon), SQLite and Excel (need
internet for sql.js / SheetJS from cdnjs), drawing a region, downloads in
standalone mode and the clipboard fallback when embedded in an iframe.

    pip install playwright && playwright install chromium
    python tests/smoke_test.py            # from the repo root
    CHROME=/usr/bin/google-chrome PROXY=http://host:port python tests/smoke_test.py
"""
import os, sys, pathlib, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGE = (ROOT / "src" / "region-mapper.html").as_uri()
S = ROOT / "samples"
fails = []

def check(name, cond, info=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  ({info})" if info else ""))
    if not cond:
        fails.append(name)

with sync_playwright() as p:
    kw = {"args": ["--no-sandbox"]}
    if os.environ.get("CHROME"): kw["executable_path"] = os.environ["CHROME"]
    if os.environ.get("PROXY"): kw["proxy"] = {"server": os.environ["PROXY"]}
    b = p.chromium.launch(**kw)
    pg = b.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(PAGE); pg.wait_for_timeout(500)

    n = pg.locator("#chips button").count()
    check("default template has 9 fish regions", n == 9, str(n))

    pg.click("#sample"); pg.wait_for_timeout(200)
    check("sample data maps", "89% mapped" in pg.inner_text("#sum"), pg.inner_text("#sum"))

    pg.set_input_files("#csvIn", str(S / "fish_nisp_aggregated.csv")); pg.wait_for_timeout(200)
    check("comma CSV loads", "85 rows" in pg.inner_text("#dInfo"), pg.inner_text("#dInfo"))
    check("NISP column auto-detected", pg.input_value("#cN") == "nisp")

    pg.set_input_files("#csvIn", str(S / "fish_nisp_semicolon.csv")); pg.wait_for_timeout(200)
    check("semicolon CSV + Swedish headers", pg.input_value("#cN") == "Antal" and pg.input_value("#cEl") == "Element",
          pg.input_value("#cN") + "/" + pg.input_value("#cEl"))

    pg.set_input_files("#dbIn", str(S / "fish_specimens.sqlite"))
    try:
        pg.wait_for_function("document.querySelector('#sqlMsg').textContent.includes('rows loaded')", timeout=20000)
        check("SQLite opens and picks fauna_flat view", pg.input_value("#tbl") == "fauna_flat", pg.input_value("#tbl"))
        check("SQLite rows counted (no NISP column)", pg.input_value("#cN") == "\u0000rows")
        check("SQLite totals match CSV", "939 NISP" in pg.inner_text("#sum"), pg.inner_text("#sum"))
    except Exception:
        msg = pg.inner_text("#sqlMsg")
        if "Could not load" in msg:
            print("SKIP SQLite path: sql.js could not be fetched from cdnjs (no internet?)")
        else:
            check("SQLite path", False, msg)

    pg.click("#mDraw"); bb = pg.locator("#svg").bounding_box()
    for x, y in [(0.80, 0.05), (0.95, 0.05), (0.95, 0.2)]:
        pg.mouse.click(bb["x"] + bb["width"] * x, bb["y"] + bb["height"] * y)
    pg.click("#fNew"); pg.wait_for_timeout(100)
    check("drawing adds a region", pg.locator("#chips button").count() == 10)
    pg.click("#undo"); pg.wait_for_timeout(100)
    check("undo removes it", pg.locator("#chips button").count() == 9)

    pg.set_input_files("#xlsIn", str(S / "fish_nisp.xlsx"))
    try:
        pg.wait_for_function("document.querySelector('#dInfo').textContent.includes('Fauna')", timeout=20000)
        check("Excel opens first sheet", pg.input_value("#cN") == "NISP" and "939 NISP" in pg.inner_text("#sum"), pg.inner_text("#sum"))
    except Exception:
        print("SKIP Excel path: SheetJS could not be fetched from cdnjs (no internet?)")
        pg.click("#dlgX") if pg.locator("#dlg[open]").count() else None
        pg.set_input_files("#csvIn", str(S / "fish_nisp_aggregated.csv")); pg.wait_for_timeout(200)

    # standalone page (not in an iframe): exports are real downloads
    for btn, ext in [("#png", ".png"), ("#svgBtn", ".svg"), ("#cpCsv", ".csv"), ("#cpTpl", ".json")]:
        try:
            with pg.expect_download(timeout=5000) as d:
                pg.click(btn)
            name = d.value.suggested_filename
            check(f"download {ext}", name.endswith(ext), name)
        except Exception as e:
            check(f"download {ext}", False, str(e)[:80])

    # hand-checkable example, see docs/scientific-validation.md section 6
    pg.set_input_files("#csvIn", str(S / "validation_example.csv")); pg.wait_for_timeout(200)
    check("validation: filter preset to perch", pg.input_value("#vF") == "perch", pg.input_value("#vF"))
    with pg.expect_download() as d:
        pg.click("#cpCsv")
    import csv as _csv
    got = {r["region"]: (float(r["nisp"]), float(r["percent"] or 0)) for r in _csv.DictReader(open(d.value.path(), encoding="utf-8-sig"))}
    want = {"Jaws & suspensorium": (17, 23.61), "Opercular series": (5, 6.94),
            "Abdominal vertebrae & ribs": (20, 27.78), "Caudal vertebrae": (30, 41.67), "Pectoral girdle": (0, 0)}
    for k, (n, p) in want.items():
        g = got.get(k, (None, None))
        check(f"validation: {k}", g[0] == n and abs(g[1] - p) < 0.01, str(g))
    check("validation: scale unmapped", got.get("(not mapped)", (None,))[0] == 10, str(got.get("(not mapped)")))

    # embedded (as on claude.ai): same file inside an iframe falls back to clipboard/dialog
    frame_page = b.new_page()
    wrap = pathlib.Path(tempfile.mkdtemp()) / "embed.html"
    wrap.write_text(f'<iframe src="{PAGE}" style="width:1200px;height:800px"></iframe>')
    frame_page.goto(wrap.as_uri())
    frame_page.wait_for_timeout(800)
    fr = frame_page.frames[1]
    check("embedded mode keeps copy buttons", fr.inner_text("#cpCsv") == "Copy results CSV", fr.inner_text("#cpCsv"))

    check("no page errors", not errors, "; ".join(errors))
    b.close()

sys.exit(1 if fails else 0)
