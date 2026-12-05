"""Print report/report.html to PDF with the installed Chrome, after fonts and math have loaded.

Run:  python report/print_report.py [--png DIR]
Writes report/Building robots under uncertainty.pdf and prints the page count and where the appendix starts.
With --png, also writes one PNG per page into DIR (macOS sips), for checking the layout by eye.
Also writes report/page/index.html: the same page with the math already typeset and no scripts,
so the published web page needs no script to load (only the KaTeX stylesheet and fonts).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
SRC = HERE / "report.html"
PDF = HERE / "Building robots under uncertainty.pdf"
PAGE = HERE / "page" / "index.html"


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page()
        pg.goto(SRC.resolve().as_uri(), wait_until="networkidle")
        pg.wait_for_function("document.documentElement.dataset.math === 'done'", timeout=30000)
        pg.evaluate("document.fonts.ready")
        pg.emulate_media(media="print")
        pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        static = pg.evaluate("""() => {
            document.querySelectorAll('script').forEach(s => s.remove());
            return '<!DOCTYPE html>\\n' + document.documentElement.outerHTML;
        }""")
        b.close()
    PAGE.parent.mkdir(exist_ok=True)
    PAGE.write_text(static, encoding="utf-8")
    print(f"{PAGE.relative_to(HERE)}: {len(static):,} bytes, math typeset, no scripts")
    from pypdf import PdfReader, PdfWriter
    r = PdfReader(str(PDF))
    # the footer is extracted first, so look for the appendix's first heading instead of the page start
    app = next((i + 1 for i, page in enumerate(r.pages) if "A. Glossary" in (page.extract_text() or "")), None)
    print(f"{PDF.name}: {len(r.pages)} pages; appendix starts on page {app}")
    if "--png" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--png") + 1])
        out.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(r.pages):
            w = PdfWriter()
            w.add_page(page)
            one = out / f"p{i + 1:02d}.pdf"
            w.write(str(one))
            subprocess.run(["sips", "-s", "format", "png", "--resampleHeightWidthMax", "1400", str(one),
                            "--out", str(one.with_suffix(".png"))], capture_output=True)
            one.unlink()


if __name__ == "__main__":
    main()
