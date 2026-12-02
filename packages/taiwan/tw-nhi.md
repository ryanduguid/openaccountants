---
name: tw-nhi
description: Use this skill whenever asked about Taiwan National Health Insurance (NHI) contributions. Trigger on phrases like "NHI Taiwan", "健保", "全民健康保險", "健保費", "supplementary premium", "補充保費", "NHI self-employed", "health insurance Taiwan", "NHIA", "衛生福利部中央健康保險署", or any question about computing, paying, or understanding NHI premiums for employees, employers and self-employed people in Taiwan. This skill covers the general premium rate, supplementary premium, insured payroll categories, and payment obligations. ALWAYS read this skill before advising on Taiwan NHI.
version: 1.2
jurisdiction: TW
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
depends_on:
  - tw-income-tax
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Taiwan National Health Insurance contributions

Use this guide for ordinary 2026 National Health Insurance (NHI) premiums for private-sector employees, business owners, self-employed people and members insured through occupational unions. Identify the insured category, period, monthly insured payroll and registered dependants before using a rate or table.

| Field | Value |
| --- | --- |
| Authority | National Health Insurance Administration (NHIA) |
| Currency | New Taiwan dollars (NTD) |
| Validated by | Pending — requires sign-off by a Taiwan CPA or labour law practitioner |

## General premiums

