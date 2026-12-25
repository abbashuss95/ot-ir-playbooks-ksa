# PB-05 Suspected cyber incident affecting a safety system (SIS)

[العربية](PB-05-safety-system-sis.ar.md)

| | |
|---|---|
| **Playbook ID** | PB-05 |
| **Starting severity** | Very high |
| **Sectors** | Oil and gas, electricity, water |
| **Main controls** | OTCC 2-12-1-5, OTCC 2-3-1-5, OTCC 2-11-1-5, OTCC 3-1-1-5, OTCC 2-12-1-4, ECC 2-13-3-3 |

## When to use this playbook

- A safety instrumented system (SIS) trips with no process reason, or more than once.
- The SIS controller shows an unexpected mode, key switch position, program change or diagnostic fault.
- Network monitoring shows engineering traffic to the SIS that was not planned.
- Any other playbook finds that an attacker could reach the SIS network.

## Safety first

> [!WARNING]
> The safety system protects people. **Process safety and operations lead this incident.** Cybersecurity supports them. Follow the site's emergency and process safety procedures first.

- Never bypass, disable or reset safety functions to "keep running" without the approval your safety procedures require.
- If the SIS may not be reliable, operations decides whether the unit must be shut down safely.

## Roles

| Role | Main job in this playbook |
|---|---|
| Operations manager | Decides on safe operation or shutdown |
| Process safety (HSE) | Judges whether safety functions are still reliable |
| OT / SIS engineer | Checks SIS logic, mode and diagnostics |
| Incident lead | Runs the cyber side, evidence, reporting |
| SIS vendor | Verifies the controller and supports recovery |

## Steps

### 1. Detect and confirm

- [ ] Record the time, the SIS involved and what was seen.
- [ ] Operations and process safety decide on the process state first.
- [ ] The SIS engineer checks: mode and key switch position, last program change time, diagnostics. Don't change anything yet.
- [ ] Compare the SIS logic with the approved version, with the vendor if needed.
- [ ] Set the severity to very high until the SIS is shown to be clean.

### 2. Contain

- [ ] Physically or logically disconnect the SIS engineering workstation from the network, if operations agrees.
- [ ] Put the SIS key switch in the run position if your procedure allows, to block program changes.
- [ ] Block all remote access paths that can reach the SIS network.
- [ ] Check the basic process control system (DCS or PLCs) using [PB-02](PB-02-unauthorized-plc-change.md).

### 3. Report

- [ ] Inform senior management, HSE and the site manager at once.
- [ ] Report to the NCA following your procedure. Mention that a safety system is involved.
- [ ] Prepare notices for the sector regulator if your rules require it.

### 4. Eradicate and recover

- [ ] Keep evidence: SIS logs, the current program, engineering workstation disk image, network records.
- [ ] Restore SIS logic only with the SIS vendor and process safety, following your safety system management procedures, and test the safety functions before restart.
- [ ] Rebuild the SIS engineering workstation from clean media.

### 5. After the incident

- [ ] Fill in the [after action report](../templates/after-action-report.md) with process safety.
- [ ] Review SIS separation from the control network, key switch practice and alerts on SIS program changes.

## Evidence to keep

SIS diagnostics and event logs, program files before restore, engineering workstation images, network records, operator logs and the incident log.

## Related

[PB-02 PLC change](PB-02-unauthorized-plc-change.md) · [Tabletop TT-01 oil and gas](../tabletop/TT-01-oil-gas-pipeline.md)
