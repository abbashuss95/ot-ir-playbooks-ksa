# Tabletop exercises

[العربية](README.ar.md)

A tabletop exercise is a meeting where the team talks through an incident step by step. Nothing is touched on real systems. It is the easiest way to test your plan, and OTCC 2-12-1-7 and OTCC 3-1-1-6 ask for exercises like these.

## What you need

- A room (or a call) for **about 90 minutes**.
- 5 to 10 people: incident lead, shift supervisor or operations, OT engineer, IT or SOC, HSE, and someone from management for the last part.
- One **facilitator**, who reads the scenario and asks the questions. The facilitator does not play.
- One **note taker**.
- Printed copies of the [playbooks](../playbooks/README.md), the [severity table](../start-here/04-severity.md) and your contact sheet.

## How to run it

```mermaid
flowchart LR
    A["Rules<br/>5 min"] --> B["Setup<br/>5 min"] --> C["Injects and questions<br/>60 min"] --> D["Wrap-up and scorecard<br/>15 min"] --> E["Actions with owners<br/>after the session"]
```

1. **5 minutes:** the facilitator explains the rules: it is a safe space, there are no wrong answers, and the goal is to find gaps, not to blame people.
2. **5 minutes:** read the scenario setup aloud.
3. **60 minutes:** give each inject in order. After each one, ask its questions and let the team answer. Write down decisions, who made them, and any gap ("we don't know who has the firewall password").
4. **15 minutes:** wrap-up questions, then fill in the scorecard together.
5. **After:** turn each gap into an action with an owner and a date, using the [after action report](../templates/after-action-report.md).

## Scenarios

| ID | Sector | Scenario | Playbooks practiced |
|---|---|---|---|
| TT-01 | Oil and gas | [Pipeline SCADA and vendor access](TT-01-oil-gas-pipeline.md) | PB-04, PB-02, PB-05 |
| TT-02 | Electricity | [Unknown device in a substation](TT-02-electricity-substation.md) | PB-03, PB-02 |
| TT-03 | Water | [Ransomware at a desalination plant](TT-03-water-desalination.md) | PB-01, PB-06 |

All companies, sites, names and events in the scenarios are made up.

## Tips for facilitators

- Keep the pace. If the team gets stuck, note the gap and move on.
- Ask "who exactly?" and "how would you do that at 2 a.m.?" often.
- Push on reporting: "When do you report to the NCA, who does it, and what do you send?"
- Change details to fit your site, for example the system names or the shift pattern.