- **Rates.** NHIA uses a general premium rate of 5.17% and a separate supplementary premium rate of 2.11%, both effective from 1 January 2021 and applicable to the ordinary 2026 calculations below. [NHIA general premium calculation](https://www.nhi.gov.tw/en/cp-1112-0dec1-201-2.html) and [NHIA calculation examples](https://www.nhi.gov.tw/en/cp-69-516ec-36-2.html).
- **Insured payroll.** The schedule effective 1 January 2026 starts at NT$29,500 for the ordinary first employee bracket and ends at NT$313,000 at grade 58. Use the assigned bracket and verify any category-specific floor, part-time status or adjustment before using the schedule. [NHIA 2026 insured payroll brackets](https://www.nhi.gov.tw/en/cp-19435-fdaba-114-2.html).
- **Private-sector employees.** For employees of ordinary state-run and private enterprises and other defined employers under Article 10 Category 1 items 2 and 3, the insured pays 30%, the insurance unit 60% and government 10%. Check the category for a public official, private school employee or other special worker. [NHI Act, Articles 10 and 27](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001).
- **Dependants.** Use the employee's actual registered dependants, capped at 3 for premium calculation. For the ordinary employer share, use the published average rather than the employee's actual number. The published factor is 0.56 from 1 January 2024 and is used in the 2026 examples. Use the NHIA table to account for whole-dollar rounding. [NHI Act, Articles 18 and 29](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA calculation method](https://www.nhi.gov.tw/en/cp-1112-0dec1-201-2.html).
- **Owners and independent professionals.** Article 10 Category 1 items 4 and 5 include employers, self-employed business owners and independently practising professionals or technicians. The insured bears the full general premium for the insured and covered dependants. Check the actual qualifying category before enrolling or changing status. [NHI Act, Articles 10 and 27](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA 2026 owner premium table](https://www.nhi.gov.tw/en/cp-19441-8fdd7-66-2.html).
- **Owner and practitioner declarations.** NHIA ordinarily starts at the top insured payroll grade for these Category 1 members. An eligible lower declaration requires evidence of income and category. For 2026, NHIA lists a NT$42,000 floor for employers with fewer than 5 insured employees and applicable other self-employed workers. It lists NT$45,800 for employers with at least 5 insured employees and certain specified professions. Check the highest applicable employee grade and any other relevant reported social insurance or pension bases. [NHIA declaration and adjustment rules](https://www.nhi.gov.tw/ch/cp-3267-17132-2586-1.html) and [NHIA owner declaration guide](https://www.nhi.gov.tw/ch/dl-7754-c8f9c1b9847d4ca0a4d2590807c95806-1.pdf#page=1).
- **Occupational union.** An eligible worker insured in Category 2 through an occupational union generally pays 60% and government 40%. Confirm actual membership and the category with the union and NHIA. [NHI Act, Articles 10 and 27](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA 2026 union premium table](https://www.nhi.gov.tw/en/cp-19436-a0e54-65-2.html).

## Registration and payments

Confirm the insurance unit and effective date with NHIA. Keep the employee and dependant records, accepted declaration, bills, payments and agency posting. Check the applicable process for someone who works for more than one employer, changes category or comes to or leaves Taiwan.

- **General premium due date.** The insurance unit generally withholds the employee's ordinary Category 1 share and remits it with its own share by the end of the following month. Where a member pays through a union or other insurance unit, follow the member's billed date and confirm the unit's separate monthly remittance. [NHI Act, Article 30](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA premium payment deadlines](https://www.nhi.gov.tw/ch/cp-3300-d7f23-2596-1.html).

## Supplementary premiums

- **Covered income.** Check 6 distinct income types for the beneficiary's supplementary premium. They are excess bonuses, pay from employment outside the insured unit, professional practice income, dividends, interest and rent. An ordinary excess bonus is the applicable accumulated bonus above 4 times the insured payroll. Check exclusions for income already counted in the applicable insured payroll and other statutory exceptions. [NHI Act, Article 31](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA supplementary premium formula](https://www.nhi.gov.tw/ch/cp-4516-74b0f-2613-1.html).
- **Single-payment thresholds.** NHIA's ordinary threshold for professional practice income, dividends, interest and rent is NT$20,000 per payment. For dividends to a person insured as an employer or self-employed owner, first deduct the part already counted in the insured payroll. For covered pay from outside the insured unit, use the statutory monthly minimum wage for the payment period, NT$29,500 in 2026. Apply any category or low-income exception. [NHIA supplementary premium formula and thresholds](https://www.nhi.gov.tw/ch/cp-4516-74b0f-2613-1.html) and [Ministry of Labor 2026 minimum wage](https://english.mol.gov.tw/21139/40790/87087/).
- **Cap and remittance.** The usual beneficiary cap is a NT$10 million chargeable base per single payment. The responsible payer withholds and normally remits by the end of the month after payment. Check any statutory withholding exception, income-specific adjustment, receipt and payment period. [NHI Act, Article 31](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA supplementary premium withholding](https://www.nhi.gov.tw/ch/cp-2845-3f92d-3150-1.html).
- **Employer wage difference.** An ordinary insurance unit for employees calculates its own supplementary premium on the positive difference between the month's covered salary payments and the corresponding combined insured payroll, using 2.11%. Reconcile the two bases and pay under the separate employer process. [NHI Act, Article 34](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=L0060001) and [NHIA supplementary premium formula](https://www.nhi.gov.tw/ch/cp-4516-74b0f-2613-1.html).

## Worked 2026 amounts

- **Ordinary employee.** At an insured payroll of NT$29,500 with no registered dependants, the employee pays NT$458 and the ordinary employer pays NT$1,428. The government share in the table is NT$238. [NHIA employee premium table effective 1 January 2026](https://www.nhi.gov.tw/en/cp-19434-822cf-64-2.html).
- **Small business owner.** With an accepted insured payroll of NT$42,000 and no registered dependants, a Category 1 owner pays NT$2,171 for the month. The example assumes the lower declaration is eligible and accepted. [NHIA owner premium table effective 1 January 2026](https://www.nhi.gov.tw/en/cp-19441-8fdd7-66-2.html).
- **Chargeable dividend.** A single NT$500,000 dividend payment wholly chargeable to the beneficiary supplementary premium yields NT$10,550 at 2.11%. Establish the actual recipient and exclusion facts before withholding. [NHIA supplementary premium formula](https://www.nhi.gov.tw/ch/cp-4516-74b0f-2613-1.html).
- **Employer supplementary amount.** With NT$200,000 of eligible monthly salary payments and NT$180,000 of combined insured payroll, the chargeable difference is NT$20,000 and the employer supplementary premium is NT$422. [NHIA supplementary premium formula](https://www.nhi.gov.tw/ch/cp-4516-74b0f-2613-1.html).

## Evidence for the actual case

Obtain the accepted insured category, headcount, insured payroll, dependant count, premium notice, reporting period and payment receipt. Obtain the underlying income records and any supplementary withholding exemption evidence. Confirm any special residence, multiple employment, tax deduction, deadline extension, arrears action or later-year table before applying it. Local practitioner review remains pending.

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
