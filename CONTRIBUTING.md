# Contributing

Thank you for helping. Corrections from people who work in Saudi oil and gas, power and water sites are the most valuable thing this project can get.

## Rules for content

- **Keep it generic.** No real company names, site names, IP addresses, network diagrams, internal procedures or incident details. Use made-up names like "Example Water Co.".
- **Response only.** Describe how to detect, contain, report and recover. Don't add attack techniques, exploit steps or tools that change controllers.
- **Safety first.** Every step that touches the process must say that operations agrees first.
- **Plain words.** Write for someone in their first year in OT. Short sentences. Explain any new term once.
- **Both languages.** Every page has an English file (`name.md`) and an Arabic file (`name.ar.md`). Change both in the same pull request. In Arabic, keep common technical terms in English (PLC, HMI, SIS, Firewall).
- **Cite the NCA carefully.** Say what an NCA document says only if you have read it, link to it, and write the date you checked it.

## Control references

Write them as `OTCC 2-12-1-2` or `ECC 2-13-3-3`. The checker reads them and builds [mapping/control-map.md](mapping/control-map.md). Control IDs must exist in [data/controls.csv](data/controls.csv).

## Checks

```bash
python3 scripts/check.py --fix
npx markdownlint-cli2 "**/*.md"
```

The same checks run on every push.

## Adding a playbook

1. Copy an existing playbook pair, for example `PB-03-unknown-device.md` and `PB-03-unknown-device.ar.md`.
2. Keep the same sections. The checker looks for them.
3. Add it to `playbooks/README.md`, `playbooks/README.ar.md` and both main READMEs.
