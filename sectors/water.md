# Water and desalination

[العربية](water.ar.md)

## What the OT usually looks like

| Area | Typical systems |
|---|---|
| Desalination plants | DCS or PLCs for intake, pre-treatment, reverse osmosis or thermal units, chemical dosing, power supply |
| Treatment | Dosing control (chlorine and other chemicals), filtration, water quality analyzers |
| Transmission | Pumping stations, reservoirs, pipeline SCADA, remote valves |
| Distribution | District metering, pressure management, telemetry RTUs |

## What a bad day looks like

- **Chemical dosing changed:** wrong chemical levels are a public health risk.
- Pumping stations stop and reservoirs run low.
- HMIs at a plant are locked by ransomware, and operators run the plant by hand.

## What is different when you respond

- **Water quality first:** if dosing or quality readings may be wrong, the plant's water quality procedure comes first. Call the lab to sample independently, and don't trust the HMI alone.
- **Manual operation is common:** many plants can run by hand for a while. Know how long, and with how many people.
- **Reservoirs buy time:** know the storage hours per area, so you can tell management how long you have.
- **Public impact:** a supply problem becomes public quickly. Prepare communications with management early.

## Playbooks to print first

1. [PB-01 Ransomware](../playbooks/PB-01-ransomware-hmi-ews.md)
2. [PB-02 Dosing setpoint change](../playbooks/PB-02-unauthorized-plc-change.md)
3. [PB-04 Suspicious remote access](../playbooks/PB-04-suspicious-remote-access.md)
4. [PB-06 Infected USB](../playbooks/PB-06-infected-removable-media.md)

## Who to add to your contact sheet

Plant shift supervisor, water quality lab, chemical dosing engineer, pumping station operators, transmission control room, vendors' 24/7 lines, and your sector regulator's contact if your licence requires reporting.

## Practice

[Tabletop TT-03: ransomware at a desalination plant](../tabletop/TT-03-water-desalination.md)
