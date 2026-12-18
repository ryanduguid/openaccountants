---
name: mw-payroll-social
description: "Malawi payroll, PAYE withholding, mandatory pension contributions under the Pension Act 2023 and 2025 RBM Directives, Fringe Benefits Tax and 1% TEVET payroll levy for 2026. Pending local accountant review."
jurisdiction: MW
category: payroll
tax_year: 2026
tax_year_notes: "Reflects PAYE brackets effective 30 December 2025, 2025 Reserve Bank of Malawi Pension Orders/Directives under the Pension Act 2023, and TEVET levy aligned to the 1 April – 31 March fiscal year."
version: 1.2
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malawi payroll and social contributions

Employers in Malawi operate PAYE withholding under the *Taxation Act* (Cap. 41:01), enrol eligible staff in a licensed pension fund under the *Pension Act, 2023* (Act No. 6 of 2023, which superseded the *Pension Act, 2011*), remit quarterly Fringe Benefits Tax (FBT), and pay the annual TEVET payroll levy. Malawi has no separate broad-based state social-insurance payroll tax. Amounts below are in Malawi kwacha (MWK). [Taxation Act, ss 94A and 102][act] · [RBM Pensions Supervision][rbm-pensions]

## PAYE withholding and Fringe Benefits Tax

- **PAYE withholding scale** — From **30 December 2025**, employers deduct PAYE on monthly taxable pay (after deducting the employee's deductible pension contribution) at **0%** on the first MWK 170,000, **30%** on the next MWK 1,400,000 (MWK 170,001–1,570,000), **35%** on the next MWK 8,430,000 (MWK 1,570,001–10,000,000), and **40%** above MWK 10,000,000 (see `mw-income-tax` for the prior 19 April 2024 – 29 December 2025 scale). [Act No. 36 of 2025, s 6][act36] · [MRA March 2026 notice][mra-mar26]
- **PAYE remittance deadline** — Employers must remit deducted PAYE to the MRA **not later than the 14th day from the end of the month during which the tax was deducted**. [MRA PAYE brochure 2024–2025][paye24]
- **Fringe Benefits Tax (FBT)** — Employers (other than the Government) pay **30%** FBT on the taxable value of employee fringe benefits quarterly **within 14 days** after the end of each quarter (see `mw-income-tax`). [Taxation Act, s 94A and Eleventh Schedule (e)][act] · [MRA FBT Q1 2026 notice][fbt-q1]

## Mandatory pension contributions (*Pension Act, 2023*)

- **Minimum contribution rates and tax order** — Mandatory contributory pension minimums are **10%** employer and **5%** employee (**15% total**) of pensionable emoluments, with the employee's ordinary contribution deducted under *Taxation Act* section 37 and the Fifth Schedule before computing PAYE (note: the consolidated text of *Pension Act, 2023* ss 12–13 is not directly retrieved here; these rates follow the pre-2023 statutory baseline carried forward under the 2025 RBM Directives citing ss 12–13). [Taxation Act, s 37][act] · [Act No. 17 of 2023, s 4][act17] · [Pensionable Emoluments Directive, 2025 (GN 58/2025)][gn58]
- **Pensionable emoluments base (`GN 58/2025`)** — Under paragraph 3 of the *Pension (Pensionable Emoluments) Directive, 2025* (made under s 12 and s 68(1) of the *Pension Act, 2023*), pensionable emoluments comprise: (a) guaranteed wages; (b) housing or accommodation allowance (included only where not payable in lieu of accommodation and exceeding 40% of guaranteed wages, and then only the excess above **40%**); (c) regular commissions; and (d) normal-duty contractual cash allowances. Paragraph 4 excludes 27 items unless a contract or collective agreement provides otherwise, including utilities, medical aid, overtime, leave grants, performance bonuses (unless sole remuneration), car/fuel allowances, hardship allowances and directors' fees. [Pensionable Emoluments Directive, 2025 (GN 58/2025), paras 3–4][gn58]
- **Exempt worker classes (`GN 63/2025`)** — The *Pension (Exemptions) Order, 2025* (revoking the 2011 and 2015 Orders) exempts domestic workers, expatriates holding a valid Temporary Employment Permit (TEP), employees on non-renewable specified-task contracts not exceeding 6 months, seasonal employees on non-renewable contracts, employees engaged above the employer's retirement age, and listed constitutional office-holders. [Pension Exemptions Order, 2025 (GN 63/2025)][gn63]
- **Remittance and late-payment interest (`GN 62/2025`)** — Contributions are remitted monthly to the licensed pension fund (verify exact statutory day-count in s 13 of Act No. 6 of 2023; 14 days after month-end under the prior statutory framework). Under the *Pension (Penalty Interest Rate for Outstanding Employer and Employee Contributions) Order, 2025*, unpaid contributions attract penalty interest at the **Reserve Bank of Malawi policy rate plus 10% per annum, compounded daily**. [Pension Penalty Interest Order, 2025 (GN 62/2025)][gn62]

## TEVET levy (skills development)

- **TEVET levy rate and base** — **1%** of basic payroll ("total basic annual emoluments" paid to employees that are subject to PAYE) under section 20 of the *Technical, Entrepreneurial and Vocational Education and Training Act* (Cap. 55:06). Collected by the MRA via the online TEVET Levy Assessment System (`tlas.mra.mw`) and MyTax, and deductible for income tax purposes (`TEVET Act, s 20(6)`). [MRA TEVET 2018 notice][tevet18] · [MRA TEVET reminder 2024][tevet24] · [MRA TEVET online notice][tevet-online] · [Act No. 36 of 2025, s 2 (inserting s 65C)][act36]
- **TEVET fiscal year and penalty** — Aligned to the **1 April to 31 March** financial year (with Employer Data Forms covering April–March payroll); unpaid levy after 31 March attracts a **20% penalty** under section 21(1) of the *TEVET Act*. [MRA TEVET reminder 2024][tevet24]

**Example (monthly payroll cost and deductions).** An employee has MWK 1,000,000 guaranteed monthly wages (no excluded allowances), so pensionable emoluments are MWK 1,000,000. The employer contributes 10% (`1,000,000 x 10% = 100,000`) and deducts 5% employee pension (`1,000,000 x 5% = 50,000`), leaving MWK 950,000 taxable pay for PAYE (`1,000,000 - 50,000 = 950,000`). PAYE is `0%` on the first MWK 170,000 (`0`) plus `30%` on the remaining MWK 780,000 (`780,000 x 30% = 234,000`), giving net take-home pay of **MWK 716,000** (`950,000 - 234,000 = 716,000`). Separately, the employer accrues **MWK 10,000** (`1,000,000 x 1% = 10,000`) towards the annual 1% TEVET levy.

[act]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/06b35bf5-faa2-4fa1-81f7-af650cce4dff/content
[act17]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/72477a6a-7348-4dd8-8a05-a7ea265a5e00/content
[act36]: https://www.mra.mw/admin/storage/download_files/1767960355_Taxation%20%28Amendment%29%20ACT.pdf
[mra-mar26]: https://www.mra.mw/admin/storage/download_files/1774423425_NEW%20TAX%20MEASURES%20UNDER%20AMENDED%20TAXATION%20AND%20VALUE%20ADDED%20TAX%20LAWS%20%20March%202026.pdf
[paye24]: https://web.archive.org/web/20240528011103id_/https://www.mra.mw/assets/upload/downloads/PAYE_Brochure_English_April_2024-March_2025.pdf
[fbt-q1]: https://www.mra.mw/admin/storage/download_files/1783499857_APPLICABLE%20COMMERCIAL%20RATE%20FOR%20FRINGE%20BENEFIT%20TAX%20ON%20EMPLOYER%20PROVIDED%20CONCESSIONAL%20LOANS%20FOR%20THE%20FIRST%20QUARTER%20%28APRIL%20TO%20JUNE%202026%29.pdf
[rbm-pensions]: https://www.rbm.mw/Supervision/PensionsandInsurance/?activeTab=PISUPensions
[gn58]: https://www.rbm.mw/FinancialSectorRegulation/GetContentFile/?ContentID=61962
[gn62]: https://www.rbm.mw/FinancialSectorRegulation/GetContentFile/?ContentID=61961
[gn63]: https://www.rbm.mw/FinancialSectorRegulation/GetContentFile/?ContentID=61958
[tevet18]: https://www.mra.mw/admin/storage/downloads/PAYMENT_OF_TEVET_LEVY_2018_18X3Cols_(3).pdf
[tevet24]: https://www.mra.mw/admin/storage/downloads/REMINDER_TO_PAY_TEVET_LEVY_DUE_AND_SUBMISSION_OF_DATA_FORMS_BY_MARCH_2024.pdf
[tevet-online]: https://www.mra.mw/admin/storage/downloads/TEVET_Levy_Online_Payments.pdf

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
