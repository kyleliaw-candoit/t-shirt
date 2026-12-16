---
title: Finance Ledger
owner: Finance Analyst
status: Active
version: 0.7
last_updated: 2026-12-14
---

# Finance Ledger

## Purpose

This is the lightweight canonical transaction ledger for the company's earliest operating stage.

Use it to preserve material cash inflows and outflows until transaction volume justifies moving the working ledger to a structured spreadsheet or accounting system.

Amounts should be recorded in the transaction currency. Do not infer taxes, fees, payment method, or accounting treatment when they are not known.

---

# Transactions

| Transaction ID | Date | Type | Amount | Currency | Vendor / Source | Category | Brand | Experiment ID | Description | Recurring? | Evidence / Note |
|---|---|---:|---:|---|---|---|---|---|---|---|---|
| FIN-0001 | 2026-08-14 | Expense | 10.46 | USD | Cloudflare Registrar | Domain | Worth the Detour | — | One-year registration of `worth-the-detour.com` | Yes — annual auto-renew currently enabled | Founder-provided Cloudflare purchase and domain-status screenshots; current renewal shown as $10.46/year |
| FIN-0002 | 2026-08-31 | Expense | 300.00 | USD | Texas Secretary of State | Legal / Formation | Company-wide | — | Certificate of Formation for Taukay LLC | No | Founder-provided Texas Secretary of State receipt; $300.00 card payment accepted. Receipt notes that a separate 2.7% convenience fee may appear on the card statement; no such fee is recorded without confirmation. |
| FIN-0003 | 2026-08-26 | Expense | 106.40 | USD | OpenAI | Software | Company-wide | — | ChatGPT Pro 5x subscription upgrade | Yes — monthly auto-renew | Founder-provided ChatGPT Billing screenshot showing paid transaction on 2026-08-26 for $106.40 and auto-renewal on 2026-09-26 | 
| FIN-0004 | 2026-10-23 | Expense | 46.01 | USD | Printful | Product samples | R012 — antiques / vintage (Still a Find; formerly Worth the Detour) | — (R012 production sample testing) | First sample order PF182528033: A3, T-E-A and N-D-B; three Comfort Colors 1717 shirts | No | Founder confirmed purchase; order confirmation verifies $46.01 and states Credit Card. November 13 provider audit shows a completed matching card-funded wallet deposit and order debit; count the purchase once. [Evidence and breakdown](evidence/2026-10-23-Printful-PF182528033.md). Date is America/Chicago; vendor displays Oct 24 UTC. Bank/card statement settlement not reconciled. |
| FIN-0005 | 2026-10-25 | Expense | 16.21 | USD | Printful | Product samples | R012 — antiques / vintage (Still a Find; formerly Worth the Detour) | — (R012 garment comparison) | Second sample order PF182807793: T-E-A on Gildan 64000 Softstyle, Charcoal / M, front DTG, quantity 1 | No | Founder confirmed purchase; supplied checkout screenshot verifies $9.63 fulfillment + $4.95 shipping + $0.40 surcharge + $1.23 tax = $16.21. [Evidence and breakdown](evidence/2026-10-25-Printful-PF182807793.md). Screenshot alone is not a paid receipt; October 25 order confirmation now verifies Printful Wallet and $16.21. November 13 provider audit shows completed matching deposit/order debit. Bank/card statement settlement remains unreconciled. C3B removed and not purchased. |

| FIN-0006 | 2026-12-14 | Expense | 169.00 | USD | Markify AB | Trademark search | Still a Find | — (brand registration preparation) | One US Full Comprehensive word-mark search for STILL A FIND, classes 25 and 35; order 2380477 | No | Stripe-issued Markify receipt #1035-9410 confirms $169.00 paid; Main verified order/report in the authenticated account. [Evidence and reconciliation](evidence/2026-12-14-Markify-2380477.md). Bank/card statement settlement remains unreconciled. |

---

# Running Summary

Transactions through 2026-12-14; evidence refreshed 2026-12-14 (recorded transactions only; not a complete bank reconciliation):

- **Recorded expenses:** $648.08
- **Recorded revenue:** $0.00
- **Net recorded cash flow:** -$648.08
- **Known recurring commitments:**
  - $106.40/month for ChatGPT Pro 5x, subject to future plan/pricing changes
  - $10.46/year for `worth-the-detour.com`, subject to future registrar pricing / renewal decisions

Matching Printful wallet funding and order debits are not separate sample expenses. FIN-0006 adds the one-time paid Markify search once. These totals cover only rows recorded here, not all company spending or a complete bank reconciliation.

---

# Recording Rule

For each new material transaction:

1. assign the next `FIN-####` ID;
2. record the actual transaction date and amount;
3. attach the relevant brand and experiment ID when applicable;
4. note whether the cost is recurring;
5. preserve enough evidence/context to understand the transaction later;
6. avoid speculative accounting classifications.

During MVV, Meta Ads and other test-specific expenses should be tied to the appropriate `MVV-...` experiment ID whenever possible.
