# Electricity

[العربية](electricity.ar.md)

## What the OT usually looks like

| Area | Typical systems |
|---|---|
| Generation | DCS and turbine control, excitation and governor controls, plant safety systems |
| Transmission | Substation automation (protection relays, bay controllers, IEC 61850 networks), RTUs, SCADA/EMS at the control center |
| Distribution | Distribution SCADA, remote switches and reclosers, feeder automation, smart meters |
| Telecom | Utility fiber, microwave and radio links that carry protection and SCADA traffic |

## What a bad day looks like

- Breakers opened by someone who isn't the control center, causing outages.
- Protection relay settings changed, so faults aren't cleared correctly.
- The control center loses its SCADA view of substations.

## What is different when you respond

- **The grid is shared:** actions at one substation or plant can affect others. Involve the control center (dispatch) before you isolate anything that carries SCADA or protection traffic.
- **Protection relays are controllers too:** an unexpected settings change is a [PB-02](../playbooks/PB-02-unauthorized-plc-change.md) case. Compare with the approved settings file.
- **Many identical substations:** if one is hit, check its sisters quickly for the same device, account or change.
- **Field crews:** decide in advance who can go to unmanned substations and operate locally.

## Playbooks to print first

1. [PB-02 Controller or relay change](../playbooks/PB-02-unauthorized-plc-change.md)
2. [PB-03 Unknown device in a substation](../playbooks/PB-03-unknown-device.md)
3. [PB-04 Suspicious remote access](../playbooks/PB-04-suspicious-remote-access.md)
4. [PB-01 Ransomware](../playbooks/PB-01-ransomware-hmi-ews.md)

## Who to add to your contact sheet

Control center shift engineer, protection engineer, substation maintenance supervisor, telecom team, relay and SCADA vendors' 24/7 lines, and your sector regulator's contact if your licence requires reporting.

## Practice

[Tabletop TT-02: unknown device in a substation](../tabletop/TT-02-electricity-substation.md)
