---
type: issue
id: MAM-04
client: marram-moth
severity: high
kind: rule
route: close
status: verify
ask: tom
side_quest: none
tags: [issue, marram-moth, high, verify]
layer: [accounting]
---

# MAM-04 · Import VAT claimed once: C79 vs freight forwarder disbursement

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[marram-moth]] | high | rule | [[routes#Close]] | verify | [[tom]] |

Some shipments are postponed (PVA statement), others paid at the border through Seabright (C79 certificate). Seabright's invoice also shows the VAT as a disbursement.

**Verify:** each MRN is claimed **once**, using the C79 or PVA, never also from Seabright's disbursement line.

## Evidence
- `data/keane-keith-pack/clients/marram-moth/c79/`
- `data/keane-keith-pack/clients/marram-moth/freight/`
- `data/keane-keith-pack/clients/marram-moth/pva/`

## Rules
[[postponed-import-vat-and-c79]]

## Checklist
VAT #16, VAT #17 (see [[checklists]])
