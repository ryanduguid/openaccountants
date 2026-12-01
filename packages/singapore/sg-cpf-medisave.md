---
name: sg-cpf-medisave
description: Use this skill whenever asked about Singapore CPF MediSave contributions for self-employed persons (SEPs). Trigger on phrases like "MediSave contribution", "CPF self-employed", "how much MediSave do I pay", "net trade income CPF", "voluntary CPF contributions", "BHS", "Basic Healthcare Sum", "MediShield Life", or any question about MediSave obligations for a self-employed client in Singapore. This skill covers mandatory MediSave rates by age, contribution caps, voluntary CPF contributions, tax relief, payment deadlines, penalties, and edge cases. ALWAYS read this skill before touching any Singapore CPF/MediSave-related work.
version: 2.1
jurisdiction: SG
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Singapore self-employed CPF MediSave

| Field | Value |
| --- | --- |
| Coverage | 2026 work year with separate 2025 rates and limits where needed |
| Currency | SGD |
| Contributor | Open Accountants |
| Validated By | Pending -- licensed Singapore practitioner sign-off required |
| Validation Date | Pending |

## Determine the compulsory amount

For the ordinary self-employed case, confirm Singapore citizenship or permanent residency, work year, age on 1 January, pensioner classification and annual net trade income (NTI) as assessed by IRAS. A self-employed person whose annual NTI is more than SGD 6,000 generally owes compulsory MediSave. Exactly SGD 6,000 does not trigger ordinary compulsory contributions. [CPF Self-Employed Persons Regulations, regs 2–4](https://sso.agc.gov.sg/SL/CPFA1953-RG25) · [CPF Board self-employment guide](https://www.cpf.gov.sg/member/growing-your-savings/cpf-contributions/saving-as-a-self-employed-person)

Reconcile assessed NTI to gross trade income less allowable business expenses, capital allowances and trade losses determined by IRAS. From work year 2025, exclude net platform earnings already declared to CPF Board by the platform operator from the ordinary self-employed calculation. Check the actual work and reporting status and apply the separate platform rules to that income. [CPF Self-Employed Persons Regulations, reg 2A](https://sso.agc.gov.sg/SL/CPFA1953-RG25) · [CPF Board rate and NTI guidance](https://www.cpf.gov.sg/service/article/how-do-i-derive-my-medisave-contributions-amount-as-a-self-employed-person)

For non-pensioners, use the age at 1 January and the applicable work-year limit. Apply the listed rate to relevant NTI in the lower and full bands. Use the CPF Board formula or its calculator for NTI over SGD 12,000 up to SGD 18,000. Disregard a fraction of a dollar in the contribution amount under reg 14. [CPF Board 2026 table, p 1](https://www.cpf.gov.sg/service/sfc/servlet.shepherd/document/download/069IW00000G4S1QYAV#page=1) · [CPF Board 2025 table, p 1](https://www.cpf.gov.sg/service/sfc/servlet.shepherd/document/download/069IW00000G4TomYAF#page=1) · [CPF Self-Employed Persons Regulations, reg 14](https://sso.agc.gov.sg/SL/CPFA1953-RG25)

| Age on 1 January | Over SGD 6,000 up to SGD 12,000 | Over SGD 18,000 | Maximum 2026 | Maximum 2025 |
| --- | --- | --- | --- | --- |
| Below 35 | 4% | 8% | SGD 7,680 | SGD 7,104 |
| 35 to below 45 | 4.5% | 9% | SGD 8,640 | SGD 7,992 |
| 45 to below 50 | 5% | 10% | SGD 9,600 | SGD 8,880 |
| 50 or older | 5.25% | 10.5% | SGD 10,080 | SGD 9,324 |

If CPF Board treats the person as a pensioner for these rules, use its separate table and phase-in formula. Above SGD 18,000 of NTI, the pensioner rate is 6% in both years with maximum contributions of SGD 5,760 for 2026 and SGD 5,328 for 2025. [CPF Board 2026 pensioner table, p 2](https://www.cpf.gov.sg/service/sfc/servlet.shepherd/document/download/069IW00000G4S1QYAV#page=2) · [CPF Board 2025 pensioner table, p 2](https://www.cpf.gov.sg/service/sfc/servlet.shepherd/document/download/069IW00000G4TomYAF#page=2)

## Reconcile the notice and payment

Use the date on the CPF Board notice of contributions for the ordinary 30-day payment period. Match IRAS's assessment to the work year, then reconcile the notice, prior deposits or deductions and the remaining amount due. Use any extended period the Board actually grants. Confirm the notice or ask the Board for the applicable route when no notice has issued. [CPF Self-Employed Persons Regulations, regs 7A, 8A and 15–16](https://sso.agc.gov.sg/SL/CPFA1953-RG25) · [CPF Board self-employment guide](https://www.cpf.gov.sg/member/growing-your-savings/cpf-contributions/saving-as-a-self-employed-person)

Where Contribute As You Earn deductions or advance MediSave payments have been made, match them to the CPF Board record. Confirm instalments, the balance, any interest and the due date with the Board. The statutory payment period continues during an IRAS objection or appeal unless the Board extends it. [CPF Self-Employed Persons Regulations, regs 7A, 8A and 16–17AB](https://sso.agc.gov.sg/SL/CPFA1953-RG25) · [CPF Board self-employment guide](https://www.cpf.gov.sg/member/growing-your-savings/cpf-contributions/saving-as-a-self-employed-person)

Match a bank reference to the CPF Board receipt before classifying it as compulsory MediSave, an instalment, a voluntary top-up or employment-related CPF. Keep the notices and payment records separately from insurance premiums and other MediSave withdrawals. An unexplained bank label leaves the payment type open.

## Employment, platform work and savings limits

Employment or platform contributions can coexist with compulsory MediSave on separate trade income. Regulation 9A allows a written application where CPF contributions were paid on wages, platform remuneration or both. The CPF Board's 2026 application guidance gives annual employment income above SGD 96,000 excluding Additional Wages, or annual platform-work income above SGD 96,000. For mixed income, confirm eligibility with the Board. Regulation 9A applies the Third Schedule maximum to aggregate contributions excluding contributions on Additional Wages. Use the reduction approved by the Board. [CPF Self-Employed Persons Regulations, reg 9A and Third Schedule](https://sso.agc.gov.sg/SL/CPFA1953-RG25) · [CPF Board reduction conditions](https://www.cpf.gov.sg/service/article/what-are-the-conditions-for-applying-to-limit-my-medisave-payable-as-a-self-employed-person)

The published Basic Healthcare Sum is SGD 79,000 for 2026, including the cohort that turns 65 in 2026. For those already over 65, use the cohort amount. Compulsory MediSave remains due when the account has reached its applicable sum. Excess first goes to the Special or Retirement Account as applicable, up to the Full Retirement Sum, then to the Ordinary Account. [CPF Board Basic Healthcare Sum](https://www.cpf.gov.sg/service/article/what-is-the-basic-healthcare-sum) · [CPF Board excess MediSave guidance](https://www.cpf.gov.sg/service/article/do-i-still-have-to-contribute-to-medisave-as-a-self-employed-person-even-though-my-medisave-balance-has-reached-the-basic-healthcare-sum-bhs)

## Singapore income tax relief

From YA 2026, the separate CPF relief covers qualifying compulsory MediSave paid in the preceding year, including where the taxpayer has no assessable NTI for that YA. Apply the overall SGD 80,000 limit on total personal reliefs. Reconcile the actual payment year and IRAS record. [IRAS CPF relief for the self-employed, YA 2026 onwards](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-(cpf)-relief-for-self-employed-employee-who-is-also-self-employed)

Calculate relief on voluntary CPF separately. The IRAS rules from YA 2026 use the 37% of assessed NTI limit, the SGD 37,740 CPF annual limit and actual qualifying voluntary payments. Account for the compulsory relief deductions and any relevant platform-worker or employment treatment in the IRAS computation. Check contributions against the actual relief and any separate cash top-up rules before relying on a figure. [IRAS compulsory and voluntary relief limits](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-(cpf)-relief-for-self-employed-employee-who-is-also-self-employed)

## Examples and evidence still required

The examples use ordinary 2026 non-pensioner rates and no approved reductions. Reconcile the resulting estimate to the actual notice. [CPF Board 2026 non-pensioner table](https://www.cpf.gov.sg/service/sfc/servlet.shepherd/document/download/069IW00000G4S1QYAV#page=1)

| Age at 1 January and assessed NTI | Estimated compulsory MediSave |
| --- | --- |
| Age 30, SGD 6,000 | SGD 0 |
| Age 30, SGD 10,000 | SGD 400 at 4% |
| Age 30, SGD 15,000 | SGD 960 using the CPF Board phase-in formula, SGD 480 plus 16% of SGD 3,000 |
| Age 40, SGD 100,000 | SGD 8,640, the 2026 maximum for that band |

Check the actual taxpayer status, assessment, notice, payment record, each income source, approved reduction and practitioner validation. Confirm no-notice cases, special licences, late interest and penalties, disputes, refunds, cross-border work, employer obligations and detailed platform computations separately.

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 2.1 | 2 December 2026 | Verified the 2025 and 2026 schedules, corrected the CPF notice trigger and separated contributions, savings limits and tax relief |

### Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

The most up-to-date, verified version of this skill is maintained at [openaccountants.com](https://openaccountants.com). Log in to access the latest version, request a professional review from a licensed accountant, and track updates as tax law changes.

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
