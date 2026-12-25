# Print packs

[العربية](README.ar.md)

Two ready-to-print PDF files, A4, about 50 pages each:

| File | Language |
|---|---|
| [ot-ir-playbooks-ksa-en.pdf](ot-ir-playbooks-ksa-en.pdf) | English |
| [ot-ir-playbooks-ksa-ar.pdf](ot-ir-playbooks-ksa-ar.pdf) | Arabic |

Each pack holds a cover, a table of contents, the start-here guides, the six playbooks, the three sector pages, the three tabletop exercises, the four templates and the filled examples. Diagrams are on the GitHub pages only.

## How to download and print

1. Click a file name above.
2. Click the download button at the top right of the file view.
3. Open it and print the pages you need. The table of contents on page 2 lists the page numbers.

Tip: print the golden rules (page 6), the playbooks that fit your site and a few blank incident logs, and keep them in the control room.

## For maintainers

The PDFs are built from the Markdown pages by [scripts/build_print.py](../scripts/build_print.py). After you change pages, rebuild and commit them:

```bash
pip install markdown weasyprint
python3 scripts/build_print.py
python3 scripts/check_pdf_margins.py   # fails if any text touches a page edge
```
