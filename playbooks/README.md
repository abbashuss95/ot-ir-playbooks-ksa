# Playbooks

[العربية](README.ar.md)

Each playbook is a checklist for one kind of OT incident. They follow the same five steps: **detect and confirm, contain, report, eradicate and recover, after the incident**. Print the ones that fit your site.

| ID | Playbook | Starting severity |
|---|---|---|
| PB-01 | [Ransomware or wiper on an HMI or engineering workstation](PB-01-ransomware-hmi-ews.md) | High |
| PB-02 | [Unauthorized or unexplained PLC logic or setpoint change](PB-02-unauthorized-plc-change.md) | High |
| PB-03 | [Unknown or unauthorized device on the OT network](PB-03-unknown-device.md) | Medium |
| PB-04 | [Suspicious remote access, including vendor access](PB-04-suspicious-remote-access.md) | High |
| PB-05 | [Suspected cyber incident affecting a safety system (SIS)](PB-05-safety-system-sis.md) | Very high |
| PB-06 | [Infected USB stick or removable media](PB-06-infected-removable-media.md) | Medium |

## Before you rely on them

- These playbooks are **generic**. Replace "the agreed procedure", "the restore sequence" and the contact names with your site's own details.
- Every isolation or restart step depends on your process. Walk through each playbook with operations and the OT engineer before you need it.
- Keep printed copies and an offline copy. During an incident, your file server or email may be down.

## Not sure which playbook?

```mermaid
flowchart TD
    S["What do you see?"] --> Q0{"A safety system trips or changes<br/>without a process reason?"}
    Q0 -- "Yes" --> P5["PB-05 Safety system"]
    Q0 -- "No" --> Q1{"Screens locked, ransom note,<br/>many machines failing?"}
    Q1 -- "Yes" --> P1["PB-01 Ransomware"]
    Q1 -- "No" --> Q2{"Equipment moves by itself,<br/>logic or setpoints changed?"}
    Q2 -- "Yes" --> P2["PB-02 PLC change"]
    Q2 -- "No" --> Q3{"A remote session<br/>nobody asked for?"}
    Q3 -- "Yes" --> P4["PB-04 Remote access"]
    Q3 -- "No" --> Q4{"A new device<br/>on the network?"}
    Q4 -- "Yes" --> P3["PB-03 Unknown device"]
    Q4 -- "No" --> Q5{"Antivirus flags<br/>a USB stick?"}
    Q5 -- "Yes" --> P6["PB-06 Removable media"]
    Q5 -- "No" --> PX["Use PB-01's five steps<br/>and call the incident lead"]
```

| What you see | Start with |
|---|---|
| Screens locked, ransom note, many machines failing | PB-01 |
| Equipment moves by itself, logic or setpoints changed | PB-02 |
| A new device or box on the network | PB-03 |
| A remote session nobody asked for | PB-04 |
| A safety system trips or changes without a process reason | PB-05 |
| Antivirus flags a USB stick | PB-06 |
| Something else | Use PB-01's five steps as a general guide and call the incident lead |
