# PB-04 Suspicious remote access, including vendor access

[العربية](PB-04-suspicious-remote-access.ar.md)

| | |
|---|---|
| **Playbook ID** | PB-04 |
| **Starting severity** | High |
| **Sectors** | Oil and gas, electricity, water |
| **Main controls** | OTCC 2-2-1-7, OTCC 2-4-1-10, OTCC 2-11-1-6, OTCC 2-11-1-10, OTCC 2-13-1-7, ECC 2-13-3-3 |

## When to use this playbook

- A remote session into OT (VPN, jump host, vendor remote tool) happens at a strange time, from a strange location, or with no approved request behind it.
- A vendor or contractor says "that wasn't us".
- A remote session runs commands or opens engineering software that the job didn't need.
- Remote access software appears on an HMI or workstation where it was never approved.

## Safety first

- If someone may be controlling the process remotely **right now**, the shift supervisor checks the process state first and decides whether to switch to local or manual control.
- Ending the session is usually safe for the process, but confirm with operations if the remote user was running a job such as a firmware update.

## Roles

| Role | Main job in this playbook |
|---|---|
| Incident lead | Runs the steps, decides severity and reporting |
| IT / SOC | Checks VPN, firewall and identity logs |
| OT engineer | Checks what the session touched |
| Vendor manager | Contacts the vendor through a known phone number |

## Steps

### 1. Detect and confirm

- [ ] Record the session details: account, source address, time, target machines.
- [ ] Call the vendor or account owner on a **known phone number** (from your contact sheet, not from an email) and ask whether the session was theirs.
- [ ] Check for an approved remote access request or permit for that time.
- [ ] If it was not approved, treat it as an incident.

### 2. Contain

- [ ] End the session and disable the account used.
- [ ] Disable the remote access path (VPN profile, jump host access, vendor tool) for that vendor or for all, depending on the risk.
- [ ] Remove any remote access software that was not approved, after taking evidence.
- [ ] Reset passwords and MFA for accounts that were used, from a clean machine.

### 3. Report

- [ ] Tell management and the vendor's security contact.
- [ ] Report to the NCA following your procedure.

### 4. Eradicate and recover

- [ ] Review what the session did: files moved, programs opened, logic downloaded. Check affected controllers with [PB-02](PB-02-unauthorized-plc-change.md).
- [ ] Find how the attacker got the credentials (phishing, reuse, a compromised vendor laptop).
- [ ] Bring remote access back only with MFA, approval per session and session recording.

### 5. After the incident

- [ ] Fill in the [after action report](../templates/after-action-report.md).
- [ ] Review all vendor accounts: who still needs access, and is it time-limited?

## Evidence to keep

VPN and jump host logs, session recordings, identity and MFA logs, firewall logs, the vendor's confirmation, and the incident log.

## Related

[PB-01 Ransomware](PB-01-ransomware-hmi-ews.md) · [PB-02 PLC change](PB-02-unauthorized-plc-change.md) · [Tabletop TT-01 oil and gas](../tabletop/TT-01-oil-gas-pipeline.md)
