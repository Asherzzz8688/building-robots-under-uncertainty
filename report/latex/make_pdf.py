"""Build the LaTeX edition of the report: export the figures, typeset with Tectonic, check the layout.

Run:  python3 report/latex/make_pdf.py [--png DIR] [--no-figures]
Needs Tectonic (brew install tectonic); its first run downloads the LaTeX packages it uses.
Writes report/latex/Building robots under uncertainty.pdf and prints the page count, the page where
the back matter (references, appendix) starts, and any overfull lines Tectonic reported.
With --png, also writes one PNG per page into DIR (macOS Quick Look), for checking the layout by eye.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
TEX = HERE / "report.tex"
PDF = HERE / "Building robots under uncertainty.pdf"
BODY_PAGES = 4


def main():
    if "--no-figures" not in sys.argv:
        subprocess.run([sys.executable, str(HERE / "export_figures.py")], check=True)
    run = subprocess.run(["tectonic", "-X", "compile", "--keep-logs", TEX.name], cwd=HERE,
                         capture_output=True, text=True)
    if run.returncode != 0:
        print(run.stdout[-4000:], run.stderr[-4000:])
        sys.exit("tectonic failed")
    shutil.move(HERE / "report.pdf", PDF)
    log = (HERE / "report.log").read_text(errors="replace")
    over = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\) .*?lines? (\d+)", log)
    under = len(re.findall(r"Underfull \\hbox", log))
    floats = len(re.findall(r"Float too large|Too many unprocessed floats", log))

    from pypdf import PdfReader, PdfWriter
    r = PdfReader(str(PDF))
    texts = [p.extract_text() or "" for p in r.pages]
    back = next((i + 1 for i, t in enumerate(texts) if re.search(r"^References", t, re.M)), None)
    print(f"{PDF.name}: {len(r.pages)} pages; references and appendix start on page {back}"
          f" ({'body fits' if back == BODY_PAGES + 1 else f'body should be {BODY_PAGES} pages'})")
    print(f"overfull lines: {len(over)}" + (f" (worst {max(float(o[0]) for o in over):.1f}pt, at lines "
          + ", ".join(o[1] for o in over) + ")" if over else "")
          + f"; underfull lines: {under}; float warnings: {floats}")
    for f in ("report.log", "report.aux", "report.out"):
        (HERE / f).unlink(missing_ok=True)
    if "--png" in sys.argv:
        # Quick Look renders pages as a viewer shows them (sips draws some pages on a black background)
        out = Path(sys.argv[sys.argv.index("--png") + 1])
        out.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(r.pages):
            w = PdfWriter()
            w.add_page(page)
            one = out / f"p{i + 1:02d}.pdf"
            w.write(str(one))
            subprocess.run(["qlmanage", "-t", "-s", "1600", "-o", str(out), str(one)], capture_output=True)
            (out / f"{one.name}.png").replace(one.with_suffix(".png"))
            one.unlink()

if __name__ == "__main__":
    main()
