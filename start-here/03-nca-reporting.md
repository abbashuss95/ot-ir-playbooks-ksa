# 3. Reporting to the NCA: what the rules actually say

[العربية](03-nca-reporting.ar.md)

> [!IMPORTANT]
> This page is a plain-language summary, not legal advice and not an official NCA text. It was checked against NCA publications on **25 December 2026**. Rules and contact details change: read the official documents linked below before you rely on anything here, and agree your reporting process with your cybersecurity department and legal team.

## The short version

- If your organization is in the scope of the NCA's **Essential Cybersecurity Controls (ECC)**, you must **report cybersecurity incidents to the NCA** and **share incident notifications, threat intelligence, indicators of compromise and incident reports** with it.
- OT operators covered by the **Operational Technology Cybersecurity Controls (OTCC)** apply OTCC *in addition to* ECC, so the ECC reporting duty still applies to OT incidents.
- The ECC text itself does **not** give a number of hours. Your organization must set its own reporting timeframes and meet them. Report as soon as you have confirmed an incident. Don't wait for the full root cause.

## Where each duty comes from

### NCA ECC-2:2024, subdomain 2-13 *Cybersecurity Incident and Threat Management*

- **Summary:** Incident and threat management must include: incident response plans and escalation procedures; incident classification; **reporting cybersecurity incidents to the NCA**; **sharing incident notifications, threat intelligence, indicators of compromise and incident reports with the NCA**; collecting and handling threat intelligence feeds.
- **Control:** ECC 2-13-3-1 to ECC 2-13-3-5

### NCA OTCC-1:2022, subdomain 2-12 *Cybersecurity Incident and Threat Management*

- **Summary:** OT incident response aligned with the organization's plans, formal response and root cause analysis, a restore sequence, a communications plan, SIS and OT recovery, training, simulation exercises and OT threat intelligence.
- **Control:** OTCC 2-12-1-1 to OTCC 2-12-1-8

### NCA OTCC-1:2022, subdomain 3-1 *Resilience aspects of BCM*

- **Summary:** Minimum operations, OT in BCP/BIA/RTO/RPO and disaster recovery, failing to a safe state, recovery tests and tabletop exercises.
- **Control:** OTCC 3-1-1-1 to OTCC 3-1-1-6

### NCA *Cybersecurity Incident and Threat Management Standard* template (Arabic)

- **Summary:** A template an organization fills in. It classifies incidents into four severity levels (very high, high, medium, low) and asks the organization to set specific timeframes for reporting to the NCA and to meet them. It gives no fixed numbers.
- **Control:** Template for ECC 2-13

### NCA *Cybersecurity Violations Classification and Corresponding Penalties*

- **Summary:** The NCA ran a public consultation on this document in June and July 2026, under Royal Decree M/117. A law firm summary from December 2026 says that failing to report risks, threats or breaches to the NCA immediately and directly is classed as a violation with a fine. We have not read the final official text, so check it yourself.
- **Control:** Not a control

How this repository links each playbook step to these controls: [mapping/control-map.md](../mapping/control-map.md).

## How to report (channels shown by the NCA)

These are the channels listed on NCA pages on 25 December 2026. **Confirm them on [nca.gov.sa](https://nca.gov.sa/en/report-incident) and copy them into your own contact sheet.**

| Channel | What the NCA page says |
|---|---|
| [Report an Incident page](https://nca.gov.sa/en/report-incident) | For a cybersecurity incident involving a national entity: phone **936** or email **`is@nca.gov.sa`**. |
| [Haseen portal: Cyber Incident Response](https://nca.gov.sa/en/services/cyber-incident-response/) | An entity service, 24/7. The entity must be registered on Haseen. |
| [Haseen portal: Case Management for Cybersecurity Information Sharing](https://nca.gov.sa/en/services/case-management-for-cybersecurity-information-sharing/) | Receives NCA alerts and lets entities share investigation details and file incident reports. Needs the information sharing service on Haseen. |
| [NCA RFC 2350 profile](https://cdn.nca.gov.sa/api/files/public/upload/fda09a96-5810-447b-b849-d1672e35b814_RFC-2350---NCA.pdf) (version 5.0, September 2024) | Lists a 24/7 phone line, 800-124-9996, a Haseen web form, and asks that sensitive messages be encrypted with the NCA's PGP key. |

```mermaid
sequenceDiagram
    participant Site as Shift and OT team
    participant Lead as Incident lead
    participant Head as Head of cybersecurity
    participant Mgmt as Management
    participant NCA as NCA
    Site->>Lead: Something is wrong (when, what, where)
    Lead->>Head: Confirmed incident and severity
    Head->>Mgmt: Ask approval to report
    Mgmt-->>Head: Approved
    Head->>NCA: Report through the agreed channel
    NCA-->>Head: Reference number and follow-up
    Head->>NCA: Updates, indicators, final report
```

This is a typical flow. Your own procedure decides who reports and how fast.

**Before an incident**, check that your organization is registered on Haseen, who holds the account, and who is allowed to report on the organization's behalf. Usually that is the head of the cybersecurity department, with management approval.

## What to have ready when you report

Use [the NCA report information checklist](../templates/nca-report-checklist.md). In short:

- Who you are: organization, site, sector, contact person.
- When: first detection time, and when the incident started if known.
- What: a short description, the systems affected (for example "two HMIs in the compressor station") and the incident type.
- Impact: on safety, on the process (running, degraded, stopped), on data.
- Severity, using your own classification ([example](04-severity.md)).
- What you have done so far, and what help you need.
- Indicators you can share: file hashes, IP addresses, domains, accounts.

## Other parties you may have to tell

Check these with your legal and compliance team. They are reminders, not a full list.

- **Your sector regulator**, if your licence or rules ask for it.
- **Your parent company or the client**, if a contract asks for it. For example, many suppliers to large operators must report incidents that touch the client's systems.
- **Personal data:** if personal data may be affected, the Personal Data Protection Law may also require a notification to SDAIA. Check its current rules.
- **Law enforcement**, if there is a crime, through your legal team.

## Official documents

- [ECC-2:2024 (English PDF)](https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf)
- [OTCC-1:2022 page](https://nca.gov.sa/en/regulatory-documents/controls-list/otcc/)
- [Cybersecurity Incident and Threat Management Standard template (Arabic PDF)](https://cdn.nca.gov.sa/ar/cybersecurity_incident_and_threat_management_standard_template_v1.0.pdf)
- [Cybersecurity Incident and Threat Management Policy template (English DOCX)](https://cdn.nca.gov.sa/api/files/public/upload/935c89a7-b1cb-41a0-8a73-a5334c2c2ed4_POLICY_Cybersecurity_Incident_and_Threat_Management_Template_en-.docx)
- [NCA news: consultation on violations classification and penalties](https://nca.gov.sa/en/news/cybersecurity-violations-classification-and-corresponding-penalties/)

Back: [2. Golden rules](02-golden-rules.md) · Next: [4. Severity levels](04-severity.md)
