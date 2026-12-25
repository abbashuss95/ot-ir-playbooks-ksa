# TT-03 Water: ransomware at a desalination plant

[العربية](TT-03-water-desalination.ar.md)

| | |
|---|---|
| **Sector** | Water and desalination |
| **Time** | About 90 minutes |
| **Playbooks practiced** | [PB-01](../playbooks/PB-01-ransomware-hmi-ews.md), [PB-06](../playbooks/PB-06-infected-removable-media.md) |
| **Controls exercised** | OTCC 2-12-1-3, OTCC 2-8-1-1, OTCC 3-1-1-1, OTCC 3-1-1-6, ECC 2-13-3-3 |

## Setup (read aloud)

*"Example Water Co." runs a reverse osmosis desalination plant that feeds a city through two pumping stations and a reservoir. The plant has six HMIs, two SCADA servers, a historian and an engineering workstation. Office IT and plant OT share one firewall. It is Tuesday, 06:10, at shift handover.*

## Injects

### Inject 1 (06:10)

Two HMIs in the control room show a black screen with a message demanding payment. A third HMI is very slow.

#### Questions

1. What do operators do first? Can they still see and control the plant?
2. Who do they call, and in what order?
3. What severity do you set?

> **Facilitator notes:** Operations checks the process and moves to manual where needed. PB-01 starting severity is high, very high if view or control is lost.

### Inject 2 (06:30)

The office IT team reports that several office PCs are also encrypted. The third HMI is now locked too.

#### Questions

1. Do you cut the IT/OT link at the firewall? Who decides, and who can do it right now?
2. Which OT machines do you disconnect, and which do you leave because operators need them?
3. How does the team talk if email is down?

> **Facilitator notes:** Expect: cut IT/OT at the boundary first, isolate infected OT machines with operations' agreement, switch to out-of-band communication.

### Inject 3 (07:15)

Operators are running the RO trains from local panels. The plant manager asks: "How long can we supply the city like this?"

#### Questions

1. How many hours of storage does the reservoir give? Who knows?
2. How many people does manual operation need, and for how long?
3. Is water quality still under control? How do you check without the HMI?

> **Facilitator notes:** OTCC 3-1-1-1 (minimum operations) in practice. Look for independent lab sampling and a staffing plan.

### Inject 4 (09:00)

The investigation finds that the first infected machine was the engineering workstation. A contractor plugged in a USB stick there yesterday to copy a report.

#### Questions

1. What do you do with the USB stick and the contractor's laptop?
2. Are your backups of HMI projects and PLC logic offline and clean? When were they last tested?
3. In what order do you rebuild and restore the systems?

> **Facilitator notes:** PB-06 for the media. PB-01 step 4 for recovery: restore sequence, clean media, check PLC logic against backups.

### Inject 5 (10:00)

Management asks about reporting to the NCA, and whether customers need to be told about a supply risk.

#### Questions

1. Who reports to the NCA, through which channel, and within which internal timeframe?
2. Does anyone else need a notice (the regulator, the client, SDAIA if personal data was hit in the office)?
3. Who speaks to the public, and what do they say?

> **Facilitator notes:** Point to [3. Reporting to the NCA](../start-here/03-nca-reporting.md). Look for a single spokesperson and messages approved by management.

## Wrap-up questions

1. Did operators know how to run the plant without HMIs?
2. Were the backups where we thought, and clean?
3. Why could a USB stick reach the engineering workstation?
4. Which three actions do we take first, who owns them, and by when?

## Scorecard

- [ ] Operators checked the process before anything else.
- [ ] The IT/OT link was cut quickly by someone with access.
- [ ] The team switched to an out-of-band channel.
- [ ] Storage hours and manual staffing were known.
- [ ] Water quality was checked independently.
- [ ] Offline backups existed and the restore order was clear.
- [ ] The team knew who reports to the NCA and how.
