---
name: sz-payroll-social
description: "Payroll and social contributions for Eswatini (2026) — 7-day PAYE return/remittance, 2026 ENPF 5%+5% rates up to SZL 4,300/month ceiling (21-day remittance), repeal of Graded Tax and Workmen's Compensation Act 1983 insurance/reporting. Pending local-accountant review."
jurisdiction: SZ
category: payroll
tax_year: 2026
last_updated: 2026-12-15
version: 1.2
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Eswatini payroll and social contributions

Employers operate monthly Pay-As-You-Earn (`PAYE`), remit statutory contributions to the Eswatini National Provident Fund (`ENPF`) and maintain compulsory Workmen's Compensation cover. Amounts below are in emalangeni (`SZL`).

## PAYE withholding and reconciliation

- **PAYE withholding and deemed employees (`Second Schedule`):** Employers withhold income tax from employee remuneration under the Second Schedule deduction tables (after allowable deductions such as statutory ENPF and pension contributions). Independent insurance brokers (`Insurance Act, 2005 s 2`) are deemed employees for PAYE purposes (`Second Sch para (c)`). [Income Tax Amendment Act 20 of 2023, s 38(a)–(b)][amendment] · [ERS PAYE Quick Guide][ers-paye]
- **7-day monthly remittance and return:** PAYE withheld must be remitted together with a monthly declaration return **within 7 days after the end of the month** in which remuneration was paid (`Second Sch para 14(2)`). Late return submission attracts **SZL 200 per day** (`para 14(3A)`); ERS PAYE guidance notes a **20%** late payment penalty plus **18%** p.a. interest. (Note the older SRA *Step-By-Step Guide for New Businesses* still mentions the superseded 14th-day date.) Employers also submit an annual PAYE Reconciliation via TaxEase. [Income Tax Amendment Act 20 of 2023, s 38(d) (pp. S28–S29)][amendment] · [ERS PAYE Quick Guide][ers-paye] · [ERS 2026 PAYE Reconciliation Guide][paye-recon]

## Eswatini National Provident Fund (ENPF)

- **Contribution rates (`5% + 5%`) and eligibility:** Both the employee and employer contribute **5%** each (**10%** combined) of eligible wages up to the statutory monthly ceiling (`SNPF Order, 1974 ss 14, 15, 17`). Regularly employed Eswatini citizens are eligible (`s 7`); **non-citizens are excluded/prohibited** (`s 7` proviso; `enpf_employers.html`), and domestic workers in private households and specified pensioned/student employments are exempt. (`ENPF Bill of 2025` proposes converting ENPF into a National Pension Fund; it remains a Bill.) [SNPF Order 1974, ss 7, 14–17][snpf-order] · [ENPF Employers][enpf-employers]
- **Multi-year monthly wage ceilings (`Legal Notice No. 5 of 2025`):** The *ENPF (Statutory Contributions) Regulations, 2025* (reproduced in ENPF's November 2026 Public Notice) set five annual wage ceilings:

| Calendar year | Monthly wage ceiling (SZL) | Max employee (5%) | Max employer (5%) | Max combined (10%) |
| --- | ---: | ---: | ---: | ---: |
| 2025 | 4,000 | 200 | 200 | 400 |
| 2026 | 4,300 | 215 | 215 | 430 |
| 2027 (from 1 Jan 2027) | 4,600 | 230 | 230 | 460 |
| 2028 | 4,900 | 245 | 245 | 490 |
| 2029 | 5,200 | 260 | 260 | 520 |

For **2026**, maximum statutory ENPF is **SZL 215/month** each (**SZL 430/month** combined) on wages of `SZL 4,300` or more. [ENPF Nov 2026 Public Notice (LN 5 of 2025)][enpf-notice]
- **21-day remittance deadline and penalty:** Every ENPF contribution must be paid **within 21 days after the end of the month** in which the contribution period ends (`SNPF Order 1974 s 14(3)`). Unpaid contributions incur a penalty of **7.5% per month or part of a month** (`s 21(2)`). [SNPF Order 1974, ss 14(3), 21(2)][snpf-order]

**Example (2026 ENPF):** For a covered Swazi citizen earning `SZL 10,000` per month in 2026, pensionable wages are capped at `SZL 4,300`: the employer deducts `4,300 * 5% = 215` (`SZL 215`), contributes `4,300 * 5% = 215` (`SZL 215`), and remits `215 + 215 = 430` (`SZL 430`) to ENPF within 21 days after month-end.

## Graded Tax (repealed) and Workmen's Compensation

- **Graded Tax — REPEALED:** *The Graded Tax (Repeal) Act, 2023* (Act No. 10 of 2023, assented 24 August 2023, published in Government Gazette No. 123 on **15 September 2023**) repealed the Graded Tax Act, 1968 in full (`s 3`). Graded Tax is **no longer levied** (note the ERS `EstwaniIncomeTax` page still prints stale historical Graded Tax text). Existing Graded Tax numbers remain recognised on official documents for 5 years until replaced by a Personal Identity Number (`s 2`). [Graded Tax (Repeal) Act, 2023 (Gazette No. 123)][graded-repeal]
- **Workmen's Compensation (`Workmen's Compensation Act, 1983`, Act No. 7 of 1983):** Every employer other than the Government must **insure and keep insured** with a Minister-approved insurer for all statutory occupational injury/disease liability (`s 25(1)`), and must report any fatal or compensable workplace accident to the Labour Commissioner **within 7 days** of receiving notice or the first day of absence (`s 19(1)`). Exclusions include domestic servants in private households and casual non-trade workers (`s 2(2)`). [Workmen's Compensation Act, 1983, ss 2(2), 19(1), 25(1)][workmens-comp]

[amendment]: https://www.ers.org.sz/documents/IncomeTaxAmendmentAct2023.pdf
[ers-paye]: https://www.ers.org.sz/IncomeTax/Paye
[paye-recon]: https://ers.org.sz/whatsnew-file/1785760698450-PAYE_Recon_Step_by_Step_Guide_and_FAQs.pdf
[snpf-order]: https://enpf.co.sz/wp-content/uploads/2021/03/The-SNPF-Order-of-1974-1.pdf
[enpf-employers]: https://enpf.co.sz/employers/
[enpf-notice]: https://enpf.co.sz/wp-content/uploads/2026/11/Maximum-Statutory-COntribution-Increase.png
[graded-repeal]: https://secure.payspace.com/general/newsletterAttachments.aspx?FromWhere=NewsletterAttachment&AttachmentID=c22b202c-9b4f-438a-b691-ff5901604235
[workmens-comp]: https://eswatinilii.org/akn/sz/act/1983/7/eng@1998-12-01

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
