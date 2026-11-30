---
name: mozambique-vat
description: "Mozambique VAT reference for the 2025 baseline, with the ordinary monthly deadlines and regime transition from 1 January 2026. Pending practitioner review."
version: 2.1
jurisdiction: MZ
category: international
tax_year: 2025
last_updated: 2026-11-28
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mozambique VAT

The examples and classifications below describe the 2025 baseline. For transactions from 1 January 2026, confirm treatment under the amended Code, including former VAT exemption and simplified cases, digital supplies and the separate ISPC. [Law 10/2025, arts 1–5 and Law 9/2025](https://miramar.co.mz/wp-content/uploads/2026/01/Tax_Update_Key_Amendments_to_Mozambican_Tax_Legislation_1767376440.pdf)

## Section 1 -- Quick reference

**Quick reference**

| Field | Value |
| --- | --- |
| Country | Mozambique |
| Standard rate | 16% |
| Reduced rate | 5% (private health, education, vocational training) |
| Zero rate | 0% (exports) |
| ISPC (simplified) | 3% of turnover (below MZN 2,500,000) |
| Filing portal | https://efatura.at.gov.mz |
| Authority | Autoridade Tributaria de Mocambique (AT) |
| Currency | MZN (Metical) |
| Filing frequency from 1 January 2026 | Monthly ordinary return. See Section 9. |
| Ordinary deadlines from 1 January 2026 | Last day of next month for payments. 15th for credit or nil-activity returns. |
| Registration and legacy regimes | Check the regime and period. Law 10/2025 repeals the former VAT exemption and simplified regimes from 1 January 2026. |
| Primary legislation | CIVA, Law 32/2007 as amended |
| Contributor | Open Accounting Skills Registry |
| Validated by | Pending |
| Last research update | April 2026 |

## Section 2 -- Required inputs and refusal catalogue

**Minimum viable** -- bank statement. Acceptable from BCI (Banco Comercial e de Investimentos), Millennium bim, Standard Bank MZ, BCI Fomento, Absa MZ, or any Mozambican bank.

- **R-MZ-1 -- Megaproject** — Trigger: LNG, Sasol, mining concessions. Message: "Megaproject fiscal regimes are negotiated individually. Escalate."

## Section 3 -- Supplier pattern library

**Supplier pattern library**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| BCI, BANCO COMERCIAL | EXCLUDE | Exempt financial |
| MILLENNIUM BIM | EXCLUDE | Same |
| STANDARD BANK MZ | EXCLUDE | Same |
| AT, AUTORIDADE TRIBUTARIA | EXCLUDE | Tax payment |
| ALFANDEGAS, CUSTOMS | Check for import IVA |  |
| INSS | EXCLUDE | Social security |
| EDM, ELECTRICIDADE | Domestic 16% | Electricity |
| FIPAG | Domestic 16% | Water |
| VODACOM MZ, TMCEL, MOVITEL | Domestic 16% | Telecoms |
| GOOGLE, MICROSOFT, AWS | Autoliquidacao 16% | Non-resident |

## Section 4 -- Worked examples

### Example 1 -- Standard sale

MZN 1,000,000 net. IVA = MZN 160,000 (16%).

### Example 2 -- ISPC taxpayer

Small retailer under ISPC. Quarterly sales MZN 400,000. ISPC = 3% = MZN 12,000. No input recovery.

## Section 5 -- Classification rules

- **Standard rate classification** — 16% standard. 5% reduced (private health/education). 0% exports. Exempt: basic foodstuffs, financial, medical (public), education (public), residential rental, public transport, agricultural inputs.
- **ISPC classification** — ISPC: 3% of gross turnover for businesses below MZN 2,500,000. No IVA charged, no input recovery.

## Section 6 -- IVA return form

Output: Lines 1-8 (16% sales, exempt, exports, total, IVA liquidado, autoliquidacao, adjustments, total).

Input: Lines 9-14 (local, imports, autoliquidacao input, capital goods, exclusions, total deductible).

Net: Lines 15-17 (net, credit transitado, payable/credit).

## Section 7 -- Reverse charge (autoliquidacao)

- **Non-resident services.** Check the place of supply, buyer's status, applicable rate and input recovery. The amended art 26(4) separately addresses specified digital supplies and requires a separate filing timetable under art 32. [Law 10/2025, amended arts 6, 23, 26 and 32](https://miramar.co.mz/wp-content/uploads/2026/01/Tax_Update_Key_Amendments_to_Mozambican_Tax_Legislation_1767376440.pdf)

## Section 8 -- Deductibility and blocked input

- **Blocked input VAT** — Blocked: vehicles < 9 seats, entertainment, personal use, fuel for blocked vehicles, invoices without NUIT.  _(CIVA Art. 20-22)_
- **Prorata deduction** — Prorata deduction rule applies.  _(CIVA Art. 19)_

## Section 9 -- Filing, deadlines, and penalties

- **Ordinary periods from 1 January 2026.** File each month. File and pay by the last day of the next month where tax is due. File a credit or nil-activity return by the 15th of the following month. Article 26(4) digital cases have a separate 10th-day rule. [Law 10/2025, amended art 32](https://miramar.co.mz/wp-content/uploads/2026/01/Tax_Update_Key_Amendments_to_Mozambican_Tax_Legislation_1767376440.pdf)
- **Late filing penalty** — MZN 5K-50K
- **Late payment penalty** — 2%/month

## Section 10 -- Edge cases, test suite, and escalation

Autoliquidacao 16%. Net zero.

Zero-rated. Input recoverable.

Exceeds MZN 2.5M: must register for IVA.

Escalate.

Rice/bread exempt. No output, no input recovery.

MZN 1M sale. IVA MZN 160K.

MZN 500K purchase + IVA 80K. Recoverable.

SA services MZN 3M. Output 480K, input 480K. Net zero.

Export MZN 50M. Zero-rated.

Entertainment. Blocked.

ISPC quarterly MZN 400K. ISPC = MZN 12K.

Out of scope: IRPC 32%, IRPS progressive 10%-32%, INSS employer 4% + employee 3%.

### Prohibitions

- **Prohibitions list** — - NEVER confuse IVA with ISPC - NEVER allow ISPC taxpayers to charge IVA - NEVER apply standard rules to megaprojects without verification - NEVER accept invoices without NUIT - NEVER compute numbers -- engine handles arithmetic

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before filing or acting upon.

The most up-to-date, verified version of this skill is maintained at [openaccountants.com](https://openaccountants.com).

<!-- openaccountants-cta-block -->

---

## Talk to a verified accountant

This guide is maintained in the
[ryanduguid/openaccountants fork](https://github.com/ryanduguid/openaccountants).
Check its quality tier, recorded review status and cited sources before use.
Choose a practitioner whose credentials and engagement scope you have verified.
The links below are optional upstream services; they do not publish or verify
this fork's changes.

- Upstream connection service: https://www.openaccountants.com/connect
- Upstream accountant network: https://www.openaccountants.com/network

> **General reference only.** This document does not constitute tax, legal, or
> financial advice. Verify figures against the cited primary sources or with a
> licensed professional before relying on them.
