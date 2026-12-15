---
name: ethiopia-payroll
description: "Ethiopia payroll for 2026, with Schedule A withholding, remittance and private pension."
version: 0.5
jurisdiction: ET
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - payroll-workflow-base
category: payroll
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Ethiopia Payroll

Use this guide for ordinary 2026 employment withholding. The federal amendment generally applies to income derived from 8 July 2025. Confirm the collector, taxpayer status, pay period and taxable components before calculating a remittance. [Income Tax Amendment Proclamation 1395/2025, art 4][amendment].

## Calculate salary withholding

1. Identify the employee, residence and income source, then classify the month's taxable employment income. Salary, taxable allowances and benefits are governed by the employment-income provisions. Apply a specific statutory or regulatory exemption before excluding any item. [Federal Income Tax Proclamation 979/2016, arts 5–7, 10–12 and Schedule E][income]. [Income Tax Amendment Regulation 597/2026, amended art 78 and amending arts 3–4][income-reg].
2. Apply the Schedule A marginal bands from the [income tax guide](ethiopia-income-tax.md). Where payroll software uses a single rate, multiply monthly taxable income by the applicable rate and subtract the derived constant below. [Proclamation 1395/2025, amended art 11][amendment].

| Monthly taxable employment income (ETB) | Marginal rate | Derived constant (ETB) |
| --- | ---: | ---: |
| Up to 2,000 | 0% | 0 |
| Over 2,000 to 4,000 | 15% | 300 |
| Over 4,000 to 7,000 | 20% | 500 |
| Over 7,000 to 10,000 | 25% | 850 |
| Over 10,000 to 14,000 | 30% | 1,350 |
| Over 14,000 | 35% | 2,050 |

3. Calculate pension separately on the statutory salary base for each covered employee. The ordinary private-organisation shares are 7% withheld from the employee and 11% paid by the employer. See [private pension contributions](ethiopia-social-contributions.md). [Private Organization Employees' Pension Proclamation 1268/2022, arts 2, 3 and 10–12][pension].

For ETB 12,000 of cash pay where both taxable employment income and statutory pension salary have already been established at ETB 12,000, the PAYE is ETB 2,250. Employee pension is ETB 840, employer pension is ETB 1,320, and cash pay after these employee deductions is ETB 8,910. The employer pension does not reduce cash pay. [Proclamation 1395/2025, amended art 11][amendment]. [Proclamation 1268/2022, art 10][pension].

## File, remit and reconcile

- The employer ordinarily withholds at payment under the employment provision. Pay the withheld tax and file the approved withholding declaration within 30 days after the end of the month in which the withholding income was paid. Keep the withholding receipt, return, payroll register and settlement evidence. The base law's art 97 concerns remittance. The amendment renumbers the employment provisions and uses new art 97 for domestic business payments. [Proclamation 979/2016, original arts 88 and 96–97][income]. [Proclamation 1395/2025, arts 2(7), 2(36) and 2(40)][amendment].
- For a covered employee, remit both pension shares by the last day of the month in which salary is due. Reconcile pension and income tax separately to the authority receipts. When matching bank payments, clear a payroll liability only after matching the payroll period, tax or pension receipt and amount. [Proclamation 1268/2022, arts 11–12][pension].
- An employee with multiple employers in the same calendar month or a self-withholding obligation files within 30 days after the calendar year. Check the interaction between the year test in amended art 87(2) and the month test in original art 83(1) if an employee changes employers between months. The employer's annual withholding receipt is treated as an assessment for an employee who does not have to file. Check any separate return for other income. [Proclamation 979/2016, original art 83(1)][income]. [Proclamation 1395/2025, amended arts 87(2)–(3) and 93][amendment]. [Gazeta Establishment Proclamation 3/1995, art 2(4)][gazeta-rule].

## Addis Ababa city checks

Check the disaster fund separately for Addis Ababa payroll. The city regulation specifies 0.5% of monthly net salary for city government civil servants and appointees. The 2026 collection directive has a broader administrative scope that includes private employees. Verify the applicable city instrument, worker class, pay period and collection instruction before applying any deduction to private employment. The example above covers ordinary Schedule A and private pension only. [Addis Ababa Disaster Fund Regulation 191/2017, art 14(2)][addis-fund]. [Addis Ababa Disaster Response Fund Directive 195/2026, art 3][addis-directive].

Confirm current authority form identifiers, electronic routing, historical corrections, multiple payrolls and the pension treatment of unusual components before using this guide for those cases.

[amendment]: https://www.ffic.gov.et/Portals/0/1395-2017.pdf
[income]: https://www.refworld.org/sites/default/files/2026-04/proclamation_979_2016.pdf
[income-reg]: https://justice.gov.et/wp-content/uploads/2026/11/%E1%8B%B0%E1%8A%95%E1%89%A5-%E1%89%81%E1%8C%A5%E1%88%AD-597-2019.pdf
[pension]: https://www.ffic.gov.et/Portals/0/______1268.pdf
[gazeta-rule]: https://justice.gov.et/wp-content/uploads/2025/02/%E1%8A%A0%E1%8B%8B%E1%8C%85-%E1%89%81%E1%8C%A5%E1%88%AD-3-1987.pdf
[addis-fund]: https://aajs.gov.et/uploads/Publication/191-2017-2025-10-08-68e61151e6ef7.pdf
[addis-directive]: https://justice.gov.et/wp-content/uploads/2026/11/195_Disaster_Response_Fund_Collection_and_Administration_Execution.pdf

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
