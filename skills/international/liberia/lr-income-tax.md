---
name: lr-income-tax
description: "Liberia personal income tax for 2026: resident progressive bands, PAYE withholding, non-resident withholding rates, residence tests and filing deadlines. Pending local accountant review."
jurisdiction: LR
category: international
tax_year: 2026
last_updated: 2026-12-15
version: 1.5
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Liberia personal income tax in 2026

Personal income tax in Liberia applies under the Liberia Consolidated Revenue Code (as amended through 2020, December 2024 and December 2025). Amounts below are stated in Liberian dollars (LRD), though books and payments may use LRD or US dollars (USD) at the Central Bank of Liberia market rate on the payment date. [Revenue Code s 6(a)][lrc-s6] · [LRA Tax Education][lra-edu]

## Resident personal income tax bands

Resident natural persons are taxed on worldwide gross income less exclusions and allowed deductions, using a progressive 4-band schedule with an LRD 70,000 standard deduction reflected as the zero bracket. No additional standard deduction is permitted. Salaried employees are taxed through monthly PAYE withholding. [Revenue Code ss 200(a)(3)(A), 201(b)–(c), 205(a) and 905(e)][lrc-pit] · [LRA Tax Education][lra-edu]

| Band | Annual taxable income (LRD) | Rate |
| --- | --- | --- |
| 1 | 0 to 70,000 | 0% (exempt) |
| 2 | 70,001 to 200,000 | 5% of excess over LRD 70,000 |
| 3 | 200,001 to 800,000 | LRD 6,500 + 15% of excess over LRD 200,000 |
| 4 | 800,001 and above | LRD 96,500 + 25% of excess over LRD 800,000 |

Employer-provided non-cash benefits (such as vehicles, housing or fuel coupons) are valued at fair market value and excluded up to **LRD 100,000** in aggregate per tax year. [Revenue Code s 202(c)][lrc-s202] · [LRA Tax Education][lra-edu]

## Non-resident individuals

Non-resident individuals are taxed only on Liberia-source income (such as employment exercised in Liberia or Liberia-source passive and service income), collected by final withholding rather than the resident progressive scale unless the non-resident elects to file a return under section 806(i). [Revenue Code ss 201(c), 804, 805 and 806(i)][lrc-nr]

- **Non-resident services WHT** — **20%** on payments to non-residents for services rendered (including board fees, management fees and commissions), raised from 15% by the December 2024 Chapters 8 and 10 amendment. [Tax Amendment Act 2024 (Ch 8 & 10), s 806(e)][amend-24-ch8]
- **Non-resident gaming winnings WHT** — **30%** on winnings from gaming within Liberia paid to a non-resident, raised from 20% by the December 2024 Chapters 8 and 10 amendment. [Tax Amendment Act 2024 (Ch 8 & 10), s 806(c)][amend-24-ch8]
- **Non-resident interest, dividends, royalties and rent WHT** — **15%** on Liberia-source non-exempt interest, dividends, royalties, licence fees, software sales or licences (`December 2025 amendment`) and rent; payments by mining, petroleum or renewable resource projects carry reduced rates of **5%** on interest or dividends and **6%** on services. [Revenue Code s 806(b), (d) and (f)][lrc-s806] · [December 2025 amendment, ss 805(a)(6) and 806(b)][amend-25]

## Residence, social security and deductions

