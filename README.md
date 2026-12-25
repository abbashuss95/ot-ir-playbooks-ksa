<h1 align="center">ot-ir-playbooks-ksa</h1>

<p align="center"><a href="README.ar.md">العربية</a> · English</p>

<p align="center">
  <b>Simple, printable incident response playbooks for OT in Saudi Arabia: oil and gas, electricity, and water.</b><br>
  Arabic and English · linked to the NCA's ECC and OTCC controls · no coding needed
</p>

<p align="center">
  <a href="https://github.com/abbashuss95/ot-ir-playbooks-ksa/actions/workflows/check.yml"><img alt="check" src="https://github.com/abbashuss95/ot-ir-playbooks-ksa/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="Content: CC BY 4.0" src="https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey"></a>
  <img alt="NCA ECC-2:2024 and OTCC-1:2022" src="https://img.shields.io/badge/NCA-ECC%20%7C%20OTCC-006C35">
</p>

---

<p align="center">
  <img src="docs/images/cover-en.png" width="30%" alt="Cover of the English print pack">
  <img src="docs/images/pb-01-en.png" width="30%" alt="Printed page of playbook PB-01, ransomware">
  <img src="docs/images/pb-01-ar.png" width="30%" alt="The same playbook in Arabic">
</p>

## Start in 2 minutes (no install)

1. **Download the print pack:** [English PDF](print/ot-ir-playbooks-ksa-en.pdf) or [Arabic PDF](print/ot-ir-playbooks-ksa-ar.pdf). On the file page, click the download button. Each pack has about 48 A4 pages: the guides, six playbooks, sector pages, three exercises, the templates and filled examples.
2. **Read two pages:** [the basics](start-here/01-ot-ir-basics.md) and [the golden rules](start-here/02-golden-rules.md). Together they take about 10 minutes.
3. **Print the playbooks that fit your site** and keep them in the control room.

Everything here is plain pages. You can read them on GitHub, on a phone, or on paper. You don't need to install or run anything.

## What is this, in plain words?

When something goes wrong with the computers that run a plant, a pipeline, a substation or a desalination plant, people need to know **what to do in the first hour**, without putting anyone in danger and without breaking the process. In Saudi Arabia, organizations in scope of the National Cybersecurity Authority's controls also have to **report incidents to the NCA**.

This repository gives you:

| Folder | What's inside | Who it's for |
|---|---|---|
| [start-here/](start-here/01-ot-ir-basics.md) | OT incident response basics, golden rules, what the NCA asks for, an example severity table | Everyone, start here |
| [playbooks/](playbooks/README.md) | Six step-by-step checklists for common OT incidents | Response team, shift supervisors, OT engineers |
| [sectors/](sectors/oil-and-gas.md) | What is different in [oil and gas](sectors/oil-and-gas.md), [electricity](sectors/electricity.md) and [water](sectors/water.md) | Anyone working in that sector |
| [tabletop/](tabletop/README.md) | Three ready-to-run 90-minute exercises, one per sector | Team leads, trainers, GRC |
| [templates/](templates/incident-log.md) | Incident log, NCA report checklist, contact sheet, after action report | Incident leads, GRC |
| [examples/](examples/README.md) | The templates filled in from one exercise | Anyone filling in a template for the first time |
| [print/](print/README.md) | Ready-to-print PDF packs in English and Arabic | Everyone |
| [mapping/](mapping/control-map.md) | Which ECC and OTCC controls each page supports | GRC, compliance, auditors |

## How a response flows

Every playbook follows the same path. Safety comes first, and operations agrees to every step that touches the process.

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 260}}}%%
flowchart TD
    A["Something looks wrong: an alert, an operator or a vendor"] --> B{"Is anyone in danger?"}
    B -- "Yes" --> C["Site emergency procedure first"]
    B -- "No" --> D["Tell the shift supervisor and the incident lead"]
    C --> D
    D --> E["Pick the playbook and set the severity"]
    E --> S
    subgraph S["The five steps of every playbook"]
        direction LR
        F["1 Detect and confirm"] --> G["2 Contain, with operations' agreement"] --> H["3 Report"] --> I["4 Eradicate and recover"] --> J["5 After the incident"]
    end
    S -. "lessons update the plans and drills" .-> E
```

## Which playbook do I need?

```mermaid
flowchart LR
    S(["What do you see?"])
    S -- "A safety system trips or changes for no process reason" --> P5["PB-05 Safety system"]
    S -- "Screens locked, ransom note, many machines failing" --> P1["PB-01 Ransomware"]
    S -- "Equipment moves by itself, logic or setpoints changed" --> P2["PB-02 PLC change"]
    S -- "A remote session nobody asked for" --> P4["PB-04 Remote access"]
    S -- "A new device on the network" --> P3["PB-03 Unknown device"]
    S -- "Antivirus flags a USB stick" --> P6["PB-06 Removable media"]
    S -- "Something else" --> PX["PB-01's five steps, and call the incident lead"]
