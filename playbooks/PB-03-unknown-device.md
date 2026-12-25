# PB-03 Unknown or unauthorized device on the OT network

[العربية](PB-03-unknown-device.ar.md)

| | |
|---|---|
| **Playbook ID** | PB-03 |
| **Starting severity** | Medium. High if the device talks to controllers or the internet, or nobody can explain it. |
| **Sectors** | Oil and gas, electricity, water |
| **Main controls** | OTCC 2-11-1-8, OTCC 2-1-1-1, OTCC 2-3-1-13, OTCC 2-5-1-3, OTCC 2-13-1-7, ECC 2-13-3-2 |

## When to use this playbook

- Network monitoring alerts on a new IP or MAC address in an OT zone.
- Someone finds a laptop, a small box, a wireless router or a 4G modem connected inside a cabinet or control room.
- A switch port that should be unused is suddenly up.
- A device starts talking to the internet or to an outside address from inside OT.

## Safety first

- Don't unplug a device you can't identify until the OT engineer confirms it is not part of the process. Some field devices and gateways look like "unknown boxes".
- Never connect your own laptop to "check" the device.

## Roles

| Role | Main job in this playbook |
|---|---|
| Incident lead | Runs the steps, decides severity and reporting |
| OT engineer | Identifies the device and its role |
| Shift supervisor | Confirms that removing it is safe |
| Physical security | Checks camera footage and access records for the area |

## Steps

### 1. Detect and confirm

- [ ] Record the time, place (site, room, cabinet, switch port) and how it was found.
- [ ] Check the **asset inventory**: is this IP, MAC address or device already known?
- [ ] Ask the shift, the engineering team and contractors on site whether anyone installed it. Check permits and the visitor log.
- [ ] Look up the device's vendor from its MAC address in your monitoring tool. Note what it talks to (which controllers, which ports, any outside addresses).
- [ ] If nobody can explain it, treat it as an incident and set the severity.

### 2. Contain

- [ ] Take photos of the device, its cables and labels before touching anything.
- [ ] With operations' agreement, disable its switch port or unplug it. Keep the device powered if possible and hand it to the incident lead in a sealed, labelled bag.
- [ ] If it had a wireless or cellular modem, check for other devices like it on the same site.
- [ ] Block any outside addresses it contacted at the firewall.

### 3. Report

- [ ] Tell management and physical security.
- [ ] At high, report to the NCA following your procedure.

### 4. Eradicate and recover

- [ ] Check the controllers and machines it talked to for changes (see [PB-02](PB-02-unauthorized-plc-change.md)).
- [ ] Review camera footage and access records to find who connected it.
- [ ] If it turns out to be an approved device that was never registered, add it to the asset inventory and fix the process gap.

### 5. After the incident

- [ ] Fill in the [after action report](../templates/after-action-report.md).
- [ ] Disable unused switch ports, lock cabinets, and keep the asset inventory current.

## Evidence to keep

Photos, the device itself, switch port and monitoring logs, access and visitor records, camera footage, and the incident log.

## Related

[PB-02 PLC change](PB-02-unauthorized-plc-change.md) · [PB-06 Removable media](PB-06-infected-removable-media.md) · [Tabletop TT-02 electricity](../tabletop/TT-02-electricity-substation.md)
