# Oil and gas

[العربية](oil-and-gas.ar.md)

## What the OT usually looks like

| Area | Typical systems |
|---|---|
| Wells and gathering | RTUs and PLCs at well sites, often linked by radio, VSAT or cellular |
| Pipelines | SCADA control room, leak detection, compressor and pumping stations, remote valves |
| Gas plants and refineries | DCS, safety systems (SIS), fire and gas systems, analyzers, historians |
| Terminals and tank farms | Tank gauging, loading control, metering |

## What a bad day looks like

- Loss of view or control in a pipeline control room, so operators can't see pressures or move valves.
- A safety system or fire and gas system that trips without reason, or worse, can't be trusted.
- Wrong readings from metering, affecting custody transfer.

## What is different when you respond

- **Remote sites:** many RTUs are far away. Agree in advance who can drive to a site, how long it takes, and which sites can run on local control.
- **Safety systems are everywhere:** use [PB-05](../playbooks/PB-05-safety-system-sis.md) whenever the SIS or fire and gas system is involved, and bring in process safety at once.
- **Many contractors and vendors:** remote vendor access is common. [PB-04](../playbooks/PB-04-suspicious-remote-access.md) is often the first playbook you need.
- **Leak detection and metering** run on the same SCADA. Losing them can be an environmental or commercial issue, not only an operations one.

## Playbooks to print first

1. [PB-04 Suspicious remote access](../playbooks/PB-04-suspicious-remote-access.md)
2. [PB-02 PLC or RTU change](../playbooks/PB-02-unauthorized-plc-change.md)
3. [PB-05 Safety system](../playbooks/PB-05-safety-system-sis.md)
4. [PB-01 Ransomware](../playbooks/PB-01-ransomware-hmi-ews.md)

## Who to add to your contact sheet

Pipeline control room supervisor, process safety engineer, fire and gas engineer, telecom team (radio and VSAT), each critical vendor's 24/7 support line, your sector regulator's contact if your licence requires reporting, and your clients' security contacts if your contract asks you to report to them.

## Practice

[Tabletop TT-01: pipeline SCADA and vendor access](../tabletop/TT-01-oil-gas-pipeline.md)
