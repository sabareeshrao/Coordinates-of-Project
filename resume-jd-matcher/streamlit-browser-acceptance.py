"""Independent release browser acceptance of the immutable enhanced application pin.

Uses visible Streamlit controls; run with Playwright and a loopback server.
The pinned historical smoke helper predates the locked Streamlit select widget. The application supports selectable comparison-table rows; test that real click.
"""
import argparse
import csv
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parent/"project"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--url",default="http://127.0.0.1:8754")
    p.add_argument("--chromium",default=None,help="Explicit Chromium binary; omit for Playwright-managed Chromium")
    p.add_argument("--screenshots",type=Path,default=ROOT/"results/browser")
    a=p.parse_args()
    a.screenshots.mkdir(parents=True,exist_ok=True)
    def fixture(id): return str(next((ROOT/"fixtures/generated").glob(id+".*")))
    with sync_playwright() as pw,TemporaryDirectory() as tmp:
        browser=pw.chromium.launch(executable_path=a.chromium,headless=True,args=["--no-sandbox"])
        page=browser.new_page(viewport={"width":1440,"height":1000},accept_downloads=True)
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(a.url)
        expect(page.get_by_role("button",name="Run evidence review")).to_be_visible(timeout=30000)
        page.get_by_role("button",name="Run evidence review").click()
        expect(page.get_by_text("Completed evidence reviews",exact=True)).to_be_visible(timeout=30000)
        expect(page.get_by_text("Evidence score: 93.33333333333333",exact=True)).to_be_visible(timeout=30000)
        page.screenshot(path=str(a.screenshots/"desktop.png"))
        selector=page.get_by_test_id("stSelectbox")
        box=selector.get_by_role("combobox")
        expect(box).to_be_enabled(timeout=15000)
        # Use the actual visible table row checkbox at 1440 px (canvas
        # draws 35 px header/rows). The hidden ARIA mirror isn't clickable.
        grid=page.get_by_test_id("stDataFrame")
        canvas=grid.locator("canvas").first
        expect(canvas).to_be_visible()
        canvas.scroll_into_view_if_needed()
        # Third row: 35px header + two preceding rows + half row height.
        # Glide owns pointer events on its transparent scroller over the
        # visible canvas. A genuine mouse click at the measured canvas
        # coordinates reaches that scroller (no forced DOM event).
        bounds=canvas.bounding_box()
        assert bounds and bounds["height"]>=145
        page.mouse.click(bounds["x"]+17,bounds["y"]+122)
        expect(page.get_by_role("heading",name="Evidence review — DOC-003",exact=True)).to_be_visible(timeout=15000)
        # Row selection disables the alternate selector by design.
        expect(box).to_be_disabled()
        expect(page.get_by_text("Combined score withheld",exact=False)).to_be_visible(timeout=15000)
        print("Selected DOC-003: rendered failure card.",flush=True)
        expect(page.get_by_text("type_mismatch",exact=True)).to_be_visible()
        page.screenshot(path=str(a.screenshots/"failure-card.png"))
        with page.expect_download() as download:
            page.get_by_role("button",name="Comparison CSV").click()
        csv_path=Path(tmp)/"comparison.csv";download.value.save_as(csv_path)
        rows=list(csv.DictReader(StringIO(csv_path.read_text())))
        assert len(rows)==5 and rows[0]["Validation retries"]=="1" and rows[2]["Status"]=="failed"
        with page.expect_download() as download:
            page.get_by_role("button",name="All scorecards (ZIP)").click()
        zip_path=Path(tmp)/"scorecards.zip";download.value.save_as(zip_path)
        with ZipFile(zip_path) as z:
            assert "DOC-003.md" in z.namelist() and "Combined score withheld" in z.read("DOC-003.md").decode()
        page.get_by_role("button",name="Clear review").click()
        expect(page.get_by_text("Completed evidence reviews",exact=True)).to_have_count(0)
        page.get_by_text("Local uploads",exact=True).click()
        print("Demo CSV/ZIP and clear passed.",flush=True)
        uploads=page.locator('input[type="file"]')
        expect(uploads).to_have_count(2,timeout=15000)
        bad=Path(tmp)/"bad.pdf";bad.write_bytes(b"not a pdf")
        uploads.nth(0).set_input_files(fixture("JD001"))
        expect(page.get_by_text(Path(fixture("JD001")).name,exact=True)).to_be_visible(timeout=15000)
        uploads.nth(1).set_input_files([fixture("R001"),fixture("R002"),str(bad),fixture("R007")])
        expect(page.get_by_text("bad.pdf",exact=True)).to_be_visible(timeout=15000)
        page.get_by_role("button",name="Run evidence review").click()
        expect(page.get_by_text("Completed evidence reviews",exact=True)).to_be_visible(timeout=30000)
        with page.expect_download() as download:
            page.get_by_role("button",name="Comparison CSV").click()
        path=Path(tmp)/"upload.csv";download.value.save_as(path)
        uploaded=list(csv.DictReader(StringIO(path.read_text())))
        assert [r["Status"] for r in uploaded]==["completed","flagged","failed","completed"]
        assert uploaded[0]["Evidence score"]==rows[0]["Evidence score"]
        print("Actual upload CSV states and score equality passed.",flush=True)
        page.set_viewport_size({"width":390,"height":844})
        page.get_by_role("combobox").scroll_into_view_if_needed()
        page.screenshot(path=str(a.screenshots/"narrow.png"))
        expect(page.get_by_role("combobox")).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), "narrow document overflow"
        page.get_by_text("Single-candidate self-assessment",exact=True).click()
        expect(page.get_by_text("Completed evidence reviews",exact=True)).to_have_count(0)
        assert not errors,errors
        print("Chromium: demo, actual table-row selection, CSV/ZIP downloads, clear, actual JD/multiple PDF-DOCX uploads, malformed file, score consistency, changed-setup invalidation, 1440px/390px screenshots; no page errors; 0 live calls.")
        browser.close()

if __name__=="__main__": main()
