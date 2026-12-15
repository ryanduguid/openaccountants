---
name: lr-vat-gst
description: "Liberia indirect tax for 2026: single-stage 13% GST effective 1 May 2026 (15% telecommunications, 0% exports), LRD 3,000,000 registration threshold, 21-day monthly returns and the 1 January 2027 transition to 15% VAT. Pending local accountant review."
jurisdiction: LR
category: international
tax_year: 2026
last_updated: 2026-12-15
version: 1.4
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Liberia GST and VAT transition in 2026

Liberia operates a single-stage Goods and Services Tax (GST) in 2026 under Part III, Chapter 10 of the Liberia Consolidated Revenue Code, ahead of a planned transition to a multi-stage credit-invoice Value Added Tax (VAT) on **1 January 2027**. [Revenue Code ss 1000–1045][lrc-gst] · [LRA Revenue Notice PSA/LRA-01/FY 2026][gst-notice] · [LRA Revenue Notice PSA/LRA-02/FY 2026][vat-notice]

## Goods and Services Tax (GST) in 2026

- **GST general rate (goods and services)** — **13%** effective **1 May 2026** under the Liberia Tax Amendment Act of December 2025 (approved 24 March 2026, printed 1 April 2026) and LRA Revenue Notice `PSA/LRA-01/FY 2026` (increased from **12%** effective 1 April 2025, and **10%** previously). Goods tax applies to taxable supplies by registered Liberian manufacturers and taxable imports; services tax applies to taxable services supplied in Liberia by registered providers. [December 2025 amendment, ss 1000 and 1021][amend-25] · [LRA Revenue Notice PSA/LRA-01/FY 2026][gst-notice]
- **Exports of goods** — **0%** (zero-rated) on exported goods supported by documentary proof of delivery outside Liberia. [December 2025 amendment, s 1000(b)(3)][amend-25] · [LRA Revenue Notice PSA/LRA-01/FY 2026][gst-notice]
- **Telecommunications services GST** — **15%** on telecommunications services, confirmed to remain at 15% from 1 May 2026 by LRA Revenue Notice `PSA/LRA-01/FY 2026` (note that section 1021(b)(2) in the December 2025 Act refers to an additional 5% surtax alongside the 13% general rate, which the LRA's official notice applies as keeping telecommunications at 15%). [LRA Revenue Notice PSA/LRA-01/FY 2026][gst-notice] · [December 2025 amendment, s 1021(b)(2)][amend-25]
- **GST registration threshold** — **LRD 3,000,000** in taxable supplies over any 12-month period (both for manufacturers under section 1006(a)(1) and service providers under section 1026(a)(1)). [Revenue Code ss 1006(a)(1) and 1026(a)(1)][lrc-reg] · [LRA Practice Note PN-LRC-III-1021/1022-09-2020-09][lra-pn]
- **GST filing frequency and deadline** — Monthly returns (tax period is the calendar month under section 1045), due within **21 days** after month-end (`ss 1008, 1029`), by **11:59 PM** for electronic channels or 5:00 PM otherwise (`s 50(b)`). Import GST is paid at customs entry. [Revenue Code ss 1008, 1029 and 1045][lrc-ret] · [December 2024 Tax Amendment Act, s 50(b)][amend-24-dec] · [LRA Tax Education][lra-edu]
- **Input tax and exemptions** — Single-stage GST has no general input-tax-credit chain, although section 1001(e)(6) exempts supplies of raw materials, other direct inputs and capital goods to registered manufacturers (as well as agricultural, forestry, mining and petroleum producers). [Revenue Code s 1001(e)(6)][lrc-exempt]

## 1 January 2027 transition to VAT

Under the VAT Amendment Act of December 2024 (approved 17 December 2024, printed 20 December 2024), LRA Revenue Notice `PSA/LRA-02/FY 2026`, LRA's December 2025 Bar Convention announcement and September 2026 VAT booklets, VAT is scheduled to replace GST on **1 January 2027** (with registration opened in July 2026 for 6 months). Confirm the operative commencement instrument and transition instructions before charging VAT. [VAT Amendment Act 2024, ss 1003 and 1066(a)][vat-amend] · [LRA Revenue Notice PSA/LRA-02/FY 2026][vat-notice] · [LRA VAT rollout release][lra-vat-pr]

- **Standard VAT rate** — **15%** on taxable supplies and taxable imports, with exports zero-rated (**0%**). [VAT Amendment Act 2024, s 1003][vat-amend] · [LRA VAT Transition booklet][vat-trans]
- **VAT registration threshold** — Annual taxable turnover exceeding **USD 20,000** (or its LRD equivalent at the prevailing Central Bank of Liberia exchange rate) within a 12-month period; businesses below USD 20,000 may register voluntarily. [LRA VAT and Businesses in Liberia][vat-biz]
- **VAT input credit, periods and deadline** — Registered businesses deduct input VAT paid on business purchases and imports from output VAT charged on sales. Returns and payments are due within **21 days** after the tax period (**monthly** for compulsory registrants; **quarterly** for voluntary registrants). [LRA VAT and Businesses in Liberia][vat-biz]

## Worked examples

**Example 1 — 2026 GST on domestic services vs telecommunications.** From 1 May 2026, a VAT-unregistered consulting firm registered for GST billing LRD 1,000,000 charges 13% = **LRD 130,000** GST (LRD 1,130,000 gross), whereas a telecommunications operator billing LRD 1,000,000 applies 15% = **LRD 150,000** GST (LRD 1,150,000 gross).

```oa-check
name: Liberia 2026 GST standard 13% vs telecom 15%
inputs:
  net_amount: 1000000
  standard_gst_rate: 13
  telecom_gst_rate: 15
steps:
  - standard_gst: pct(net_amount, standard_gst_rate)
  - telecom_gst: pct(net_amount, telecom_gst_rate)
  - standard_gross: net_amount + standard_gst
  - telecom_gross: net_amount + telecom_gst
expected:
  standard_gst: 130000
  telecom_gst: 150000
  standard_gross: 1130000
  telecom_gross: 1150000
```

**Example 2 — 2027 VAT output minus input credit.** Under the incoming 15% VAT regime, a registered business making USD 10,000 of taxable domestic sales (output VAT = USD 1,500) and USD 4,000 of taxable business purchases (input VAT = USD 600) remits **USD 900** net VAT within 21 days of period-end.

```oa-check
name: Liberia 2027 VAT output minus input credit
inputs:
  taxable_sales: 10000
  taxable_purchases: 4000
  vat_rate: 15
steps:
  - output_vat: pct(taxable_sales, vat_rate)
  - input_vat: pct(taxable_purchases, vat_rate)
  - net_vat_payable: output_vat - input_vat
expected:
  output_vat: 1500
  input_vat: 600
  net_vat_payable: 900
```

[lrc-gst]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=95
[lrc-exempt]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=96
[lrc-reg]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=99
[lrc-ret]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=101
[amend-24-dec]: https://www.lra.gov.lr/wp-content/uploads/2025/02/TAX-AMENDMENT-ACT-OF-DECEMBER-2024-AMENDING-THE-LIBERIA-CONSOLIDATED-REVENUE-CODE-AS-AMENDED.pdf#page=5
[amend-25]: https://www.lra.gov.lr/wp-content/uploads/2026/04/LRC-Amendment-December-2025.pdf#page=9
[gst-notice]: https://www.lra.gov.lr/wp-content/uploads/2026/04/GST-Revenue-Notice.pdf#page=1
[vat-notice]: https://www.lra.gov.lr/wp-content/uploads/2026/04/VAT-Awareness-Notice.pdf#page=1
[vat-amend]: https://www.lra.gov.lr/wp-content/uploads/2025/02/ANACTT1.pdf#page=4
[vat-biz]: https://www.lra.gov.lr/wp-content/uploads/2026/09/VAT-and-Businesses-in-Liberia.pdf#page=1
[vat-trans]: https://www.lra.gov.lr/wp-content/uploads/2026/09/VAT-Why-Liberia-Should-Transition-from-GST-to-VAT.pdf#page=1
[lra-vat-pr]: https://www.lra.gov.lr/lra-extends-vat-awareness-to-lawyers-ahead-of-2027-rollout/
[lra-pn]: https://www.lra.gov.lr/wp-content/uploads/2021/11/Guidelines-to-Enhance-Service-Tax-Compliance.pdf#page=3
[lra-edu]: https://revenue.lra.gov.lr/domestic-tax/tax-education/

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
