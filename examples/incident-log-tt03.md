# Example: incident log from tabletop TT-03

[العربية](incident-log-tt03.ar.md)

> [!NOTE]
> **Exercise, not a real incident.** Everything below is made up, from one run of [TT-03](../tabletop/TT-03-water-desalination.md).

| | |
|---|---|
| Incident number | EX-2026-003 (exercise) |
| Site | Example Water Co., RO desalination plant |
| Incident lead | N. Example (cybersecurity) |
| Opened (date and time) | Tuesday, 06:12 |
| Playbook used | PB-01, then PB-06 |
| Current severity | Very high, lowered to high at 11:40 |

| Time | Who | What was seen or done | Decision or result |
|---|---|---|---|
| 06:10 | Control room operator | HMI-1 and HMI-2 show a black screen with a payment demand. HMI-3 is slow. | Calls the shift supervisor |
| 06:12 | Shift supervisor | Checks the process from HMI-4 and the local panels. RO trains running, dosing normal. | Opens the incident, calls the incident lead |
| 06:15 | Incident lead | Starting severity high (PB-01). Phone photos of both screens taken. | Calls the OT engineer and head of cybersecurity |
| 06:30 | IT on call | Several office PCs also encrypted. HMI-3 now locked. | Severity raised to very high |
| 06:34 | Network admin | IT/OT firewall rule set to block all traffic, as the agreed procedure says. | Approved by operations manager by phone |
| 06:40 | OT engineer | HMI-1, HMI-2, HMI-3 unplugged from the switch, left powered on. HMI-4 and HMI-5 kept for operators. | Operations agreed |
| 06:45 | Incident lead | Team moves to the phone bridge, because email is down. | Out-of-band channel in use |
| 07:15 | Shift supervisor | Two RO trains moved to local panel control. Lab asked to take independent samples every hour. | Reservoir storage about 14 hours |
| 07:40 | Head of cybersecurity | Senior management informed. Report to the NCA approved. | Reported through the agreed NCA channel at 07:52, reference noted |
| 09:00 | OT engineer | First infected machine was the engineering workstation. A contractor plugged in a USB stick there yesterday. | PB-06 started for the USB stick |
| 09:20 | Incident lead | USB stick and contractor laptop sealed and labelled. | Evidence log updated |
| 10:30 | OT engineer | PLC logic compared with the last approved backup: no differences found. | PLCs trusted |
| 11:40 | Incident lead | No further spread. Process stable on local control. | Severity lowered to high |
| 14:00 | OT engineer | HMI-1 rebuilt from clean vendor media, project restored from the offline backup. | Restore sequence continues |

## Evidence collected

| Item | Collected by | Time | Where it is kept |
|---|---|---|---|
| Phone photos of HMI screens | Incident lead | 06:15 | Evidence folder, offline laptop |
| IT/OT firewall logs export | Network admin | 07:05 | Evidence folder |
| Contractor USB stick, sealed bag EX-03-01 | OT engineer | 09:20 | Locked cabinet, control building |
| Engineering workstation disk image | OT engineer | 12:10 | Encrypted external disk EX-03-02 |

## Severity changes

| Time | From | To | Reason | Approved by |
|---|---|---|---|---|
| 06:30 | High | Very high | Office and more HMIs encrypted, spread in progress | Head of cybersecurity |
| 11:40 | Very high | High | Spread stopped, process stable | Head of cybersecurity |
