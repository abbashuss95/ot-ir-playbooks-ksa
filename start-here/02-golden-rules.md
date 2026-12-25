# 2. Golden rules for any OT incident

[العربية](02-golden-rules.ar.md)

Print this page and put it next to the control room phone.

1. **Safety first.** If anyone could get hurt, follow your site's emergency procedure before anything cyber.
2. **Operations decides the process.** Never stop, restart, power off or change a PLC, HMI or safety system without the shift supervisor's agreement.
3. **Don't power off by reflex.** A running machine holds evidence in memory, and a cold restart can make the process worse. Isolate on the network first, if operations agrees.
4. **Don't scan the OT network.** Active scans and unknown tools can crash old devices. Use the monitoring you already have, or ask the OT engineer.
5. **Don't plug in your own laptop or USB stick.** Use only approved, clean tools.
6. **Isolate at the boundary.** The safest first cut is usually between IT and OT (the firewall or the DMZ), not inside the process network.
7. **Use another channel.** If the attacker might be inside email or chat, talk by phone or radio. Agree on that channel now.
8. **Write everything down with the time.** Who saw what, who did what, when. Use [the incident log](../templates/incident-log.md).
9. **Keep evidence.** Don't wipe or reimage before you have copies of logs, screenshots and, if possible, disk images.
10. **Escalate early, report on time.** Tell the incident lead at once. Reporting to the NCA is required for entities in scope. See [NCA reporting](03-nca-reporting.md).
11. **Restore from known-good backups.** Compare PLC logic and configuration with the last approved version before you trust it.
12. **Call the vendor.** They know their system's safe recovery steps.

## The "don't" list

| Don't | Why |
|---|---|
| Pull cables you don't understand | You may stop the process or blind operators |
| Run antivirus full scans on HMIs during operation | It can freeze the HMI |
| Pay a ransom or talk to attackers on your own | It is a management and legal decision |
| Post about the incident on social media or WhatsApp groups | It can leak details and break reporting rules |
| Delete suspicious files | You destroy evidence |

Back: [1. Basics](01-ot-ir-basics.md) · Next: [3. Reporting to the NCA](03-nca-reporting.md)
