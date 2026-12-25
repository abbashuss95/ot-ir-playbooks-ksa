# 1. OT incident response in plain words

[العربية](01-ot-ir-basics.ar.md)

## What is OT, and why is an OT incident different?

**OT (Operational Technology)** is the equipment that runs a physical process: the PLCs that open valves, the HMI screens operators watch, the SCADA servers that collect readings from a pipeline, a substation or a desalination plant.

In IT, the first goal is usually to protect data. In OT, the first goals are:

1. **People's safety.**
2. **The environment and the equipment.**
3. **Keeping the process running, or stopping it safely.**
4. Then data.

That changes how you respond. In IT you might unplug an infected laptop at once. In OT, unplugging the wrong cable can stop a pump, trip a turbine or blind the operators. **Every containment step in OT is agreed with the operations team first.**

## The four phases (the same as IT, with OT care)

```mermaid
flowchart LR
    P["Prepare"] --> D["Detect and analyze"] --> C["Contain, eradicate, recover"] --> L["Learn"] --> P
```

| Phase | In plain words | OT twist |
|---|---|---|
| **Prepare** | Have a plan, contacts, backups and training before anything happens. | Keep offline backups of PLC logic and HMI projects. Know who can stop the process safely. |
| **Detect and analyze** | Notice something is wrong and find out what it is. | Many OT devices have no logs. Network monitoring and operator reports matter a lot. |
| **Contain, eradicate, recover** | Stop it spreading, remove it, bring systems back. | Isolate at network boundaries, not by pulling random cables. Restore in the order the process needs. |
| **Learn** | Find the root cause and fix the gaps. | Feed lessons into drills, change management and the next tabletop. |

## Who is involved?

| Role | What they do in an incident |
|---|---|
| **Incident lead** (cybersecurity) | Runs the response, keeps the timeline, decides when to escalate and report. |
| **Operations / shift supervisor** | Decides anything that touches the process. Has the final word on safety. |
| **OT / control engineer** | Knows the PLCs, HMIs and network. Checks logic, restores from backup. |
| **HSE / process safety** | Joins when safety systems (SIS) or physical risk are involved. |
| **IT / SOC** | Helps with Windows machines, firewalls, logs and the IT side of the boundary. |
| **Vendor / integrator** | Supports their system, provides clean software and recovery steps. |
| **Management and communications** | Approve external reporting, talk to staff, media and regulators. |

In a small site, one person may hold several roles. That is fine. Write down who holds which role **before** an incident, in [the contact sheet](../templates/contact-sheet.md).

## How to use this repository

1. Read [the golden rules](02-golden-rules.md). They fit on one page.
2. Read [what the NCA asks for](03-nca-reporting.md) so you know when and how to report.
3. Pick your sector page: [oil and gas](../sectors/oil-and-gas.md), [electricity](../sectors/electricity.md) or [water](../sectors/water.md).
4. Print the [playbooks](../playbooks/README.md) that fit your site and keep them where the response team can reach them, including offline.
5. Run one [tabletop exercise](../tabletop/README.md) with your team. It takes about 90 minutes and needs only a room and these pages.

Next: [2. Golden rules](02-golden-rules.md)
