---
name: india-payroll
description: Prepare ordinary Indian private-employer payroll for 2026-27. Estimate salary TDS under section 392, check EPF, EPS and ESI wages and contributions, and reconcile Form 138, Form 130 and monthly social contribution records.
version: 1.3
jurisdiction: IN
tax_year: 2026
tax_year_notes: 2026-27
last_updated: 2026-12-02
reviewed_by: Mayur Deokar
review_status: pending_review
depends_on:
  - payroll-workflow-base
category: payroll
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# India Payroll

> **Prior review.** Rates and thresholds in the earlier guide were reviewed by **Mayur Deokar** on 2026-06-06. The current amendments await local-accountant review. The earlier credit remains recorded in the frontmatter and roster.

Use this guide for ordinary domestic private-employer payroll for tax year 2026-27. Load `payroll-workflow-base` for the working paper. Use `in-pf-esi-employer` alongside the current scheme and authority records when checking employer registration and contribution details. Confirm each employee's pay dates, salary components, work location, tax-regime intimation, employment and contribution records, fund memberships and scheme eligibility. Apply the law and assigned return for the actual period.

## Salary withholding

From 1 April 2026 the Income-tax Act 2025 applies. Under section 392, estimate the tax year's salary income and deduct at the average rate at the time of payment. Reconcile prior salary or tax evidence where applicable and correct excess or short deductions during the same tax year. Retain the facts, declarations and calculation for payroll review. [Income-tax Act 2025 ss 1 and 392](https://www.incometaxindia.gov.in/documents/20117/43006/Income-tax-Act-2025_2026_2026-08-25_10-41-45_a1d3cd_en.pdf/b6240d88-c54c-d2b6-04ee-5703d0bcde4f) · [Income Tax Department TDS compliance](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)

Use the section 202 default regime for the payroll estimate unless the employee has made an applicable alternative-regime intimation. Confirm actual eligibility and the employee's final election separately. The salary standard deduction is up to INR 75,000 under the default regime or up to INR 50,000 under the other regime, limited to salary when lower. [Income-tax Act 2025 ss 19 and 202](https://www.incometaxindia.gov.in/documents/20117/43006/Income-tax-Act-2025_2026_2026-08-25_10-41-45_a1d3cd_en.pdf/b6240d88-c54c-d2b6-04ee-5703d0bcde4f) · [Income Tax Department tax regime questions](https://www.incometax.gov.in/iec/foportal/help/new-tax-vs-old-tax-regime-faqs)

