---
name: ls-payroll-social
description: "Lesotho PAYE for 2026-27, including bands, credits, return, payment and certificate deadlines, and pension contribution boundaries."
jurisdiction: LS
category: payroll
tax_year: 2026
last_updated: 2026-12-01
version: 1.2
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Lesotho Payroll and Social Contributions

This guide covers ordinary pay-as-you-earn (PAYE) for 1 April 2026 to 31 March 2027. Register the employer for PAYE with Revenue Services Lesotho (RSL). Classify cash earnings, benefits and deductions before calculating the employee's withholding. Section 156 requires an employer to withhold from employment income when paid, subject to the domestic assistant exception. Section 18 separates specified fringe benefits, qualifying reimbursements and other exclusions from employment income. [Income Tax Act, ss 18 and 156][act] · [RSL tax registration guide][registration] · [RSL 2026-27 employment income guide][employment]

## Monthly PAYE

| Assessment year | First band at 20% | Excess at 30% | Monthly non-refundable personal credit |
| --- | ---: | ---: | ---: |
| 1 April 2026 to 31 March 2027 | LSL 6,480 | Over LSL 6,480 | LSL 1,020 |
| 1 April 2025 to 31 March 2026 | LSL 6,170 | Over LSL 6,170 | LSL 970 |

Use the table for steady monthly chargeable earnings at ordinary resident rates with a valid declaration and the full credit. Apply each rate to its band, then deduct the credit to a minimum tax of zero. In 2026-27 the full credit offsets tax on LSL 5,100 of monthly chargeable earnings. Under s 95, the annual deduction limit for eligible contributions to an employer superannuation fund is 20% of employment income paid by that employer, shared by the employee and employer, with the employee's contribution counted first. Confirm the fund, contribution and applicable credit before using the table. [Income Tax Act, ss 12, 73 and 95 and Second Schedule][act] · [Income Tax Amendment Act 2014, s 2][amendment] · [Legal Notice 24 of 2026, regs 1 and 3–5][bands-2026] · [Legal Notice 78 of 2025, regs 1 and 3–5][bands-2025] · [RSL PAYE calculator][calculator]

For LSL 10,000 of monthly chargeable earnings in 2026-27, with the full credit, PAYE is LSL 1,332. The first LSL 6,480 produces LSL 1,296 at 20%, the remaining LSL 3,520 produces LSL 1,056 at 30% and the LSL 1,020 credit reduces the resulting LSL 2,352. [RSL 2026-27 employment income guide, example 3][employment]

```oa-check
name: Lesotho 2026-27 PAYE on LSL 10,000 steady monthly chargeable earnings
inputs:
  earnings: 10000
  first_band: 6480
  first_rate: 20
  excess_rate: 30
  credit: 1020
steps:
  - first_band_tax: pct(min(earnings, first_band), first_rate)
  - excess_tax: pct(max(earnings - first_band, 0), excess_rate)
  - net_paye: max(first_band_tax + excess_tax - credit, 0)
expected:
  first_band_tax: 1296
  excess_tax: 1056
  net_paye: 1332
```

## Declarations and changes of employment

- Have the employee give an employer the signed, dated employee declaration to apply an eligible personal credit or superannuation deduction. Use the Commissioner General's form by 1 April, within 7 days after starting employment during the year or within 7 days after a change affecting the claim. Only one employee or beneficiary declaration may be in force. For multiple jobs, the employee gives a signed secondary employment form to each other employer by 1 April or within 7 days of starting that job during the year. Apply the declarations to future withholding after receipt. Confirm the current form copies and filing route with RSL. [Income Tax Regulations 1994, regs 20–21 and 23][reg-declarations] · [Legal Notice 111 of 1996, regs 6 and 8][reg-amendment]
- Without an employee declaration, withhold at the standard 25% rate on each employment payment. The same rate applies to a non-resident under reg 19(8), with an exception for people within Income Tax Act s 12(2). For a qualifying employee with a declaration, reg 19 uses annualised earnings, the eligible credit and tax already withheld, spread over the remaining pay periods. Apply its calculation for variable monthly earnings and its separate formulas for fortnightly or weekly pay. [Income Tax Act, ss 3 and 12(2)][act] · [Income Tax Regulations 1994, reg 19(2)–(8) and (13)][reg-withholding] · [Legal Notice 111 of 1996, reg 5][reg-amendment]
- When an employee leaves during the year, give them a statement of pay to date, tax withheld and the period employed. The employee gives it to the new employer, who includes the prior pay and tax in the reg 19 calculation. The withholding certificate obligation under s 163 also applies. [Income Tax Regulations 1994, reg 19(11)–(12)][reg-declarations] · [Income Tax Act, s 163][act]

## Returns, payment and employee certificates

