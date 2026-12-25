# PB-06 Infected USB stick or removable media

[العربية](PB-06-infected-removable-media.ar.md)

| | |
|---|---|
| **Playbook ID** | PB-06 |
| **Starting severity** | Medium. High if the malware ran on an HMI, engineering workstation or server. |
| **Sectors** | Oil and gas, electricity, water |
| **Main controls** | OTCC 2-3-1-8, OTCC 2-3-1-9, OTCC 2-3-1-1, OTCC 2-11-1-7, ECC 2-13-3-4 |

## When to use this playbook

- Antivirus or a scanning station flags malware on a USB stick, external disk or laptop meant for OT.
- A USB stick was plugged into an OT machine without going through the scanning station.
- A contractor's or vendor's media turns out to be infected.

## Safety first

- Don't pull a USB stick out of a running HMI in the middle of an operator action. Tell the operator first.
- Don't plug the stick into another machine "to check it".

## Roles

| Role | Main job in this playbook |
|---|---|
| Incident lead | Decides severity, runs the steps |
| OT engineer | Checks the OT machines the media touched |
| Contractor or vendor owner | Explains where the media came from |

## Steps

### 1. Detect and confirm

- [ ] Record the time, the media, its owner, and every machine it was plugged into.
- [ ] Note the malware name and file details from the antivirus alert.
- [ ] Ask: did the file run, or was it only detected?

### 2. Contain

- [ ] Remove the media and keep it in a sealed, labelled bag as evidence.
- [ ] If the malware ran on an OT machine, isolate that machine with operations' agreement, and switch to [PB-01](PB-01-ransomware-hmi-ews.md) if there are signs of encryption or spreading.
- [ ] Scan the other machines it touched, using an approved method that won't disturb operation.

### 3. Report

- [ ] Tell the media owner's company and your management.
- [ ] Share the malware details (file hashes) with the NCA through your procedure if the case is in scope.

### 4. Eradicate and recover

- [ ] Clean or rebuild affected machines.
- [ ] Find out where the infection came from (the contractor's laptop, a home PC).

### 5. After the incident

- [ ] Fill in the [after action report](../templates/after-action-report.md).
- [ ] Remind staff and contractors of the scanning station rule, and block USB ports where possible.

## Evidence to keep

The media itself, antivirus alerts, the list of machines it touched, and the incident log.

## Related

[PB-01 Ransomware](PB-01-ransomware-hmi-ews.md) · [PB-03 Unknown device](PB-03-unknown-device.md)
