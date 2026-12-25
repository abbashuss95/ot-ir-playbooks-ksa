# TT-02 Electricity: unknown device in a substation

[العربية](TT-02-electricity-substation.ar.md)

| | |
|---|---|
| **Sector** | Electricity |
| **Time** | About 90 minutes |
| **Playbooks practiced** | [PB-03](../playbooks/PB-03-unknown-device.md), [PB-02](../playbooks/PB-02-unauthorized-plc-change.md) |
| **Controls exercised** | OTCC 2-12-1-7, OTCC 2-11-1-8, OTCC 2-13-1-7, ECC 2-13-3-3 |

## Setup (read aloud)

*"Example Grid Co." operates 40 unmanned transmission substations, monitored from one control center. Substations use protection relays and bay controllers on a station network, with an RTU linking each substation to the control center SCADA. A contractor team has been upgrading cabling at Substation 17 this week.*

## Injects

### Inject 1 (Sunday, 10:15)

The network monitoring tool alerts on a new device at Substation 17. Its MAC address belongs to a maker of small industrial cellular routers. It is not in the asset inventory.

#### Questions

1. Who receives this alert, and what do they check first?
2. How do you find out whether the contractor installed it?
3. What severity do you set?

> **Facilitator notes:** PB-03 step 1: asset inventory, permits, contractor supervisor. Medium to start, high if nobody can explain it.

### Inject 2 (10:40)

The contractor supervisor says their team did not install any router. The device is talking to an address on the internet.

#### Questions

1. Who can go to Substation 17, and how long does it take?
2. Can you disable the switch port remotely? Would that affect protection or SCADA traffic? Who confirms?
3. Who do you tell now?

> **Facilitator notes:** Severity becomes high. The control center must agree before any action at the substation. Good teams block the outside address at the firewall too.

### Inject 3 (11:30)

The field technician finds a small router inside a relay panel, connected to the station switch. They take photos.

#### Questions

1. What does the technician do with the device? Who keeps it?
2. What evidence do you collect at the site?
3. How do you check the relays and controllers it could reach?

> **Facilitator notes:** Photos, keep the device powered and sealed, chain of custody. Then PB-02: compare relay settings with the approved settings files.

### Inject 4 (13:00)

The protection engineer finds that one relay's settings differ from the approved file. The change is small, but nobody can explain it.

#### Questions

1. Is the protection still safe? Who decides whether to take the bay out of service?
2. Do you check other substations? Which ones first?
3. When and how do you report to the NCA?

> **Facilitator notes:** Look for checking sister substations with the same relay model or contractor, and a clear reporting owner and internal timeframe.

## Wrap-up questions

1. How did the device get in without anyone noticing?
2. Were our asset inventory and switch port settings good enough?
3. What do we change in how contractors work at unmanned sites?
4. Which three actions do we take first, who owns them, and by when?

## Scorecard

- [ ] The alert was checked against the asset inventory quickly.
- [ ] The contractor was asked before anyone acted.
- [ ] The control center agreed before any action at the substation.
- [ ] Evidence was photographed and kept sealed.
- [ ] Relay settings were compared with approved files.
- [ ] Sister substations were checked.
- [ ] The team knew who reports to the NCA and how.
