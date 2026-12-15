---
name: et-corporate-income-tax
description: "Ethiopia corporate income tax for 2026, covering Schedule C, minimum alternative tax and advances."
jurisdiction: ET
category: international
tax_year: 2026
version: 0.5
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Ethiopia Corporate Income Tax

This guide covers an ordinary Category A corporate body for 2026. Confirm the taxpayer's approved year-end, the authority responsible for filing and whether a specialist regime applies.

## Ordinary business tax

Apply **30%** to taxable Schedule C business income. Start with the financial statements and reconcile business income and deductions to the tax rules. A body is Category A independently of turnover. Residents are within the federal income-tax scope on worldwide income and non-residents on Ethiopian-source income. The exceptions for particular entities in art 19 and the treatment of permanent establishments, branches and exempt enterprises require separate analysis. [Federal Income Tax Proclamation 979/2016, arts 5–7 and 18–20][income]. [Income Tax Amendment 1395/2025, amended arts 3 and 19][amendment].

## Minimum alternative tax

For an ordinary taxpayer within amended art 23, compare Schedule C profit tax with **2.5%** of in-scope turnover. When ordinary tax is lower, reduce the minimum tax by ordinary business tax paid for that year. Aggregate in-scope turnover from all business activities, including activities with a loss. Article 23 excludes the Category B gross-revenue regime and sets special bases or exemptions for some taxpayers. Reconcile the advance and withholding credits under the regulations before determining the balance. [Proclamation 1395/2025, art 2(11) inserting art 23][amendment]. [Income Tax Amendment Regulation 597/2026, arts 57–61 of the regulations as amended][income-reg].

The excess minimum tax can be carried forward for up to 5 years if the taxpayer keeps books and the authority confirms the statutory conditions. In a later year, the credit is limited to the ordinary tax above that year's minimum tax. Keep separate working papers for turnover, profit tax, credits and any prior losses. Article 4(1) applies the minimum tax to income tax collected from 8 July 2025. Confirm the first assessment period and the effect of the transition on unpaid amounts. Regulation 597/2026 was published on 28 October 2026 and has its own transitional provisions. [Proclamation 1395/2025, arts 3, 4(1) and 23(5)][amendment]. [Regulation 597/2026, amended art 58 and amending arts 3–4][income-reg].

## Returns and payment

File the annual Category A declaration with the profit and loss statement and balance sheet within 4 months of the end of the tax year. Pay the balance with the declaration after applying advances. Normally each quarterly advance starts from 25% of the business income tax paid for the prior year. The statute measures the deadline in 30 working days from the end of the applicable quarter. Regulation 597/2026 prescribes schedules for particular accounting periods and permits a specific Ministry calendar. Confirm the taxpayer's schedule and any early-filing exception before using a date. A first-time Category A taxpayer pays the first year's annual income tax at its declaration deadline. [Proclamation 979/2016, original art 83(4)–(5)][income]. [Proclamation 1395/2025, amended art 89(2) and (5)][amendment]. [Regulation 597/2026, amended arts 85–88][income-reg].

From 7 August 2025, in-scope domestic withholding agents generally withhold 3% on covered payments for goods over ETB 20,000 per transaction or supply contract and for services over ETB 10,000 under one supply contract. For services, use the threshold in the governing Amharic text of amended art 97(1)(b). Verify the payer's status, the contract and the payee's TIN before applying withholding. [Proclamation 1395/2025, arts 2(36)–(37) and 4(2)][amendment]. [Federal Negarit Gazeta Establishment Proclamation 3/1995, art 2(4)][gazeta-rule].

For otherwise covered payments, ETB 20,000 for goods and ETB 10,000 for services are at the respective thresholds. An amount one santim above either threshold crosses it. An amount one santim below does not. [Proclamation 1395/2025, amended art 97(1)][amendment].

```oa-check
name: Ethiopia domestic withholding thresholds
tolerance: 0
inputs:
  goods_threshold: 20000
  services_threshold: 10000
  goods_below: 19999.99
  goods_at: 20000
  goods_above: 20000.01
  services_below: 9999.99
  services_at: 10000
  services_above: 10000.01
steps:
  goods_below_crosses: ceil(clamp(goods_below - goods_threshold, 0, 1))
  goods_at_crosses: ceil(clamp(goods_at - goods_threshold, 0, 1))
  goods_above_crosses: ceil(clamp(goods_above - goods_threshold, 0, 1))
  services_below_crosses: ceil(clamp(services_below - services_threshold, 0, 1))
  services_at_crosses: ceil(clamp(services_at - services_threshold, 0, 1))
  services_above_crosses: ceil(clamp(services_above - services_threshold, 0, 1))
expected:
  goods_below_crosses: 0
  goods_at_crosses: 0
  goods_above_crosses: 1
  services_below_crosses: 0
  services_at_crosses: 0
  services_above_crosses: 1
```

Keep dividend, interest, royalty, retained-profit, repatriated-profit and treaty analysis separate from the 30% ordinary computation. The 2025 amendment changes these charges and their commencement dates. Local filing procedures, sector rules, incentive eligibility and the application of assessments straddling a change remain for confirmation. [Proclamation 1395/2025, amended arts 52 and 56–58, 64–65 and art 4][amendment]. [Regulation 597/2026, amending arts 3–4][income-reg].

[income]: https://www.refworld.org/sites/default/files/2026-04/proclamation_979_2016.pdf
[amendment]: https://www.ffic.gov.et/Portals/0/1395-2017.pdf
[income-reg]: https://justice.gov.et/wp-content/uploads/2026/11/%E1%8B%B0%E1%8A%95%E1%89%A5-%E1%89%81%E1%8C%A5%E1%88%AD-597-2019.pdf
[gazeta-rule]: https://justice.gov.et/wp-content/uploads/2025/02/%E1%8A%A0%E1%8B%8B%E1%8C%85-%E1%89%81%E1%8C%A5%E1%88%AD-3-1987.pdf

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