```

If more than one fits, start with the one nearest the top: a safety system always comes first.

## The six playbooks

| ID | Playbook |
|---|---|
| PB-01 | [Ransomware or wiper on an HMI or engineering workstation](playbooks/PB-01-ransomware-hmi-ews.md) |
| PB-02 | [Unauthorized or unexplained PLC logic or setpoint change](playbooks/PB-02-unauthorized-plc-change.md) |
| PB-03 | [Unknown or unauthorized device on the OT network](playbooks/PB-03-unknown-device.md) |
| PB-04 | [Suspicious remote access, including vendor access](playbooks/PB-04-suspicious-remote-access.md) |
| PB-05 | [Suspected cyber incident affecting a safety system (SIS)](playbooks/PB-05-safety-system-sis.md) |
| PB-06 | [Infected USB stick or removable media](playbooks/PB-06-infected-removable-media.md) |

## How to use it at your site, step by step

1. **Day 1:** Read the basics, the golden rules and the NCA page. Find out who in your organization reports to the NCA. ([Start here](start-here/01-ot-ir-basics.md))
2. **Week 1:** Fill in the contact sheet. Walk through each playbook with operations and the OT engineer, and replace the generic words with your site's details (who isolates, where the firewall rule is, your restore order). ([Contact sheet](templates/contact-sheet.md), [playbooks](playbooks/README.md))
3. **Week 2:** Agree your severity levels and internal reporting timeframes, and get them approved. Print the playbooks, golden rules and incident log, and put them in the control room. ([Severity](start-here/04-severity.md), [incident log](templates/incident-log.md))
4. **Month 1:** Run the tabletop exercise for your sector. Write down the gaps and turn them into actions. ([Tabletop](tabletop/README.md), [after action report](templates/after-action-report.md))
5. **Every 6 months:** Check the phone numbers, run another exercise, and update the playbooks with what you learned.

## See the results without doing anything

Here is what you get. All the pages below come straight from the print packs.

<p align="center">
  <img width="48%" src="docs/images/pb-01-en.png" alt="Playbook PB-01 page">
  <img width="48%" src="docs/images/golden-rules-en.png" alt="Golden rules page">
</p>

<p align="center">A playbook page · The golden rules</p>

<p align="center">
  <img width="48%" src="docs/images/tt-03-en.png" alt="Tabletop TT-03 page">
  <img width="48%" src="docs/images/example-incident-log-en.png" alt="Filled example incident log">
</p>

<p align="center">A tabletop exercise · A filled incident log</p>

- **[Filled examples](examples/README.md):** an incident log and an after action report from one run of the water exercise, so you can see what "good" looks like.
- **[Control map](mapping/control-map.md):** which ECC and OTCC controls each page supports, ready for an auditor.
- Arabic versions of the same pages: [Arabic PDF](print/ot-ir-playbooks-ksa-ar.pdf).

## Reporting to the NCA, in one paragraph

ECC-2:2024 control 2-13-3-3 requires reporting cybersecurity incidents to the NCA, and 2-13-3-4 requires sharing incident notifications, threat intelligence, indicators of compromise and incident reports with it. OTCC applies on top of ECC for OT. The ECC text does not set a number of hours, so each organization sets its own reporting timeframes. Full details, sources and the channels the NCA lists: **[3. Reporting to the NCA](start-here/03-nca-reporting.md)**.

> [!IMPORTANT]
> **Unofficial and generic.** This project is not affiliated with or endorsed by the NCA, and it is not legal advice. The playbooks are a starting point: adapt every step to your own site, procedures and safety rules, and check the [official NCA documents](https://nca.gov.sa/en/regulatory-documents/controls-list/otcc/) before relying on anything. The Arabic version of the NCA controls is the binding text. The playbooks describe response only. They contain no attack techniques.

## Words you'll see

| Term | Meaning |
|---|---|
| **OT / ICS** | Operational Technology / Industrial Control Systems: the computers and controllers that run a physical process |
| **PLC, RTU** | Small industrial computers that control equipment, locally (PLC) or at remote sites (RTU) |
| **HMI** | The screen operators use to watch and control the process |
| **Engineering workstation (EWS)** | The computer engineers use to program PLCs and configure the system |
| **SCADA, DCS** | The systems that collect readings and send commands across a site or a network |
| **SIS** | Safety Instrumented System: shuts the process down safely when something dangerous happens |
| **DMZ** | A buffer network between the office (IT) and the plant (OT) |
| **NCA** | National Cybersecurity Authority (الهيئة الوطنية للأمن السيبراني) |
| **ECC** | NCA Essential Cybersecurity Controls (ECC-2:2024) |
| **OTCC** | NCA Operational Technology Cybersecurity Controls (OTCC-1:2022) |
| **Tabletop exercise** | A meeting where the team talks through an incident without touching real systems |

---

## For contributors

You don't need any of this to use the playbooks.

- Pages come in pairs: `name.md` (English) and `name.ar.md` (Arabic). Change both.
- Write control references as `OTCC 2-12-1-2` or `ECC 2-13-3-3` so the checker can find them.
- Run the checks before you open a pull request:

```bash
# checks the pages and rebuilds the control map
python3 scripts/check.py --fix
npx markdownlint-cli2 "**/*.md"
# rebuilds the PDFs and preview images
python3 scripts/build_print.py
```

Found a mistake, or want a new playbook? [Open an issue](https://github.com/abbashuss95/ot-ir-playbooks-ksa/issues/new/choose). The forms ask only a few questions.

See [CONTRIBUTING.md](CONTRIBUTING.md). OTCC control IDs and summaries come from the companion project otcc-mapping.

## License

Content is under [CC BY 4.0](LICENSE): use, adapt and share it, including commercially, with credit. The check script is under the [MIT license](LICENSE-CODE).
