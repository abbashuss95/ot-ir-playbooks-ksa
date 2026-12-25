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

## Start in 10 minutes (no install)

1. Read **[the basics](start-here/01-ot-ir-basics.md)** and **[the golden rules](start-here/02-golden-rules.md)**. Together they take about 10 minutes.
2. Open **[the playbooks](playbooks/README.md)** and pick the ones that fit your site.
3. Print them (open a page, then use your browser's Print) and keep them in the control room.

Everything here is plain text pages. You read them on GitHub, on a phone, or on paper.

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
| [mapping/](mapping/control-map.md) | Which ECC and OTCC controls each page supports | GRC, compliance, auditors |

## The six playbooks

| ID | Playbook |
|---|---|
| PB-01 | [Ransomware or wiper on an HMI or engineering workstation](playbooks/PB-01-ransomware-hmi-ews.md) |
| PB-02 | [Unauthorized or unexplained PLC logic or setpoint change](playbooks/PB-02-unauthorized-plc-change.md) |
| PB-03 | [Unknown or unauthorized device on the OT network](playbooks/PB-03-unknown-device.md) |
| PB-04 | [Suspicious remote access, including vendor access](playbooks/PB-04-suspicious-remote-access.md) |
| PB-05 | [Suspected cyber incident affecting a safety system (SIS)](playbooks/PB-05-safety-system-sis.md) |
| PB-06 | [Infected USB stick or removable media](playbooks/PB-06-infected-removable-media.md) |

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
python3 scripts/check.py --fix   # rebuilds mapping/control-map.md, then checks
npx markdownlint-cli2 "**/*.md"
```

See [CONTRIBUTING.md](CONTRIBUTING.md). OTCC control IDs and summaries come from the companion project otcc-mapping.

## License

Content is under [CC BY 4.0](LICENSE): use, adapt and share it, including commercially, with credit. The check script is under the [MIT license](LICENSE-CODE).
