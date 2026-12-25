#!/usr/bin/env python3
"""Build the printable PDF packs (English and Arabic) and the README preview images.

You don't need this to use the playbooks: the PDFs are already in print/.
Run it after you change pages, then commit the new files.

Needs: Python 3.10+, `pip install markdown weasyprint`, the Noto Sans and
Noto Sans Arabic fonts (Debian/Ubuntu: `apt install fonts-noto-core`), and
`pdftoppm` (poppler-utils) for the preview images.

Usage:
  python3 scripts/build_print.py            # PDFs + preview images
  python3 scripts/build_print.py --no-images
  python3 scripts/build_print.py --no-images --out some/folder
"""
from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "print"
IMAGES = ROOT / "docs" / "images"
VERSION = "0.2.1"
DATE = "2026-12-25"

# Pages in the pack, in order. Paths are the English names; Arabic adds .ar.
PACK = [
    ("start-here", ["01-ot-ir-basics", "02-golden-rules", "03-nca-reporting", "04-severity"]),
    ("playbooks", ["README", "PB-01-ransomware-hmi-ews", "PB-02-unauthorized-plc-change",
                   "PB-03-unknown-device", "PB-04-suspicious-remote-access",
                   "PB-05-safety-system-sis", "PB-06-infected-removable-media"]),
    ("sectors", ["oil-and-gas", "electricity", "water"]),
    ("tabletop", ["README", "TT-01-oil-gas-pipeline", "TT-02-electricity-substation",
                  "TT-03-water-desalination"]),
    ("templates", ["incident-log", "nca-report-checklist", "contact-sheet", "after-action-report"]),
    ("examples", ["incident-log-tt03", "after-action-report-tt03"]),
]

