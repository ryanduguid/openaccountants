---
name: lr-payroll-social
description: "Liberia payroll and social security for 2026: NASSCORP 4% employee and 6% employer contributions, expatriate coverage and repatriation refund, PAYE withholding and remittance deadlines. Pending local accountant review."
jurisdiction: LR
category: payroll
tax_year: 2026
last_updated: 2026-12-15
version: 1.3
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Liberia payroll and social contributions in 2026

Employers in Liberia must withhold and remit monthly personal income tax (PAYE) to the Liberia Revenue Authority (LRA) and remit National Social Security and Welfare Corporation (NASSCORP) contributions under the *NASSCORP Act (Chapter 89)* and *NASSCORP (General) Regulations 2023*. [Revenue Code s 905][lrc-s905] · [NASSCORP Act, §89.16][nasscorp-act] · [NASSCORP General Regulations 2023][nasscorp-reg]

## NASSCORP social security contributions

- **Combined NASSCORP contribution rate** — **10%** of each employee's total gross remuneration per month, comprising **4%** employee contribution and **6%** employer contribution, remitted by the employer. Pension contributions apply to covered employees under age **65**. [NASSCORP Act, §89.16(a) and (f)][nasscorp-act] · [General Regulations 2023, Schedule I][nasscorp-sched] · [NASSCORP FAQ 2026][nasscorp-faq]
- **Employee NASSCORP contribution** — **4%** of gross remuneration (National Pension Scheme). [NASSCORP Act, §89.16(a)][nasscorp-act] · [General Regulations 2023, Schedule I(b)][nasscorp-sched]
- **Employer NASSCORP contribution** — **6%** of gross remuneration (**4%** National Pension Scheme + **2%** Employment Injury Scheme). [NASSCORP Act, §89.16(a)][nasscorp-act] · [General Regulations 2023, Schedule I(a)–(b)][nasscorp-sched]
- **Expatriate coverage and repatriation refund** — Expatriate employees working in Liberia are covered by NASSCORP unless they fall within a statutory exclusion under section 89.15 (foreign military forces, foreign civil or diplomatic service and UN personnel engaged outside Liberia, casual home-workers, employer-household family, domestic servants and certain vessel crew). A non-Liberian worker who ceases insurable employment after at least **12 monthly contributions** and intends to leave Liberia permanently may apply before departure for a refund of the **4%** employee share plus interest. [NASSCORP Act, §89.15][nasscorp-act] · [General Regulations 2023, reg 27][nasscorp-repat]
- **NASSCORP due date and e-Payroll submission** — Monthly contributions ordinarily fall due on the **last day of the month** under section 89.16(h), and employers must submit the monthly e-Payroll Form no later than the **end of the month following** the relevant month under Regulation 18A(1). Defaulting employers incur a **4%** monthly surcharge (for each month or part-month unpaid) under section 89.18 and Regulation 17(4). [NASSCORP Act, §§89.16(h) and 89.18][nasscorp-act] · [General Regulations 2023, regs 17(4) and 18A(1)][nasscorp-reg] · [Revised Employers Guide, §4.5][nasscorp-guide]

## PAYE income tax withholding

- **Payroll income tax withholding (PAYE)** — Employers withhold monthly PAYE on resident salaries using the progressive bands (0% up to LRD 70,000; 5% from LRD 70,001 to 200,000; LRD 6,500 + 15% from LRD 200,001 to 800,000; and LRD 96,500 + 25% above LRD 800,000, with LRD 100,000 annual exemption for non-cash benefits under section 202(c)). Payments to non-residents for services rendered (including employment exercised in Liberia) are subject to **20%** withholding under section 806(e). [Revenue Code ss 200(a)(3)(A), 202(c) and 905(e)][lrc-pit] · [Tax Amendment Act 2024 (Ch 8 & 10), s 806(e)][amend-24-ch8] · [LRA Tax Education][lra-edu]
- **Tax treatment of NASSCORP contributions and benefits** — NASSCORP benefits received by a member or survivor are exempt from income tax (`NASSCORP Act §89.54`); the Liberia Revenue Code contains no statutory PIT deduction for an employee's 4% NASSCORP contribution. [NASSCORP Act, §89.54][nasscorp-tax] · [Revenue Code s 205(a)][lrc-s205]
- **PAYE remittance deadline** — Remit withheld PAYE within **10 days** after the end of the month, by **11:59 PM** via electronic channels or 5:00 PM otherwise. [Revenue Code s 905(j)][lrc-s905] · [December 2024 Tax Amendment Act, s 50(b)][amend-24-dec]

