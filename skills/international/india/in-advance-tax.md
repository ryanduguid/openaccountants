---
name: in-advance-tax
description: "India advance tax for individuals and self-employed persons under the Income-tax Act, 2025 from tax year 2026–27 and the earlier Act for historical periods. Covers advance tax, instalments, source tax, section 424, section 425, Challan ITNS 280N, Challan 280 and payment evidence."
version: 2.1
jurisdiction: IN
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: Mayur Deokar
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# India advance tax for individuals

Use this guide to estimate and pay ordinary Indian advance tax and to reconcile the payments on the income tax return. Use `in-income-tax` for the annual tax computation and `income-tax-workflow-base` for the evidence workflow.

Mayur Deokar reviewed rates and thresholds on 2026-06-06. That credit covers the earlier reviewed figures. The 2025 Act, current forms and revised guidance await practitioner review.

| Field | Status |
| --- | --- |
| Contributor | Open Accountants community |
| Validated By | Pending -- requires sign-off by Indian CA (Chartered Accountant) |
| Validation Date | Verified by Mayur Deokar (615638) on 2026-06-06 |

## Liability and payment dates

- **Choose the applicable Act.** The Income-tax Act, 2025 applies from 1 April 2026. Select Tax Year 2026–27 for the period ending 31 March 2027. For financial year 2025–26, use Assessment Year 2026–27 and the earlier Act, including the earlier advance tax and interest provisions. Verify the selected period before generating a challan. [Income-tax Act, 2025 as amended, s 1](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) · [Income Tax Department, transition and FAQs](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/general-questions-0)
- **Threshold and exception.** For TY 2026–27, the ordinary advance tax threshold is INR 10,000 or more of tax calculated under section 405. A resident individual aged at least 60 at any time in the tax year is exempt from advance tax under section 403(3) where there is no income chargeable under the head 'Profits and gains of business or profession'. Check residence, date of birth and each income source before applying the exception. [Income-tax Act, 2025, ss 403–405](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=509)
- **Estimate and source-tax credits.** For TY 2026–27, use the tax on current estimated income for the taxpayer's actual regime. Under section 405, calculate which deductible or collectible source tax meets the statutory income, deduction or collection conditions. Reconcile actual payment or credit and tax evidence. Section 406(2) permits revising the remaining instalments when the estimate changes. [Income-tax Act, 2025, ss 405–406](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=510)
- **Ordinary schedule.** For TY 2026–27, pay at least 15% cumulatively by 15 June 2026, 45% by 15 September 2026, 75% by 15 December 2026 and 100% by 15 March 2027. At each instalment deduct prior advance tax actually paid from the required cumulative amount. [Income-tax Act, 2025, s 408(1)](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=512)
- **Presumptive schedule and late March payments.** For TY 2026–27, a qualifying person who declares under section 58(2) table serial 1 or 3 pays the full amount by 15 March 2027. Advance tax paid up to and including 31 March 2027 is counted as advance tax for that year. The 15 March due date still applies when assessing deferment. [Income-tax Act, 2025, ss 408(2)–(3) and 425](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=512)
- **Worked ordinary instalments.** Assume eligible source tax of INR 20,000 and current estimated tax of INR 100,000 for TY 2026–27. Advance tax is INR 80,000. The cumulative minimums are INR 12,000, INR 36,000, INR 60,000 and INR 80,000. If each instalment is timely and the estimate is constant, the separate payments are INR 12,000, INR 24,000, INR 24,000 and INR 20,000. A qualifying presumptive taxpayer on the same estimates would pay INR 80,000 by 15 March 2027. [Income-tax Act, 2025, ss 405 and 408](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=512)

## Notices, interest and payment records

- **Assessing Officer notice.** In TY 2026–27, check the actual section 407 order, Form 151 demand, dates and instalment. For an eligible lower estimate under section 407(8), rule 223 prescribes Form 152 as the intimation. Its departmental manual provides the electronic route. Keep the approved case evidence and revisit the higher estimate rule in section 407(9) if it applies. [Income-tax Rules, 2026, rr 222–223](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf#page=165) · [Income Tax Department, Form 152 manual](https://www.incometax.gov.in/iec/foportal/newformpage/forms/from152-um)
- **Default interest.** Under section 424 for TY 2026–27, ordinary default interest is 1% per month or part of a month where advance tax is unpaid or less than 90% of assessed tax. Apply the interest to the difference between assessed tax and advance tax paid, using the statutory period from 1 April 2027 and the actual payment, processing or assessment facts. Apply the separate pre-assessment payment rule in subsection (4). [Income-tax Act, 2025, s 424(1)–(4)](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=526)
- **Worked default interest.** Assume TY 2026–27 assessed tax under section 424 is INR 100,000 and advance tax is INR 80,000. This is below the INR 90,000 trigger. In the simplified case where the full INR 20,000 balance is paid on 31 May 2027 before processing or assessment and the eventual assessed amount agrees, 2 months at 1% produces INR 400 of section 424 interest. Reconcile interest already paid under section 266 separately. [Income-tax Act, 2025, s 424(1)–(4)](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=526)
- **Deferment and unusual receipts.** Section 425 of the 2025 Act governs TY 2026–27 instalment deferment separately. Its calculations refer to tax due on returned income. Check the statutory scope and the late-arising income conditions, including capital gains, first business or professional income and dividends, and evidence of payment by the relevant dates. Hold a final ordinary-instalment amount pending resolution of how subsections (2) and (3) apply in the case. [Income-tax Act, 2025, s 425](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=528)
- **Challan and evidence.** For TY 2026–27, use the 2025 Act option in e-Pay Tax, select ITNS 280N and the applicable taxpayer category and period. The ordinary advance-tax payment is minor head 100. Save the challan identifier and payment acknowledgement and match them to the taxpayer's records and the return before claiming the payment. Section 410 covers credit and section 266 the separate self-assessment tax. [Income Tax Department, challan generation manual](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/create-challan-pan-login-UM) · [Income-tax Act, 2025, ss 266 and 410](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=512)
- **Challan errors.** For TY 2026–27 the current portal manual gives 7 days from deposit to correct the selected year and 30 days for major or minor head on an eligible challan. Check actual status, whether there is a pending correction and the supported route. Obtain the jurisdictional Assessing Officer's direction for a further change where the portal guidance conflicts. [Income Tax Department, challan correction manual](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/challan-correction-request-UM) · [Income Tax Department, challan correction FAQs](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/challan-correction-request-faq)

## Evidence still required

Obtain the tax year, actual income and regime, source-tax credit and dates, residence and age, eligibility for the presumptive schedule, instalments, taxpayer notice, processing and assessment, current portal route and accepted payments and corrections. Retain the section 425 construction, unusual income, interest waiver, successor correction, actual form receipts and current practitioner review holds.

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