TEXT = {
    "en": {
        "title": "OT Incident Response Playbooks",
        "subtitle": "Saudi Arabia: oil and gas, electricity, water",
        "line": "Simple, printable playbooks linked to the NCA's ECC and OTCC controls",
        "contents": "Contents",
        "parts": {"start-here": "Start here", "playbooks": "Playbooks", "sectors": "Sectors",
                  "tabletop": "Tabletop exercises", "templates": "Templates", "examples": "Examples"},
        "disclaimer": ("Unofficial and generic. Not affiliated with or endorsed by the National "
                       "Cybersecurity Authority (NCA), and not legal advice. Adapt every step to "
                       "your site and check the official NCA documents before relying on anything. "
                       "The Arabic version of the NCA controls is the binding text."),
        "version": f"Version {VERSION}, {DATE}",
        "license": "ot-ir-playbooks-ksa by Abbas Alhamed, CC BY 4.0",
        "notes": {"NOTE": "Note", "IMPORTANT": "Important", "WARNING": "Warning", "TIP": "Tip"},
    },
    "ar": {
        "title": "أدلة الاستجابة لحوادث OT",
        "subtitle": "السعودية: النفط والغاز، الكهرباء، المياه",
        "line": "أدلة بسيطة تنطبع، مربوطة بضوابط الهيئة ECC وOTCC",
        "contents": "المحتويات",
        "parts": {"start-here": "ابدأ من هنا", "playbooks": "الأدلة", "sectors": "القطاعات",
                  "tabletop": "تمارين الطاولة", "templates": "القوالب", "examples": "أمثلة"},
        "disclaimer": ("غير رسمي وعام. ما له علاقة بالهيئة الوطنية للأمن السيبراني ولا معتمد منها، "
                       "ومو استشارة قانونية. عدّل كل خطوة على موقعك، وارجع لوثائق الهيئة الرسمية قبل "
                       "ما تعتمد على أي شي. والنسخة العربية من ضوابط الهيئة هي المعتمدة."),
        "version": f"الإصدار {VERSION}، {DATE}",
        "license": "ot-ir-playbooks-ksa، Abbas Alhamed، CC BY 4.0",
        "notes": {"NOTE": "ملاحظة", "IMPORTANT": "مهم", "WARNING": "تحذير", "TIP": "نصيحة"},
    },
}

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm;
  @bottom-center { content: counter(page); font-size: 8.5pt; color: #666; }
  @bottom-left { content: string(pagetitle); font-size: 8pt; color: #888; }
}
@page :first { @bottom-center { content: none; } @bottom-left { content: none; } }
html { font-family: "Noto Sans", "Noto Sans Arabic", "DejaVu Sans", sans-serif; font-size: 10pt;
  line-height: 1.45; color: #1d1d1d; }
html[lang=ar] { font-family: "Noto Sans Arabic", "Noto Sans", "DejaVu Sans", sans-serif; }
h1 { color: #006C35; font-size: 18pt; border-bottom: 2px solid #006C35; padding-bottom: 4pt;
  margin: 0 0 10pt 0; string-set: pagetitle content(); }
h2 { color: #0b3d2a; font-size: 13pt; margin: 14pt 0 5pt 0; }
h3 { font-size: 11pt; margin: 11pt 0 4pt 0; background: #eef5f0; padding: 3pt 6pt; }
h4 { font-size: 10pt; margin: 8pt 0 3pt 0; }
h2, h3, h4 { break-after: avoid; }
p { margin: 4pt 0; }
ul, ol { margin: 3pt 0 6pt 0; padding-inline-start: 18pt; }
li { margin: 1.5pt 0; }
li.task { list-style: none; margin-inline-start: -14pt; }
.box { font-family: "DejaVu Sans"; font-size: 11pt; float: left; margin-right: 5pt; }
html[lang=ar] .box { float: right; margin-right: 0; margin-left: 5pt; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0 8pt 0; font-size: 9pt; break-inside: auto; }
tr { break-inside: avoid; }
th, td { border: 0.6pt solid #b9c4bd; padding: 3pt 5pt; vertical-align: top; text-align: start; }
th { background: #e3eee7; }
td:empty::after { content: "\\00a0"; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.5pt; background: #f1f1f1; padding: 0 2pt; }
a { color: #0b5c37; text-decoration: none; }
blockquote { margin: 6pt 0; padding: 5pt 9pt; border-inline-start: 3pt solid #8aa; background: #f5f7f7; }
blockquote.alert-IMPORTANT { border-color: #7a3db8; background: #f6f0fb; }
blockquote.alert-WARNING { border-color: #c0392b; background: #fbefed; }
blockquote.alert-NOTE { border-color: #2f6fb3; background: #eef4fb; }
.alert-title { font-weight: bold; margin-bottom: 2pt; }
section.page { break-before: page; }
section.part { break-before: page; }
.part h1 { border: none; font-size: 26pt; margin-top: 90mm; text-align: center; string-set: pagetitle content(); }
.cover { text-align: center; padding-top: 55mm; }
.cover h1 { border: none; font-size: 28pt; string-set: none; }
.cover .sub { font-size: 15pt; color: #0b3d2a; margin: 6pt 0 18pt 0; }
.cover .line { font-size: 11pt; margin-bottom: 40mm; }
.cover .disc { font-size: 9pt; color: #444; border: 0.8pt solid #ccc; padding: 8pt; margin: 0 12mm; text-align: start; }
.cover .meta { font-size: 9pt; color: #666; margin-top: 10pt; }
.toc h1 { string-set: none; }
.toc ol { list-style: none; padding: 0; }
.toc li.part { font-weight: bold; margin-top: 7pt; }
.toc li a::after { content: leader('.') target-counter(attr(href), page); }
"""

NAV_PREFIXES = ("Back:", "Next:", "رجوع:", "التالي:")


def page_id(folder: str, name: str) -> str:
    return f"p-{folder}-{name}".replace("_", "-").lower()


def md_path(folder: str, name: str, lang: str) -> Path:
    return ROOT / folder / (f"{name}.ar.md" if lang == "ar" else f"{name}.md")


def preprocess(text: str, lang: str) -> str:
    lines = []
    for line in text.splitlines():
        s = line.strip()
        # Drop the language switch line and the back/next navigation.
        if re.fullmatch(r"\[(English|العربية)\]\([^)]+\)", s):
            continue
        if s.startswith(NAV_PREFIXES):
            continue
        if s in ('<div dir="rtl">', '</div>'):
            continue  # GitHub-only wrapper; the PDF sets direction itself
        # Task list items -> a printed box.
        line = re.sub(r"^(\s*)- \[ \] ", r"\1- @@BOX@@ ", line)
        line = re.sub(r"^(\s*)- \[x\] ", r"\1- @@TICK@@ ", line)
        lines.append(line)
    text = "\n".join(lines)
    # Drop Mermaid blocks: the printed pack doesn't render them.
    text = re.sub(r"```mermaid.*?```\n?", "", text, flags=re.S)
    return text


def fix_links(body: str, folder: str, known: dict[str, str]) -> str:
    def repl(m):
        href, label = m.group(1), m.group(2)
        if href.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        target = (ROOT / folder / href.split("#")[0]).resolve()
        key = target.as_posix()
        if key in known:
            return f'<a href="#{known[key]}">{label}</a>'
        return label  # file not in the pack: keep the words, drop the link

    return re.sub(r'<a href="([^"]+)">(.*?)</a>', repl, body, flags=re.S)


def convert_alerts(body: str, notes: dict[str, str]) -> str:
    def repl(m):
        kind = m.group(1)
        return (f'<blockquote class="alert-{kind}"><p class="alert-title">{notes.get(kind, kind)}</p><p>')

    return re.sub(r"<blockquote>\s*<p>\[!(NOTE|IMPORTANT|WARNING|TIP|CAUTION)\]\s*", repl, body)


def build_html(lang: str) -> str:
    t = TEXT[lang]
    known = {}
    for folder, names in PACK:
        for name in names:
            known[md_path(folder, name, lang).resolve().as_posix()] = page_id(folder, name)

    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
    sections, toc = [], []
    for folder, names in PACK:
        part = t["parts"][folder]
        toc.append(f'<li class="part">{html.escape(part)}</li>')
        sections.append(f'<section class="part"><h1>{html.escape(part)}</h1></section>')
        for name in names:
            path = md_path(folder, name, lang)
            text = preprocess(path.read_text(encoding="utf-8"), lang)
            md.reset()
            body = md.convert(text)
            body = body.replace("<li>@@BOX@@ ", '<li class="task"><span class="box">☐</span>')
            body = body.replace("<li>@@TICK@@ ", '<li class="task"><span class="box">☑</span>')
            body = convert_alerts(body, t["notes"])
            body = fix_links(body, folder, known)
            pid = page_id(folder, name)
            m = re.search(r"<h1>(.*?)</h1>", body, flags=re.S)
            title = re.sub(r"<[^>]+>", "", m.group(1)) if m else name
            toc.append(f'<li><a href="#{pid}">{title}</a></li>')
            sections.append(f'<section class="page" id="{pid}">{body}</section>')

    cover = (f'<section class="cover"><h1>{t["title"]}</h1><p class="sub">{t["subtitle"]}</p>'
             f'<p class="line">{t["line"]}</p><p class="disc">{t["disclaimer"]}</p>'
             f'<p class="meta">{t["version"]} · {t["license"]}</p></section>')
    toc_html = (f'<section class="page toc"><h1>{t["contents"]}</h1><ol>{"".join(toc)}</ol></section>')
    direction = "rtl" if lang == "ar" else "ltr"
    return (f'<!DOCTYPE html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8">'
            f'<title>{t["title"]}</title><style>{CSS}</style></head><body>'
            f'{cover}{toc_html}{"".join(sections)}</body></html>')


def page_of(doc, anchor: str) -> int:
    for i, page in enumerate(doc.pages):
        if anchor in page.anchors:
            return i + 1
    raise KeyError(anchor)


PREVIEWS = [  # (anchor, image name)
    (None, "cover"),
    ("p-playbooks-pb-01-ransomware-hmi-ews", "pb-01"),
    ("p-start-here-02-golden-rules", "golden-rules"),
    ("p-tabletop-tt-03-water-desalination", "tt-03"),
    ("p-examples-incident-log-tt03", "example-incident-log"),
]


def main() -> int:
    args = sys.argv[1:]
    out = Path(args[args.index("--out") + 1]).resolve() if "--out" in args else OUT
    out.mkdir(parents=True, exist_ok=True)
    make_images = "--no-images" not in sys.argv[1:] and shutil.which("pdftoppm")
    if make_images:
        IMAGES.mkdir(parents=True, exist_ok=True)
    for lang in ("en", "ar"):
        doc = HTML(string=build_html(lang), base_url=str(ROOT)).render()
        pdf = out / f"ot-ir-playbooks-ksa-{lang}.pdf"
        doc.write_pdf(pdf)
        print(f"{pdf}: {len(doc.pages)} pages")
        if not make_images:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            for anchor, name in PREVIEWS:
                page = 1 if anchor is None else page_of(doc, anchor)
                base = Path(tmp) / name
                subprocess.run(["pdftoppm", "-png", "-r", "90", "-f", str(page), "-l", str(page),
                                "-singlefile", str(pdf), str(base)], check=True)
                dest = IMAGES / f"{name}-{lang}.png"
                shutil.move(f"{base}.png", dest)
                print(f"  {dest.relative_to(ROOT)} (page {page})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
