#!/usr/bin/env python3
"""Render five-star-experience-paper.md to a print-ready academic PDF.
Run: .venv/bin/python build_pdf.py
Requires: markdown, weasyprint (see paper/.venv).
"""
import os
import markdown
from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "five-star-experience-paper.md")
OUT = os.path.join(HERE, "five-star-experience-paper.pdf")

CSS = """
@page {
  size: A4;
  margin: 22mm 19mm 20mm 19mm;
  @top-center {
    content: "The Sentence That Survives Reality — Working Paper, December 2026";
    font-family: 'DejaVu Sans', sans-serif; font-size: 7.5pt; color: #6b7280;
  }
  @bottom-center {
    content: counter(page);
    font-family: 'DejaVu Sans', sans-serif; font-size: 8.5pt; color: #6b7280;
  }
}
@page :first { @top-center { content: none; } }
body { font-family: 'DejaVu Serif', Georgia, serif; font-size: 10pt; line-height: 1.52; color: #1f2430; }
h1 { font-family: 'DejaVu Sans', sans-serif; font-size: 20pt; line-height: 1.25; color: #1b2a4a; margin: 18mm 0 8mm 0; }
h2 { font-family: 'DejaVu Sans', sans-serif; font-size: 13.5pt; color: #1b2a4a; margin: 1.5em 0 0.55em 0; page-break-after: avoid; }
h3 { font-family: 'DejaVu Sans', sans-serif; font-size: 11pt; color: #2a4a6f; margin: 1.25em 0 0.45em 0; page-break-after: avoid; }
p { margin: 0 0 0.72em 0; text-align: justify; hyphens: auto; }
ul, ol { margin: 0.2em 0 0.9em 1.2em; padding-left: 0.7em; }
li { margin-bottom: 0.32em; text-align: justify; }
blockquote { border-left: 3px solid #c9a227; margin: 1em 0 1em 0.4em; padding: 0.35em 0 0.35em 1em; color: #1b2a4a; font-style: italic; }
table { border-collapse: collapse; width: 100%; margin: 0.9em 0 1.15em 0; font-family: 'DejaVu Sans', sans-serif; font-size: 7.7pt; line-height: 1.35; }
th { background: #1b2a4a; color: white; text-align: left; padding: 4px 5px; }
td { border-bottom: 0.5px solid #d7dce5; padding: 3.5px 5px; vertical-align: top; }
tr:nth-child(even) td { background: #f4f6fa; }
img { max-width: 100%; display: block; margin: 0.8em auto 0.35em auto; page-break-inside: avoid; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; }
hr { border: none; border-top: 0.7px solid #c9a227; margin: 1.6em 0; }
a { color: #2a4a6f; text-decoration: none; word-break: break-all; }
strong { color: #1b2a4a; }
"""

md_text = open(SRC, encoding="utf-8").read()
body = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>The Sentence That Survives Reality</title><style>{CSS}</style></head>
<body>{body}</body></html>"""
HTML(string=html, base_url=HERE).write_pdf(OUT)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
