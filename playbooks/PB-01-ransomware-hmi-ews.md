# PB-01 Ransomware or wiper on an HMI or engineering workstation

[العربية](PB-01-ransomware-hmi-ews.ar.md)

| | |
|---|---|
| **Playbook ID** | PB-01 |
| **Starting severity** | High. Very high if operators lose view or control, or more than one site is hit. |
| **Sectors** | Oil and gas, electricity, water |
| **Main controls** | OTCC 2-12-1-1, OTCC 2-12-1-2, OTCC 2-12-1-3, OTCC 2-8-1-1, OTCC 3-1-1-5, ECC 2-13-3-3 |

## When to use this playbook

Use it when one or more of these happens on a Windows machine in the OT network (HMI, engineering workstation, SCADA or historian server, jump host):

- A ransom note appears, or files suddenly have a strange extension.
- Screens go black, show errors, or the machine won't start.
- Antivirus or endpoint protection reports ransomware or mass file changes.
- Several machines fail at about the same time.

## Safety first

- Ask the shift supervisor: **can operators still see and control the process?** If not, operations switches to the site's manual or local control procedure **now**. That is their call, not yours.
- Don't power off PLCs, controllers or safety systems. Ransomware on Windows usually does not change the controllers, but check before you trust them (step 4).

## Roles

| Role | Main job in this playbook |
|---|---|
| Incident lead | Runs the steps, keeps the timeline, decides escalation and reporting |
| Shift supervisor | Keeps the process safe, approves any isolation |
| OT engineer | Identifies affected machines, checks PLCs, restores |
| IT / SOC | Checks the IT side and the IT/OT boundary for spread |
| Vendor | Supplies clean installation media and recovery steps |

## Steps

### 1. Detect and confirm (first minutes)

- [ ] Record the time, who noticed it and what they saw, in the [incident log](../templates/incident-log.md).
- [ ] Take photos of the screens with a phone, including any ransom note. Don't type on the affected machine.
- [ ] List the affected machines and where they sit (site, area, network level).
- [ ] Ask the shift supervisor about the process state: normal, degraded or stopped.
- [ ] Set the starting severity using [the severity table](../start-here/04-severity.md).
- [ ] Call the incident lead and, at high or very high, the head of cybersecurity.

### 2. Contain (agree every step with operations)

- [ ] **Cut the IT/OT link first:** block traffic at the IT/OT firewall or DMZ, as the agreed procedure says. This stops spread from or to IT.
- [ ] Disconnect affected Windows machines from the network **if operations agrees** and the machine is not the only way to see the process. Leave them powered on if possible, to keep evidence in memory.
- [ ] Disable remote access into the OT network (VPN, vendor access, jump host) until you know how the attacker got in.
- [ ] Reset passwords of accounts used on the affected machines, starting with administrator and shared accounts. Do this from a clean machine.
- [ ] Switch team communications to the agreed out-of-band channel if email or chat might be affected.

### 3. Report

- [ ] Inform management and get approval for external notices.
- [ ] Report to the NCA following your procedure and [3. Reporting to the NCA](../start-here/03-nca-reporting.md). Use the [report checklist](../templates/nca-report-checklist.md).
- [ ] Check whether the regulator, the client or SDAIA must be told.
- [ ] Don't contact the attackers and don't pay. That is a decision for senior management and legal.

### 4. Eradicate and recover

- [ ] Keep evidence before wiping: copies of logs, the ransom note, a sample of an encrypted file, and disk images if the team can take them.
- [ ] Check PLC and controller logic against the last approved backup before you trust them.
- [ ] Rebuild affected machines from clean, vendor-approved media. Don't just "decrypt and continue".
- [ ] Restore HMI projects, configurations and historian data from **offline** backups that you have checked are clean.
- [ ] Bring systems back **in the order the process needs** (your restore sequence). Usually: network and domain services, then SCADA servers, then HMIs, then historian and reporting.
- [ ] Watch the restored machines and the network closely for at least a few days.
- [ ] Reconnect IT/OT and remote access only after the entry point is closed.

### 5. After the incident

- [ ] Hold a lessons learned meeting within two weeks and fill in the [after action report](../templates/after-action-report.md).
- [ ] Find the root cause: how did it get in, and why did it spread?
- [ ] Update backups, segmentation, remote access and this playbook.

## Evidence to keep

Photos of screens, ransom note text, list of affected machines with times, firewall and VPN logs, antivirus alerts, Windows event logs, disk images where possible, and the incident log.

## Related

[PB-04 Suspicious remote access](PB-04-suspicious-remote-access.md) · [PB-06 Infected USB or removable media](PB-06-infected-removable-media.md) · [Tabletop TT-03 water](../tabletop/TT-03-water-desalination.md)
