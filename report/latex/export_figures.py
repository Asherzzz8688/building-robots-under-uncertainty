"""Export the report's figures as vector PDFs for the LaTeX paper.

The figures are drawn once, by the fig_* functions in report/build_report.py (the web page uses the same
functions), so a number changed there changes both versions. Here each SVG is set in Libertinus Sans, the
sans of the paper's Libertinus family, and printed by the installed Chrome to a PDF the size of the drawing.

Run:  python3 report/latex/export_figures.py
Writes report/latex/figures/*.pdf, one per entry in FIGURES.
"""
from __future__ import annotations

import base64
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import build_report as br  # noqa: E402  (builds the web page's text on import; harmless)

COLUMN_IN, PAGE_IN = 3.4, 7.06   # about the paper's column and text widths; LaTeX scales to them exactly
FIGURES = [  # (file name, drawing function, printed width)
    ("fig1-anatomy", br.fig_anatomy, COLUMN_IN),
    ("fig2-stages", br.fig_stages, COLUMN_IN),
    ("fig3-provenance", br.fig_provenance, COLUMN_IN),
    ("fig4-ocean", br.fig_ocean, COLUMN_IN),
    ("fig5-speed", br.fig_speed, COLUMN_IN),
    ("fig6-value", br.fig_value, COLUMN_IN),
    ("fig7-sweep", br.fig_sweep, COLUMN_IN),
    ("fig8-map", br.fig_map, PAGE_IN),
]
TEXT_SCALE = 1.08   # Libertinus Sans is narrower than Inter, the web font the labels were spaced for

FONTS = HERE / "fonts"


def font(name: str) -> str:
    """The font as a data URI: a page Chrome opens from a string may not load fonts from file:// paths."""
    return "data:font/otf;base64," + base64.b64encode((FONTS / name).read_bytes()).decode()


CSS = f"""
@font-face{{font-family:LSans;src:url({font('LibertinusSans-Regular.otf')});font-weight:100 550}}
@font-face{{font-family:LSans;src:url({font('LibertinusSans-Bold.otf')});font-weight:551 900}}
@font-face{{font-family:LSans;src:url({font('LibertinusSans-Italic.otf')});font-style:italic}}
html,body{{margin:0;padding:0;background:#fff}}
svg{{display:block;overflow:visible}}
svg text{{font-family:LSans,sans-serif;fill:#16181d;font-variant-numeric:lining-nums tabular-nums}}
"""


def scale_text(svg: str) -> str:
    return re.sub(r"font-size:([\d.]+)px", lambda m: f"font-size:{float(m.group(1)) * TEXT_SCALE:.2f}px", svg)


def main():
    out = HERE / "figures"
    out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page()
        for name, fn, width_in in FIGURES:
            svg = scale_text(fn())
            w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
            hin = width_in * h / w
            svg = svg.replace("<svg ", f'<svg width="{width_in}in" height="{hin:.4f}in" ', 1)
            pg.set_content(f"<!DOCTYPE html><html><head><style>{CSS}</style></head><body>{svg}</body></html>")
            pg.evaluate("Promise.all([document.fonts.load('10px LSans'), document.fonts.load('bold 10px LSans')])")
            assert pg.evaluate("document.fonts.check('10px LSans')"), "Libertinus Sans did not load"
            pg.pdf(path=str(out / f"{name}.pdf"), width=f"{width_in}in", height=f"{hin + 0.01:.4f}in",
                   print_background=True, page_ranges="1")
            print(f"{name}.pdf  {width_in} x {hin:.2f} in")
        b.close()


if __name__ == "__main__":
    main()