- **Individual residence test** — A natural person is resident for the whole tax year if they have a normal place of abode in Liberia and are present at any time during the year, are present for more than 182 days in a 12-month period ending in the tax year, or are a Liberian government employee or official posted abroad. Statutory day-count exclusions apply to transit, medical treatment, full-time study, diplomatic presence and entry for employment. [Revenue Code s 800(a)–(c)][lrc-s800]
- **NASSCORP contributions and benefits** — Review of the Revenue Code (including 2024 and 2025 amendments) and the *NASSCORP Act (Chapter 89)* shows no statutory personal income tax deduction for an employee's mandatory 4% NASSCORP contribution; section 89.54 of the *NASSCORP Act* exempts **benefits received** under the Act from income tax. [Revenue Code s 205(a)][lrc-s205] · [NASSCORP Act, §89.54][nasscorp-act]
- **Employment income and contractors** — Employers withhold PAYE monthly from employees using the progressive scale; non-employment services rendered by residents are subject to **10%** withholding where the payment is at least LRD 100,000 (or expected to reach LRD 1,000,000 in the payer's tax year), or **6%** for service payments by mining, petroleum or renewable resource projects. [Revenue Code s 905(e)–(f) and (h)(3)][lrc-s905] · [LRA Tax Education][lra-edu]
- **PAYE remittance deadline** — Withheld PAYE and resident withholding tax must be remitted within **10 days** after the end of the month, by **11:59 PM** for electronic channels or 5:00 PM otherwise. [Revenue Code s 905(j)][lrc-s905] · [December 2024 Tax Amendment Act, s 50(b)][amend-24-dec]
- **Annual individual return deadline** — Due by the last day of the third month after the tax year ends (**31 March** for calendar-year taxpayers, **11:59 PM** electronically), with any balance due by the same date; resident individuals deriving **90% or more** of gross income from employment income subject to withholding are not required to file unless electing to claim a loss, deduction or credit. [Revenue Code ss 900(b)(1), 900(d) and 902][lrc-s902] · [December 2024 Tax Amendment Act, s 50(b)][amend-24-dec]
- **Capital gains** — Gains on disposing of business or investment property are included in gross income and taxed as ordinary income; gains on personal-use property are excluded unless proceeds are **LRD 1,600,000 or more**. [Revenue Code ss 201(b)(6) and 202(e)][lrc-cg]

## Worked examples

**Example 1 — Resident employee PIT (annual salary LRD 1,200,000).** On taxable income of LRD 1,200,000, the resident band above LRD 800,000 applies: LRD 96,500 + 25% × (1,200,000 − 800,000) = LRD 96,500 + LRD 100,000 = **LRD 196,500**.

```oa-check
name: Liberia resident PIT on LRD 1,200,000 salary
inputs:
  taxable_income: 1200000
  band4_floor: 800000
  band4_base_tax: 96500
  band4_rate: 25
steps:
  - excess: taxable_income - band4_floor
  - top_band_tax: pct(excess, band4_rate)
  - total_pit: band4_base_tax + top_band_tax
expected:
  excess: 400000
  top_band_tax: 100000
  total_pit: 196500
```

**Example 2 — Non-resident consultant and gaming withholding.** A non-resident individual receives LRD 500,000 for consulting services in Liberia (`s 806(e)` 20% WHT = LRD 100,000) and LRD 200,000 in Liberia-source gaming winnings (`s 806(c)` 30% WHT = LRD 60,000), resulting in **LRD 160,000** total withholding tax.

```oa-check
name: Liberia non-resident services and gaming withholding
inputs:
  service_fee: 500000
  service_wht_rate: 20
  gaming_winnings: 200000
  gaming_wht_rate: 30
steps:
  - service_wht: pct(service_fee, service_wht_rate)
  - gaming_wht: pct(gaming_winnings, gaming_wht_rate)
  - total_wht: service_wht + gaming_wht
expected:
  service_wht: 100000
  gaming_wht: 60000
  total_wht: 160000
```

[lrc-s6]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=18
[lrc-pit]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=48
[lrc-s202]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=50
[lrc-s205]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=52
[lrc-cg]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=49
[lrc-s800]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=86
[lrc-nr]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=88
[lrc-s806]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=89
[lrc-s902]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=90
[lrc-s905]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=92
[amend-24-ch8]: https://www.lra.gov.lr/wp-content/uploads/2025/02/TAX-AMENDMENT-ACT-OF-2024-AMENDING-CERTAIN-PORTIONS-OF-CHAPTERS-8-AND-10-OF-THE-LIBERIA-CONSOLIDATED-REVENUE-CODE-AS-AMENDED.pdf#page=4
[amend-24-dec]: https://www.lra.gov.lr/wp-content/uploads/2025/02/TAX-AMENDMENT-ACT-OF-DECEMBER-2024-AMENDING-THE-LIBERIA-CONSOLIDATED-REVENUE-CODE-AS-AMENDED.pdf#page=5
[amend-25]: https://www.lra.gov.lr/wp-content/uploads/2026/04/LRC-Amendment-December-2025.pdf#page=9
[lra-edu]: https://revenue.lra.gov.lr/domestic-tax/tax-education/
[nasscorp-act]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/SS-ACT-CONCLUSIVE.pdf#page=24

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
