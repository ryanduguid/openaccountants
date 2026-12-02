---
name: in-pf-esi-employer
description: Check Indian domestic employer EPF, EPS, EDLI and ESI coverage, wage bases, contribution allocations and employer returns for the applicable period.
version: "1.2"
jurisdiction: IN
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: Mayur Deokar
review_status: pending_review
category: international
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# India employer provident fund and state insurance

> **Prior review.** **Mayur Deokar** reviewed the earlier guide's rates and thresholds on 2026-06-06. The additions and later amendments remain pending review. The previous credit remains in the frontmatter and partner roster.

Use this guide for the ordinary domestic employer contribution workflow. Obtain the establishment's scheme registration, actual worker classifications and memberships, pay period and wage composition. Use `india-payroll` for separate salary withholding and reporting.

## Coverage and period

- **Statutory framework.** Apply the relevant Code on Social Security provisions from the notified commencement of 21 November 2025 and the schemes, regulations and notifications for the specific payroll period. Check the transition for a correction or arrears. The earlier instruments remain relevant to earlier covered periods. [Code on Social Security](https://www.labour.gov.in/static/uploads/2025/07/b0620548445580767b5c0d18c95c26f7.pdf) · [Labour Ministry transition questions](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf) · [EPFO 2026 schemes](https://pdunass.epfo.gov.in/research.html)
- **Establishment tests.** Chapter III ordinarily covers establishments with 20 or more employees. Chapter IV ordinarily covers establishments with 10 or more persons other than seasonal factories. Check the First Schedule exceptions, area and benefit notifications, establishment and worker classifications, voluntary coverage and any existing exemption. [Code on Social Security, First Schedule](https://www.labour.gov.in/static/uploads/2025/07/b0620548445580767b5c0d18c95c26f7.pdf#page=99)
- **Wage evidence.** Apply the Code definition and actual scheme. Check basic pay, dearness and retaining allowances, listed exclusions and the applicable excess-allowance addition above 50%. Calculate the scheme wage before applying the coverage or contribution ceiling. [Code on Social Security, s 2(88)–(89)](https://www.labour.gov.in/static/uploads/2025/07/b0620548445580767b5c0d18c95c26f7.pdf) · [Labour Ministry wage and scheme questions](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf)

## Chapter III contributions

- **EPF ceiling and membership.** S.O. 5109(E) sets the Chapter III monthly wage ceiling at INR 25,000 from 17 September 2026. The prior ordinary threshold was INR 15,000. Verify existing or voluntary membership, the actual wage period, transition treatment and any higher-wage arrangement before changing deductions. [S.O. 5109(E)](https://egazette.gov.in/WriteReadData/2026/276299.pdf#page=2) · [EPF Scheme 2026](https://egazette.gov.in/WriteReadData/2026/273957.pdf)
- **Provident fund rates.** For ordinary covered establishments, employer and employee each contribute 12% of the applicable wages under S.O. 3582(E), with deemed effect from 21 November 2025. Check the notified exceptions and scheme treatment. Reconcile the employer contribution between the provident and pension funds for an eligible member. [S.O. 3582(E)](https://egazette.gov.in/WriteReadData/2026/274112.pdf#page=2) · [EPF Scheme 2026](https://egazette.gov.in/WriteReadData/2026/273957.pdf)
- **Pension allocation.** S.O. 3580(E) sets the ordinary pension allocation at 8⅓% of the eligible wage from the employer contribution, with effect from 29 June 2026. G.S.R. 847(E) covers the specified existing EPF members outside EPS who meet the new wage ceiling on 17 September. G.S.R. 890(E) separately limits the Central Government's contribution base to INR 15,000 from 17 September. Check the member, wage period, age and any higher pension or historical case. [S.O. 3580(E)](https://egazette.gov.in/WriteReadData/2026/274111.pdf#page=2) · [G.S.R. 847(E)](https://egazette.gov.in/WriteReadData/2026/276595.pdf#page=2) · [G.S.R. 890(E)](https://egazette.gov.in/WriteReadData/2026/277193.pdf#page=2)
- **Deposit-linked insurance.** S.O. 3581(E) prescribes the employer's monthly 0.5% insurance contribution from 29 June 2026. Apply the scheme wage and the notified Chapter III wage ceiling under paragraph 5. Round to the nearest rupee, with 50 paise rounded up. Remit the ordinary amount within 15 days of month end and keep separate records of insurance charges and any exemption. The employer bears its contribution. [S.O. 3581(E)](https://egazette.gov.in/WriteReadData/2026/274104.pdf#page=2) · [EDLI Scheme 2026, paras 5–8](https://egazette.gov.in/WriteReadData/2026/273942.pdf#page=13) · [S.O. 5109(E)](https://egazette.gov.in/WriteReadData/2026/276299.pdf#page=2)
- **Monthly provident fund return.** Use the electronic challan-cum-return Form VII under paragraph 24 of the 2026 scheme as corrected. Remit ordinary contributions electronically within 15 days of month end under paragraph 28 and retain the accepted return and payment receipt. Confirm any different assigned route or extension. [EPF Scheme, paras 24 and 28](https://egazette.gov.in/WriteReadData/2026/273957.pdf#page=79) · [G.S.R. 703(E) corrigendum](https://egazette.gov.in/WriteReadData/2026/275186.pdf#page=2)
- **Insurance records.** Under paragraph 9 of the 2026 EDLI scheme as corrected, report the specified new members and departures on the designated portal within 15 days of month end. Confirm the original commencement return, current assigned workflow and exempt-provider records where relevant. [EDLI Scheme, para 9](https://egazette.gov.in/WriteReadData/2026/273942.pdf#page=14) · [G.S.R. 705(E) corrigendum](https://egazette.gov.in/WriteReadData/2026/275188.pdf#page=2)

## Chapter IV employees' state insurance

- **Employee coverage.** The ordinary ESI wage ceiling remains INR 21,000 per month under the Labour Ministry's clarification. A worker whose wages cross the ceiling during the contribution period remains covered through the end of that period under the applicable rule. Verify benefits, establishment, worker and any distinct disability or other exception before applying the test. [Labour Ministry questions 97, 111 and 124](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf#page=23)
- **ESI contribution rates.** Under the 2026 rules, apply 3.25% employer and 0.75% employee to the applicable ESI wages and round each up as required by rule 19. Hold any employee-share exemption, correction, extension or different wage calculation for the actual facts. [Social Security (Central) Rules 2026, r 19](https://www.labour.gov.in/static/uploads/2026/05/49aa9b62c2125499c37399b90e969d67.pdf#page=159)
- **Insurance return and remittance.** Apply the final ESIC General Regulations published on 21 November 2026. Ordinarily file Form 2 electronically within 15 days of month end and remit contributions within 15 days of the end of the calendar month in which they fall due. Check the contribution-period and closure provisions and acceptances separately. [ESIC General Regulations 2026, regs 16, 18–19](https://egazette.gov.in/WriteReadData/2026/278125.pdf#page=131)

## Worked amounts for covered wages in December 2026

Assume a covered employee in an ordinary establishment has eligible Chapter III monthly wages of INR 24,000, qualifies for EPF, EPS and EDLI on that wage, and has no adjustment or exception. Apply the ordinary 12% EPF amounts, the 8⅓% EPS allocation and the 0.5% employer EDLI contribution. This example excludes any separately billed fees or insurance terms. [S.O. 3582(E)](https://egazette.gov.in/WriteReadData/2026/274112.pdf#page=2) · [S.O. 3580(E)](https://egazette.gov.in/WriteReadData/2026/274111.pdf#page=2) · [S.O. 3581(E)](https://egazette.gov.in/WriteReadData/2026/274104.pdf#page=2)

| Chapter III allocation | INR |
| --- | ---: |
| Employee deposited to EPF | 2,880 |
| Employer statutory 12% total before pension allocation | 2,880 |
| Employer part allocated to pension | 2,000 |
| Employer remainder deposited to EPF | 880 |
| Separate employer insurance contribution | 120 |

For a separate ordinary ESI case, assume covered wages of INR 20,000 with no relief or contribution rounding difference. The employer amount is INR 650 and the employee amount is INR 150. Reconcile both amounts to the actual portal records. [Social Security (Central) Rules 2026, r 19](https://www.labour.gov.in/static/uploads/2026/05/49aa9b62c2125499c37399b90e969d67.pdf#page=159)

## Evidence and exceptions

Reconcile employee and employer identifiers, applicable scheme and contribution period, wage calculations, accepted statutory returns and bank payments against the payroll and ledger. Obtain the separately billed administration and inspection charges and insurance records. Confirm eligible member history, contractor allocation and outstanding liability. Retain the September transition, exemption, disability, higher pension, international worker and arrears or damages cases for evidence and practitioner review.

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
