# TT-01 Oil and gas: pipeline SCADA and vendor access

[العربية](TT-01-oil-gas-pipeline.ar.md)

| | |
|---|---|
| **Sector** | Oil and gas |
| **Time** | About 90 minutes |
| **Playbooks practiced** | [PB-04](../playbooks/PB-04-suspicious-remote-access.md), [PB-02](../playbooks/PB-02-unauthorized-plc-change.md), [PB-05](../playbooks/PB-05-safety-system-sis.md) |
| **Controls exercised** | OTCC 2-12-1-7, OTCC 3-1-1-6, OTCC 2-11-1-6, ECC 2-13-3-3 |

## Setup (read aloud)

*"Example Pipeline Co." runs a 300 km crude oil pipeline with three pumping stations, controlled from one SCADA control room. A SCADA vendor supports the system remotely through a jump host in the OT DMZ. It is Thursday, 23:40. The night shift has four people in the control room and one OT engineer on call at home.*

## Injects

### Inject 1 (23:40)

The OT monitoring tool raises an alert: a remote session through the jump host to the SCADA engineering workstation, using the vendor's account. Nobody has a permit for vendor work tonight.

#### Questions

1. Who sees this alert at 23:40, and who do they call?
2. How do you check with the vendor? Which phone number do you use?
3. What severity would you set now?

> **Facilitator notes:** Good answers call the vendor on a number from the contact sheet, not from an email, and look for an approved request. Starting severity per PB-04 is high.

### Inject 2 (23:55)

The vendor's on-call engineer says nobody from their side is connected. The session is still active.

#### Questions

1. Who is allowed to end the session and disable the account? How fast can they do it?
2. Does ending the session affect operations? Who confirms?
3. Who else must you tell now?

> **Facilitator notes:** Look for: end session, disable the account, close the vendor remote path, tell the incident lead and head of cybersecurity. Check that someone on night shift has the access to do it.

### Inject 3 (00:20)

The control room reports that the discharge pressure setpoint at Pumping Station 2 changed from its usual value. Operators did not change it. Pressures are still within limits.

#### Questions

1. Who decides whether to run Station 2 in local or manual control?
2. How do you find out what else the session changed?
3. Do you restore the setpoint now, or first compare with the backup? Who decides?

> **Facilitator notes:** This is now PB-02. Operations decides on local or manual. The OT engineer compares logic and setpoints with the approved backup. Severity may go to very high if control is in doubt.

### Inject 4 (00:45)

The OT engineer, now online, sees that the session also opened the engineering software for the station's safety system (SIS). No change is visible yet.

#### Questions

1. Who leads now? What changes when the SIS is involved?
2. Do you shut down Station 2? Who has the authority?
3. What do you tell senior management, and when?

> **Facilitator notes:** PB-05 applies: process safety and operations lead. Expect a discussion of safe shutdown versus continued operation with extra checks. Severity is very high.

### Inject 5 (01:30)

Senior management asks: "Do we have to report this to the NCA? Who does it, how, and what do we say?"

#### Questions

1. Is your organization in scope of ECC? Who is authorized to report?
2. Which channel do you use, and is your account on it working?
3. What information do you have ready, and what is still missing?

> **Facilitator notes:** Point to [3. Reporting to the NCA](../start-here/03-nca-reporting.md) and the [report checklist](../templates/nca-report-checklist.md). A strong team knows its reporting owner, its channel and its own internal timeframe without searching.

## Wrap-up questions

1. What went well?
2. What did we not know, or not have access to, at night?
3. What would we change in our vendor remote access process?
4. Which three actions do we take first, who owns them, and by when?

## Scorecard

- [ ] The alert reached a person who knew what to do within minutes.
- [ ] The vendor was checked on a known phone number.
- [ ] Someone on night shift could end the session and disable the account.
- [ ] Operations made every process decision.
- [ ] Process safety joined as soon as the SIS was mentioned.
- [ ] The team knew who reports to the NCA, through which channel, and within which internal timeframe.
- [ ] The team kept a timeline throughout.
