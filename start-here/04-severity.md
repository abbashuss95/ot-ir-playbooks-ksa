# 4. Severity levels for OT incidents (an example to adapt)

[العربية](04-severity.ar.md)

ECC 2-13-3-2 asks for an incident classification. The NCA's standard template uses four levels: **very high, high, medium and low**. The criteria below are **an example written for OT sites**. They are not the NCA's criteria. Adapt them to your own policy, then get them approved.

Pick the **highest** level that any row matches. When in doubt, pick the higher level and lower it later.

| Level | Safety and environment | The process | Systems affected | Examples |
|---|---|---|---|---|
| **Very high** | Any risk to people or the environment, or a safety system (SIS) is affected | Process stopped, out of control, or operators can't see or control it | Many sites, or the control system core (SCADA servers, DCS, PLCs) | Ransomware on all HMIs of a pumping station; unauthorized change to SIS logic |
| **High** | No direct risk, but safety margins are reduced | Degraded: running with workarounds or manual operation | Control level devices or servers at one site (HMI, engineering workstation, historian) | Malware on an engineering workstation; unexplained PLC logic change; attacker using vendor remote access |
| **Medium** | None | Running normally | OT DMZ, a single non-critical workstation, contained quickly | Infected USB stick caught on a jump host; unknown laptop found on the OT network and removed |
| **Low** | None | Running normally | No OT asset compromised | Failed login attempts blocked at the IT/OT firewall; phishing email to an operator that was not opened |

## Who to call at each level (example)

| Level | Tell within the organization | External reporting |
|---|---|---|
| Very high | Incident lead, operations manager, HSE, site manager, head of cybersecurity, senior management, at once | Report to the NCA as your procedure requires. Prepare regulator and client notices. |
| High | Incident lead, operations, OT engineer, head of cybersecurity, at once | Report to the NCA as your procedure requires |
| Medium | Incident lead, OT engineer, same shift | Decide with the head of cybersecurity, following your procedure |
| Low | Record it, review in the weekly security meeting | Normally none, but share indicators if useful |

> [!NOTE]
> The NCA does not publish fixed reporting hours in ECC. Write your own timeframes into your incident procedure, get them approved, and follow them. See [3. Reporting to the NCA](03-nca-reporting.md).

Back: [3. Reporting to the NCA](03-nca-reporting.md) · Next: [the playbooks](../playbooks/README.md)
