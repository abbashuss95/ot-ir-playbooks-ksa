# Changelog

## 0.2.1 (2026-12-25)

- Easier to read on a phone: the severity levels, the NCA sources, the tabletop list, the site plan and the preview images no longer use wide tables.
- Arabic pages display right to left on GitHub.
- Clearer diagrams: the five steps side by side, and a one-question playbook chooser.
- Print packs: larger bottom margin so the page footer stays clear of the paper edge, and a new check (`scripts/check_pdf_margins.py`, run in CI) that fails if any text comes within 8 mm of a page edge.

## 0.2.0 (2026-12-25)

- Print packs: ready-to-print PDFs in English and Arabic (47 A4 pages each), built by `scripts/build_print.py`.
- Diagrams: response flow, "which playbook" decision tree, NCA reporting flow, incident phases and tabletop timeline (Mermaid, shown on GitHub).
- Page previews in the README, taken from the print packs.
- Filled examples: an incident log and an after action report from one run of tabletop TT-03.
- README: step-by-step plan for using the playbooks at a site, and a "see the results" section.
- Issue forms for corrections and new playbook ideas.
- CI builds the print packs on every push.

## 0.1.0 (2026-12-25)

First version.

- Start-here guides: OT incident response basics, golden rules, NCA reporting summary (checked against NCA publications on 2026-12-25), example severity table.
- Six playbooks: ransomware on HMI or EWS, unauthorized PLC change, unknown device, suspicious remote access, safety system (SIS), infected removable media.
- Sector pages for oil and gas, electricity, and water and desalination.
- Three 90-minute tabletop exercises, one per sector.
- Templates: incident log, NCA report checklist, contact sheet, after action report.
- Control map to ECC-2:2024 subdomain 2-13 and OTCC-1:2022.
- Everything in Arabic and English.
