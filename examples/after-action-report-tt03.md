# Example: after action report from tabletop TT-03

[العربية](after-action-report-tt03.ar.md)

> [!NOTE]
> **Exercise, not a real incident.** Everything below is made up, from one run of [TT-03](../tabletop/TT-03-water-desalination.md).

## Summary

| | |
|---|---|
| Incident or exercise | Tabletop TT-03, ransomware at a desalination plant |
| Date(s) | One morning, 90 minutes |
| Site | Example Water Co., RO desalination plant |
| Final severity | Very high, then high |
| Playbook(s) used | PB-01, PB-06 |
| Written by | Facilitator |
| Reviewed by | Head of cybersecurity, operations manager |

## What happened, in five lines or fewer

In the exercise, ransomware locked three HMIs and several office PCs at shift handover. Operators kept the plant running from local panels. The team cut the IT/OT link 24 minutes after the first sign and reported to the NCA within about two hours. The entry point was a contractor's USB stick plugged into the engineering workstation the day before.

## Timeline

| Time | Event |
|---|---|
| 06:10 | First sign: two HMIs locked |
| 06:12 | Detected and incident opened |
| 06:15 | Incident lead informed |
| 06:40 | Contained: IT/OT link cut, infected HMIs unplugged |
| 07:52 | Reported to the NCA |
| 14:00 (and later) | Normal operation restored, step by step |

## Root cause

- **How did it start?** A contractor copied a report with a USB stick on the engineering workstation, without using the scanning station.
- **Why wasn't it stopped earlier?** The engineering workstation had USB ports open and its antivirus signatures were two months old.
- **Why did it spread?** The engineering workstation could reach all HMIs and the office network through a broad firewall rule.

## Impact

- On safety: none. Water quality stayed in range, confirmed by lab samples.
- On the process: about eight hours on local control for two RO trains.
- On data: historian data for the morning was lost, then rebuilt from the field devices.
- Cost or time lost: overtime for two extra operators on manual control.

## What went well

1. Operators checked the process first and moved to local control calmly.
2. The out-of-band phone bridge was set up within minutes.
3. Offline backups of HMI projects and PLC logic existed and were clean.

## What to improve

1. Only one person on night shift knew how to change the IT/OT firewall rule.
2. Nobody knew exactly who was allowed to report to the NCA, which cost 20 minutes.
3. The scanning station rule was not enforced for contractors.

## Actions

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Train two more people per shift on the IT/OT isolation rule | Network team lead | In 30 days | Open |
| 2 | Name the NCA reporting owner and a backup in the contact sheet | Head of cybersecurity | In 7 days | Open |
| 3 | Block USB ports on the engineering workstation, allow only the scanning station | OT engineer | In 30 days | Open |
| 4 | Narrow the firewall rule between the engineering workstation and the office network | Network team lead | In 60 days | Open |

## Updates to make

- [x] Playbooks: add "who can change the IT/OT rule at night" to PB-01
- [x] Contact sheet: NCA reporting owner and backup
- [ ] Asset inventory
- [x] Backups and restore sequence: write the restore order on paper in the control room
- [x] Training and the next exercise: run TT-01 next quarter
