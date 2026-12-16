#!/usr/bin/env python3
"""Build printable copies of guides/*.md in pdf/.

Run python tools/build_pdfs.py [slug ...] or omit the slugs for all guides.
The committed copies use Markdown and xhtml2pdf. This setup uses Python
packages without a separate system renderer. The cover and footer rely on xhtml2pdf's
@frame and <pdf:pagenumber> syntax. Build dates and creation timestamps
can differ even when the text hasn't changed.

The builder tries WeasyPrint next, then Pandoc and finally ReportLab.
WeasyPrint needs system libraries such as Cairo and Pango. Pandoc must be
on PATH. ReportLab prints the Markdown as plain text.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "guides"
PDF = ROOT / "pdf"
DATA = ROOT / "data" / "projects.json"

_CSS = """
@page {
  size: a4 portrait;
  margin: 1.6cm 1.6cm 2cm 1.6cm;
  @frame footer { -pdf-frame-content: footerContent;
                  bottom: 0.7cm; margin-left: 1.6cm; margin-right: 1.6cm; height: 1cm; }
}
body { font-family: Helvetica, Arial, sans-serif; font-size: 10.5pt; color: #1b1f24; line-height: 1.42; }
h1 { color: #0a8f5a; font-size: 22pt; padding-bottom: 6px; border-bottom: 3px solid #0a8f5a; }
h2 { color: #07623e; font-size: 15pt; margin: 0 0 8px 0; padding: 6px 0 4px 0;
     border-bottom: 1px solid #cfe0d6; -pdf-keep-with-next: true; }
h3 { color: #07623e; font-size: 12.5pt; margin-top: 12px; -pdf-keep-with-next: true; }
p { margin: 6pt 0; }
p, li { page-break-inside: avoid; }
code { font-family: Consolas, monospace; background: #f2f4f7; font-size: 9pt; }
pre { background: #0d1117; color: #d6e2f0; padding: 9px; font-size: 8.5pt; page-break-inside: avoid; }
pre code { background: transparent; color: #d6e2f0; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; page-break-inside: avoid; margin: 6px 0; }
th, td { border: 1px solid #c7d0da; padding: 5px 7px; text-align: left; }
th { background: #e9f3ee; color: #07623e; }
blockquote { border-left: 3px solid #f0883e; background: #fff6ee; padding: 6px 12px; color: #5a4632; }
a { color: #0a6cc4; text-decoration: none; }
img { max-width: 100%; page-break-inside: avoid; }
.diagram { margin: 10px 0 4px 0; }
.caption { color: #6b7682; font-size: 8.5pt; font-style: italic; margin: 0 0 10px 0; }
.cover-meta { color: #44505c; font-size: 9.5pt; margin: 8px 0 2px 0; }
.cover-rule { border: 0; border-top: 1px solid #cfe0d6; margin: 10px 0 4px 0; }
#footerContent { color: #465362; font-size: 8.5pt; text-align: center; }
"""


def _meta() -> dict:
    if DATA.exists():
        return {p["slug"]: p for p in json.loads(DATA.read_text(encoding="utf-8"))}
    return {}


def _to_html(md_text: str, slug: str, meta: dict) -> str:
    import markdown  # python-markdown
    body = markdown.markdown(
        md_text, extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"]
    )
    info = meta.get(slug, {})
    sub = escape(info.get("name", slug))
    cover = (
        '<div class="cover-meta"><a href="https://github.com/LxveAce/cyber-controller-guides">'
        '<b>Cyber Controller</b></a> | dev | '
        f'{sub} | Built {date.today().isoformat()}</div>'
        f'<hr class="cover-rule"/>'
    )
    footer = ('<div id="footerContent">Cyber Controller Hardware Guides | '
              'authorized / lawful use only | page <pdf:pagenumber> of <pdf:pagecount></div>')
    return (f"<html><head><meta charset='utf-8'><style>{_CSS}</style></head>"
            f"<body>{footer}{cover}{body}</body></html>")


def _img_link_callback(uri, rel):
    """Guide paths like ../assets/x.png start in guides/, one level below the root."""
    name = uri.replace("\\", "/").split("assets/")[-1]
    cand = ROOT / "assets" / name
    if cand.exists():
        return str(cand)
    p = Path(uri)
    return str(p if p.is_absolute() else (ROOT / uri))


def _via_xhtml2pdf(html: str, out: Path) -> bool:
    try:
        from xhtml2pdf import pisa
    except Exception:
        return False
    with out.open("wb") as fh:
        status = pisa.CreatePDF(html, dest=fh, encoding="utf-8", link_callback=_img_link_callback)
    return not status.err


def _via_weasyprint(html: str, out: Path) -> bool:
    try:
        from weasyprint import HTML
    except Exception:
        return False
    HTML(string=html).write_pdf(str(out))
    return True


def _via_pandoc(md_path: Path, out: Path) -> bool:
    if not shutil.which("pandoc"):
        return False
    try:
        # Pandoc resolves ../assets/ from its working directory.
        subprocess.run(
            ["pandoc", md_path.name, "-o", str(out),
             f"--resource-path={GUIDES}{os.pathsep}{ROOT}"],
            check=True, capture_output=True, timeout=120, cwd=str(GUIDES),
        )
        return True
    except Exception:
        return False


def _via_reportlab(md_text: str, out: Path) -> bool:
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.platypus import (
            Paragraph,
            Preformatted,
            SimpleDocTemplate,
            Spacer,
        )
    except Exception:
        return False
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(out), pagesize=A4)
    flow = []
    in_code = False
    buf: list[str] = []
    for raw in md_text.splitlines():
        if raw.strip().startswith("```"):
            if in_code:
                flow.append(Preformatted("\n".join(buf), styles["Code"]))
                buf = []
            in_code = not in_code
            continue
        if in_code:
            buf.append(raw)
            continue
        line = raw.rstrip()
        if not line:
            flow.append(Spacer(1, 6)); continue
        esc = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        if line.startswith("### "):
            flow.append(Paragraph(esc[4:], styles["Heading3"]))
        elif line.startswith("## "):
            flow.append(Paragraph(esc[3:], styles["Heading2"]))
        elif line.startswith("# "):
            flow.append(Paragraph(esc[2:], styles["Title"]))
        else:
            flow.append(Paragraph(esc, styles["BodyText"]))
    doc.build(flow)
    return True


def build_one(md_path: Path, meta: dict) -> str:
    slug = md_path.stem
    out = PDF / f"{slug}.pdf"
    PDF.mkdir(exist_ok=True)
    md_text = md_path.read_text(encoding="utf-8")
    html = _to_html(md_text, slug, meta)
    if _via_xhtml2pdf(html, out):
        return f"xhtml2pdf-> {out.name}"
    if _via_weasyprint(html, out):
        return f"weasy    -> {out.name}"
    if _via_pandoc(md_path, out):
        return f"pandoc   -> {out.name}"
    if _via_reportlab(md_text, out):
        return f"reportlab-> {out.name}"
    return f"FAILED   -> {slug} (no PDF engine available; pip install xhtml2pdf)"


def main(argv: list[str]) -> int:
    meta = _meta()
    targets = sorted(GUIDES.glob("*.md"))
    if argv:
        wanted = set(argv)
        targets = [p for p in targets if p.stem in wanted]
    if not targets:
        print("no guides found in", GUIDES)
        return 1
    for p in targets:
        print(build_one(p, meta))
    print(f"\n{len(targets)} PDF(s) built into {PDF}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
