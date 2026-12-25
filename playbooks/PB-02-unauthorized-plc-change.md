# PB-02 Unauthorized or unexplained PLC logic or setpoint change

[العربية](PB-02-unauthorized-plc-change.ar.md)

| | |
|---|---|
| **Playbook ID** | PB-02 |
| **Starting severity** | High. Very high if it affects safety, a safety system (SIS), or the process is out of control. |
| **Sectors** | Oil and gas, electricity, water |
| **Main controls** | OTCC 2-11-1-5, OTCC 1-5-3-4, OTCC 1-5-3-5, OTCC 2-8-1-2, OTCC 2-12-1-2, OTCC 2-12-1-3, ECC 2-13-3-3 |

## When to use this playbook

- Network monitoring shows a program download, a mode change (for example to "program" or "remote") or an online edit on a controller, with no approved change behind it.
- The logic or a setpoint in a PLC no longer matches the approved backup.
- Operators see equipment behave in a way nobody commanded: a valve moves, a pump starts, a setpoint changes by itself.
- An alarm limit or interlock has been changed or bypassed without a permit.

## Safety first

- **This can be a safety event.** The shift supervisor decides at once whether to move the affected unit to manual, local control or a safe shutdown, using the site's normal procedures.
- If the change touches a safety system (SIS), also use [PB-05](PB-05-safety-system-sis.md) and call process safety (HSE) now.
- Don't "fix" the logic by downloading a backup right away. First confirm what changed and that the backup itself is clean, unless operations needs it immediately for safety.

## Roles

| Role | Main job in this playbook |
|---|---|
| Incident lead | Runs the steps, keeps the timeline, decides escalation and reporting |
| Shift supervisor | Keeps the process safe, decides manual or shutdown |
| OT / control engineer | Compares logic, identifies the change and the source |
| HSE / process safety | Joins if any safety function or interlock is involved |
| Vendor | Helps compare logic and restore safely |

## Steps

### 1. Detect and confirm

- [ ] Record the time, the controller, what changed and how it was noticed in the [incident log](../templates/incident-log.md).
- [ ] Ask: **is there an approved change, a work permit or a maintenance job that explains it?** Check with the shift, the engineering team and contractors working on site. Many alerts end here.
- [ ] If there is no approved change, treat it as an incident and set the severity.
- [ ] From network monitoring, find **which machine** sent the change (its IP address and name), and when.
- [ ] Note the controller's current mode and key switch position, without changing them.

### 2. Contain (agree every step with operations)

- [ ] Isolate the machine that sent the change (often an engineering workstation or a jump host) from the network, if operations agrees.
- [ ] Block remote access paths into that network level.
- [ ] Where the controller has a physical key or mode switch, ask the OT engineer and operations whether to put it in "run" to block further changes.
- [ ] Check other controllers that the same machine can reach for similar changes.

### 3. Report

- [ ] Tell management. At high or very high, report to the NCA following your procedure and [3. Reporting to the NCA](../start-here/03-nca-reporting.md).
- [ ] Tell the vendor if their system is involved.

### 4. Eradicate and recover

- [ ] Save a copy of the **changed** logic as evidence before you restore anything.
- [ ] Compare it with the last approved version and list every difference.
- [ ] Restore the approved logic and setpoints with the OT engineer, using a clean engineering workstation, following the normal change process (or the emergency change process).
- [ ] Test the restored functions with operations before normal operation.
- [ ] Investigate the sending machine as in [PB-01](PB-01-ransomware-hmi-ews.md) step 4: evidence first, then rebuild if it is compromised.

### 5. After the incident

- [ ] Fill in the [after action report](../templates/after-action-report.md).
- [ ] Review why the change was possible: shared passwords, controllers left in remote or program mode, no alert on program downloads.
- [ ] Make sure logic backups are taken after every approved change.

## Evidence to keep

The changed logic file, the approved backup it was compared with, network monitoring alerts and session records, engineering software logs, the list of people and contractors on site, and the incident log.

## Related

[PB-05 Safety system](PB-05-safety-system-sis.md) · [PB-04 Suspicious remote access](PB-04-suspicious-remote-access.md) · [Tabletop TT-01 oil and gas](../tabletop/TT-01-oil-gas-pipeline.md)