The default marginal rates for ordinary taxable income for tax year 2026-27 are 0% through INR 4 lakh, 5% on the part above INR 4 lakh through INR 8 lakh, 10% through INR 12 lakh, 15% through INR 16 lakh, 20% through INR 20 lakh, 25% through INR 24 lakh and 30% on the excess. For a qualifying resident individual, check the section 156 rebate of up to INR 60,000 at total income up to INR 12 lakh, any marginal relief, other applicable rates and surcharge. Add the 4% health and education cess to the appropriate tax and surcharge after relief. [Income-tax Act 2025 ss 156 and 202](https://www.incometaxindia.gov.in/documents/20117/43006/Income-tax-Act-2025_2026_2026-08-25_10-41-45_a1d3cd_en.pdf/b6240d88-c54c-d2b6-04ee-5703d0bcde4f) · [Finance Act 2026](https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1)

For ordinary private employers, the monthly deposit generally falls due 7 days after the month of deduction. For March the ordinary deposit deadline is 30 April. Use the current payment workflow, reconcile accepted challans to deductions and check any exception or extension before reporting a deadline. [Income Tax Department TDS compliance](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance) · [Income-tax Rules 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)

For salary under the 2025 Act, file quarterly Form 138. The ordinary dates for the April–June, July–September, October–December and January–March quarters are 31 July, 31 October, 31 January and 31 May respectively. Issue Form 130, the salary TDS certificate, by 15 June of the financial year immediately following the tax year of payment and deduction. Check the applicable reporting and certificate rules for earlier periods. [Income Tax Department Form 138 manual](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form138-um) · [Income-tax Rules 2026 r 219](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf#page=163) · [Income-tax Rules 2026 r 215, pp 159–160](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf#page=159)

### Example for tax year 2026-27

Assume an employee receives INR 15,00,000 of annual gross salary and uses the default regime. Assume the full standard deduction, 12 equal payments, no other income, exemptions, relief or credits and no surcharge. Work in whole rupees.

- Taxable salary is INR 15,00,000 − INR 75,000 = INR 14,25,000.
- Income tax before cess is INR 20,000 + INR 40,000 + INR 33,750 = INR 93,750.
- Cess is INR 93,750 × 4% = INR 3,750.
- Annual withholding estimate is INR 93,750 + INR 3,750 = INR 97,500.
- The equal monthly withholding estimate is INR 97,500 ÷ 12 = INR 8,125.

## Social contributions

Determine the scheme's wage base from the Code definition and the relevant scheme. Include basic pay, dearness allowance and retaining allowance where applicable. Review the statutory inclusions and exclusions and the excess-allowance addition under the 50% rule against the components actually paid. Distinguish the statutory wage amount, the coverage ceiling and the payslip or cost-to-company total. [Code on Social Security 2020 s 2(88)–(89)](https://www.labour.gov.in/static/uploads/2025/07/b0620548445580767b5c0d18c95c26f7.pdf) · [Ministry of Labour and Employment labour-code questions](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf)

The Chapter III wage ceiling is INR 25,000 per month from 17 September 2026 under S.O. 5109(E), replacing the preceding INR 15,000 amount for this purpose. Check whether the establishment and worker are covered, any continuing or voluntary membership, work in the transition month and applicable scheme rules before setting deductions or dealing with arrears. [Gazette S.O. 5109(E), p 2](https://egazette.gov.in/WriteReadData/2026/276299.pdf#page=2) · [Employees’ Provident Funds Scheme 2026](https://pdunass.epfo.gov.in/wp-content/uploads/pdunass-documents/research/e-resources/labour-codes/schemes-2026/epf-scheme-2026.pdf)

For ordinary covered establishments, S.O. 3582(E) sets a 12% EPF contribution each for employer and employee, with deemed effect from 21 November 2025. Check the listed industry and insolvency exceptions and the applicable wage base before using the rate. [Gazette S.O. 3582(E), p 2](https://egazette.gov.in/WriteReadData/2026/274112.pdf#page=2)

The 2026 pension scheme's membership amendment, effective 17 September 2026, includes an existing EPF member outside EPS whose wages on the new ceiling notification date meet the notified ceiling. Confirm the individual's actual wage, member history and eligible period before changing EPS allocations. [Gazette G.S.R. 847(E), p 2](https://egazette.gov.in/WriteReadData/2026/276595.pdf#page=2)

For an eligible member, the ordinary EPS allocation is 8⅓% of applicable wages from the employer's statutory contribution, subject to the applicable notified ceiling and scheme conditions. The 1 July 2026 rate notification specifies effect from 29 June 2026. G.S.R. 890(E), published in October and effective from 17 September 2026, limits the Central Government's separate contribution under paragraph 4(2) to wages up to INR 15,000 a month. Confirm higher-pension or transitional treatment from the scheme records. [Gazette S.O. 3580(E), p 2](https://egazette.gov.in/WriteReadData/2026/274111.pdf#page=2) · [Employees’ Pension Scheme 2026 para 4](https://pdunass.epfo.gov.in/wp-content/uploads/pdunass-documents/research/e-resources/labour-codes/schemes-2026/eps-scheme-2026.pdf) · [Gazette G.S.R. 890(E), p 2](https://egazette.gov.in/WriteReadData/2026/277193.pdf#page=2)

Under the 2026 central social security rules, ordinary employee state insurance contributions are 3.25% employer and 0.75% employee on applicable wages, rounded up to the next rupee as required by rule 19. The Labour Ministry's clarification lists the INR 21,000 monthly ordinary coverage ceiling and continued contributions through the end of the contribution period when wages cross the ceiling during that period. Check the worker's dates, classification and any exemption. [Social Security (Central) Rules 2026 r 19, pp 159–160](https://www.labour.gov.in/static/uploads/2026/05/49aa9b62c2125499c37399b90e969d67.pdf#page=159) · [Ministry of Labour questions 97, 111 and 124](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf#page=23)

For an ordinary EPF employer under the 2026 scheme, use electronic challan-cum-return Form VII for employee contributions and remit amounts electronically within 15 days of the end of the month. Confirm any approved alternative or extension. [Employees’ Provident Funds Scheme 2026 paras 24 and 28](https://egazette.gov.in/WriteReadData/2026/273957.pdf#page=79) · [G.S.R. 703(E) corrigendum, p 2](https://egazette.gov.in/WriteReadData/2026/275186.pdf#page=2)

Under ESIC's final 2026 general regulations published on 21 November 2026, ordinarily file monthly Form 2 on the designated portal within 15 days of month-end for employees whose contributions are due. Ordinarily remit contributions electronically within 15 days of the end of the calendar month in which they fall due. Check the separate deadlines for permanent closure and the contribution-period filing limit. [ESIC General Regulations 2026 regs 16, 18 and 19, p 131](https://egazette.gov.in/WriteReadData/2026/278125.pdf#page=131)

Record fund membership, assigned employer identifiers, wage and contribution reconciliation and the filing and payment evidence for each worker. Confirm separately billed employer charges and insurance. Obtain current authority guidance for a correction, assessment or arrears issue.

## Other payroll obligations

Check the appropriate central or state rules for the establishment, work location and employee category. Obtain the current minimum-wage notification and classification, scheduled hours and overtime, professional tax, any labour welfare charge and applicable bonus, leave, maternity and gratuity terms. Preserve the relevant time, wage and separation records. This guide leaves case-specific rates, awards, exceptions and authorised action for local review.

Reconcile the working paper to gross pay, each authorised deduction, net pay, the employer's own liabilities and the general ledger. Match payslips, payment evidence and submitted returns to the payroll period. Record the approval and any unresolved item before finalising the run.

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
