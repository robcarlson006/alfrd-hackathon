---
type: problem
tags: [problem]
layer: [context]
route: close, chase
fit: 3
---

# Big-ledger agents only work inside their own apps

**Problem:** Xero and QuickBooks are adding agents, but only for books already kept in their apps. Clients with bank CSVs, a spreadsheet and WhatsApp photos get nothing.

## Evidence
- Xero launched agentic features in JAX at Xerocon London (8 July 2026): book health across all of a practice's clients, no-code agents, Claude and Copilot integrations. **[vendor]**
- The handbook says: "Don't rebuild that. Build for everyone who'll never use them."
- MTD pushes clients who have never used accounting software into needing it ([[mtd-quarterly-workload]]). **[vendor]**

## Do this
- [ ] Don't build bank-feed matching for clean books.
- [ ] Take raw files as they come: CSVs, PDFs, photos, voice notes, spreadsheets ([[sources]]).
- [ ] Say who we're for in the video: the messy client the ledgers can't reach.

## Sources
- [Xero blog: Xerocon London 2026](https://blog.xero.com/product-updates/xerocon-london-2026-agentic-era-small-business-finance/)
- [Techfinitive review](https://www.techfinitive.com/xero-brings-agentic-ai-to-small-business-finance-at-xerocon-london/)

Back to [[problems]]