## Worked examples

**Example 1 — Monthly NASSCORP contributions (gross salary LRD 100,000).** The employer deducts 4% = **LRD 4,000** from the employee and pays 6% = **LRD 6,000** (LRD 4,000 pension + LRD 2,000 employment injury), remitting **LRD 10,000** in total to NASSCORP.

```oa-check
name: Liberia monthly NASSCORP contributions on LRD 100,000
inputs:
  gross_salary: 100000
  employee_nps_rate: 4
  employer_nps_rate: 4
  employer_eis_rate: 2
steps:
  - employee_share: pct(gross_salary, employee_nps_rate)
  - employer_nps: pct(gross_salary, employer_nps_rate)
  - employer_eis: pct(gross_salary, employer_eis_rate)
  - employer_share: employer_nps + employer_eis
  - total_nasscorp: employee_share + employer_share
expected:
  employee_share: 4000
  employer_share: 6000
  total_nasscorp: 10000
```

**Example 2 — Monthly PAYE withholding (annualised salary LRD 480,000).** An employee earning LRD 40,000/month (LRD 480,000/year) falls in Band 3 (`LRD 200,001–800,000`): annual PIT is LRD 6,500 + 15% × (480,000 − 200,000) = LRD 6,500 + LRD 42,000 = **LRD 48,500**, or **LRD 4,041.67/month** PAYE, whilst employee NASSCORP is 4% × 40,000 = **LRD 1,600/month**.

```oa-check
name: Liberia monthly PAYE and NASSCORP on LRD 40,000 monthly pay
inputs:
  monthly_salary: 40000
  months: 12
  band3_floor: 200000
  band3_base: 6500
  band3_rate: 15
  nasscorp_ee_rate: 4
steps:
  - annual_salary: monthly_salary * months
  - annual_pit: band3_base + pct(annual_salary - band3_floor, band3_rate)
  - monthly_paye: round(annual_pit / months, 2)
  - monthly_nasscorp_ee: pct(monthly_salary, nasscorp_ee_rate)
expected:
  annual_salary: 480000
  annual_pit: 48500
  monthly_paye: 4041.67
  monthly_nasscorp_ee: 1600
```

[lrc-pit]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=48
[lrc-s205]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=52
[lrc-s905]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=92
[amend-24-ch8]: https://www.lra.gov.lr/wp-content/uploads/2025/02/TAX-AMENDMENT-ACT-OF-2024-AMENDING-CERTAIN-PORTIONS-OF-CHAPTERS-8-AND-10-OF-THE-LIBERIA-CONSOLIDATED-REVENUE-CODE-AS-AMENDED.pdf#page=4
[amend-24-dec]: https://www.lra.gov.lr/wp-content/uploads/2025/02/TAX-AMENDMENT-ACT-OF-DECEMBER-2024-AMENDING-THE-LIBERIA-CONSOLIDATED-REVENUE-CODE-AS-AMENDED.pdf#page=5
[lra-edu]: https://revenue.lra.gov.lr/domestic-tax/tax-education/
[nasscorp-act]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/SS-ACT-CONCLUSIVE.pdf#page=11
[nasscorp-tax]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/SS-ACT-CONCLUSIVE.pdf#page=24
[nasscorp-reg]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/GenReg-2023.pdf#page=14
[nasscorp-repat]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/GenReg-2023.pdf#page=17
[nasscorp-sched]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/GenReg-2023.pdf#page=48
[nasscorp-guide]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/Revised-Employers-Guide-Mar-20-24.pdf
[nasscorp-faq]: https://www.nasscorp.org.lr/wp-content/uploads/2026/07/NASSCORP-FAQ-2026-.pdf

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
