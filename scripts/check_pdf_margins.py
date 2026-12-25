#!/usr/bin/env python3
"""Check that no text in the print packs touches or runs past a page edge.

Uses `pdftotext -bbox` (poppler-utils) to read the position of every word,
then fails if any word starts or ends closer to an edge than MIN_MARGIN_MM.
This catches text cut off at the right edge of Arabic (right-to-left) pages,
tables wider than the page, and long words or links that don't wrap.

Usage:
  python3 scripts/check_pdf_margins.py                 # checks print/*.pdf
  python3 scripts/check_pdf_margins.py some/file.pdf   # checks given files
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_MARGIN_MM = 8.0  # the pages are built with 15 mm side margins
PT_PER_MM = 72 / 25.4

PAGE_RE = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">')
WORD_RE = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')


def check(pdf: Path) -> list[str]:
    out = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], check=True,
                         capture_output=True, text=True).stdout
    limit = MIN_MARGIN_MM * PT_PER_MM
    problems = []
    for n, chunk in enumerate(out.split("<page ")[1:], start=1):
        m = PAGE_RE.match("<page " + chunk)
        width, height = float(m.group(1)), float(m.group(2))
        for x0, y0, x1, y1, word in WORD_RE.findall(chunk):
            x0, y0, x1, y1 = map(float, (x0, y0, x1, y1))
            sides = []
            if x0 < limit:
                sides.append("left")
            if x1 > width - limit:
                sides.append("right")
            if y0 < limit:
                sides.append("top")
            if y1 > height - limit:
                sides.append("bottom")
            if sides:
                problems.append(f"{pdf.name} page {n}: '{html.unescape(word)}' too close to {'/'.join(sides)} edge")
    return problems


def main() -> int:
    files = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "print").glob("*.pdf"))
    if not files:
        print("No PDF files found.")
        return 1
    problems = []
    for pdf in files:
        problems += check(pdf)
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems[:50]:
            print("  - " + p)
        return 1
    print(f"OK: {len(files)} PDF file(s), no text within {MIN_MARGIN_MM:g} mm of a page edge.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