- **Monthly.** File the employer's PAYE return by the 15th of the following month under RSL's ordinary timetable. Pay the amount withheld within 15 days after the end of the month of withholding. RSL publishes the return route through e-Taxation. Check any extension or amended return for the period. [Income Tax Act, ss 156 and 166][act] · [Income Tax Regulations 1994, reg 25(a)][reg-payment] · [RSL filing and payment dates][dates] · [RSL e-Taxation guide][efiling]
- **Annual.** Keep records of each payee's payments and tax withheld. File the prescribed statement within 28 days after the assessment year ends, subject to any further time the Commissioner General allows. Issue the employee's certificate within 28 days after the year ends, or within 7 days after the employee leaves during the year. RSL's Form P.16 is the certificate of total emoluments and tax deducted. Confirm the annual statement form and filing channel for the year. [Income Tax Act, ss 163–164][act] · [RSL Form P.16][p16]
- **Separate employer tax.** Assess whether the employer owes fringe benefits tax under ss 116–118. The 40% rate applies to the grossed-up taxable amount under s 117. RSL describes quarterly collection and annual accounting. Check each benefit's valuation, exclusions and filing and payment obligations. [Income Tax Act, ss 116–118 and Fourth Schedule][act] · [RSL fringe benefits tax ruling][fbt] · [RSL income tax services][rsl]

## Contributions and worker protection

Determine the applicable fund and employment terms before applying a contribution rate. The Pension Funds Act 2019 regulates pension funds and their registration and supervision. The Income Tax Act's 20% deduction limit describes tax treatment. For the Specified Offices Defined Contribution Pension Fund, Legal Notice 59 of 2025 sets monthly salary contributions of 10% for the employer and 5% for the member from 1 April 2025. Check membership, later notices and any separate gratuity requirements. The Public Officers' Defined Contribution Pension Fund is a separate scheme. [Pension Funds Act 2019][pensions] · [Income Tax Act, s 95][act] · [Specified Offices contribution notice, regs 1–3][specified] · [Public Officers' Fund][public-officers]

The Government's 2025-26 budget speech proposed a national contributory scheme. [2025-26 budget speech][budget]

Confirm the operative instrument and commencement before applying any general contribution. Check severance or an applicable more advantageous separation benefit and work injury compensation for covered workers. Confirm compensation amounts and claim-specific rules against the applicable instrument. [Labour Act 2024, s 136][labour] · [Workmen's Compensation Act 1977, ss 2 and 4–5][work-injury]

Verify worker classification, personal credit eligibility, cross-border cases, benefit valuation, penalties, exact annual filing and any extension with RSL or a local accountant. Scheme enrolment, pension reporting, contribution ceilings and actual worker or employer obligations require separate evidence.

[act]: https://www.rsl.org.ls/sites/default/files/2024-05/Income%20Tax%20Act%201993%20%20Updated%20up%20to%201%20April%202012_0.pdf
[registration]: https://www.rsl.org.ls/sites/default/files/2025-06/Guide%20on%20Tax%20Registration.pdf
[employment]: https://www.rsl.org.ls/sites/default/files/2026-09/Guide%20on%20Taxation%20of%20Employment%20Income%2026-27%20%281%29.pdf
[amendment]: https://www.rsl.org.ls/sites/default/files/2024-08/INCOME%20TAX%20AMENDMENT%20ACT%20NO%202%20OF%202014.pdf#page=2
[bands-2026]: https://www.rsl.org.ls/sites/default/files/2026-09/INCOME%20TAX%20%28AMA%29%20REGULATIONS%20No.24%20of%20%202026.%20%281%29%20%281%29_0.pdf#page=2
[bands-2025]: https://archive.gazettes.africa/archive/ls/2025/ls-government-gazette-dated-2025-05-09-no-41.pdf#page=2
[reg-withholding]: https://www.rsl.org.ls/sites/default/files/2024-08/Income%20Tax%20Regulations%20to%20the%20Principal%20Law%20%20Legal%20Notice%20No%2023%20of%201994.pdf#page=18
[reg-declarations]: https://www.rsl.org.ls/sites/default/files/2024-08/Income%20Tax%20Regulations%20to%20the%20Principal%20Law%20%20Legal%20Notice%20No%2023%20of%201994.pdf#page=23
[reg-payment]: https://www.rsl.org.ls/sites/default/files/2024-08/Income%20Tax%20Regulations%20to%20the%20Principal%20Law%20%20Legal%20Notice%20No%2023%20of%201994.pdf#page=28
[reg-amendment]: https://www.rsl.org.ls/sites/default/files/2024-06/Income%20Tax%20Amendment%20Regulations%20to%20the%20Principal%20Regulations%20Legal%20Notice%20No%20111%20of%201996.pdf#page=3
[calculator]: https://www.rsl.org.ls/PAYE%20Tax%20Calculator
[dates]: https://www.rsl.org.ls/important-dates
[efiling]: https://www.rsl.org.ls/sites/default/files/2024-06/How%20to%20access%20e-taxation%20Platform.pdf
[p16]: https://www.rsl.org.ls/sites/default/files/2024-08/P16%20-%20form.pdf
[fbt]: https://www.rsl.org.ls/sites/default/files/2025-08/Fringe%20Benefit%20Tax%20-Public%20Ruling%20%281%29.pdf
[rsl]: https://www.rsl.org.ls/income-tax
[pensions]: https://lesotholii.org/akn/ls/act/2019/5/eng%402019-11-15/source.pdf
[specified]: https://archive.gazettes.africa/archive/ls/2025/ls-government-gazette-dated-2025-03-28-no-26.pdf
[public-officers]: https://pensionfund.org.ls/
[budget]: https://finance.gov.ls/PDFDocuments/Budget%20Speech%202025-638755902711080167.pdf
[labour]: https://mps.gov.ls/wp-content/uploads/2025/01/Labour-Act-2024.pdf
[work-injury]: https://lesotholii.org/akn/ls/act/1977/13/eng%401977-12-31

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
