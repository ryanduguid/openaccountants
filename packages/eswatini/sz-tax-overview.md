---
name: sz-tax-overview
description: "Eswatini's tax system for the year ended 30 June 2026, including income source, taxpayer type, emalangeni and Revenue Service filing. Trigger on Eswatini income source, assessment period or tax administration. Pending local-accountant review."
jurisdiction: SZ
category: international
tax_year: 2026
last_updated: 2026-12-15
version: 1.4
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Eswatini tax system orientation

Load `workflow-base`. Identify the taxpayer, year of assessment, source of income and filing obligation. The Eswatini Revenue Service (ERS) administers ordinary income tax and VAT. Use the lilangeni (`SZL`, plural emalangeni), which the Central Bank of Eswatini maintains at **1:1** parity with the South African rand (`ZAR`) under the Common Monetary Area (the rand is also accepted as legal tender). Check the applicable conversion rules for amounts recorded in another currency. [ERS income tax guidance][ers-tax] · [Central Bank currency guidance][currency]

## Source, residence and permanent establishment

The ordinary income tax base uses income sourced or deemed sourced in Eswatini (`ss 7, 11`). Apply the source rules to the income type and transaction. Neither the consolidated Income Tax Order, 1975 nor the Income Tax (Amendment) Act, 2023 (Act No. 20 of 2023) contains a general statutory day-count residence test for individuals or a general corporate residence definition in section 2. The Order's `"company"` definition includes Eswatini-incorporated associations and foreign associations carrying on business or having an office or place of business in Eswatini. Specific provisions rely on `ordinarily resident` (`ss 11, 22(1)(a), 27, 32A–32D` and the Sixth Schedule), `place of effective management` (`s 22(1)(c)` for non-resident shareholders' tax), `registered, managed or controlled` (`s 28(c)` for non-resident interest), `managed and controlled or registered office` (`Fourth Schedule para 1(b)`) and `principal place of business` (`ss 59, 59A`). [Income Tax Order, ss 2, 7, 11, 22, 27–28, 32A–32D, 59–59A][income-order]

Section 2 (inserted by Act 20 of 2023 s 2) defines a **permanent establishment** as a fixed place of business through which an enterprise's business is wholly or partly carried on — including the furnishing of services or consultancy services in Eswatini exceeding **30 days in aggregate** in any 12-month period commencing or ending in the year of assessment — or a dependent agent who habitually concludes contracts, plays the principal role leading to their conclusion or regularly delivers stock in Eswatini. [Income Tax Amendment Act 20 of 2023, s 2][amendment]

Act No. 20 of 2023 was assented on 14 July 2023 and provides in `s 1(2)` for commencement by Minister's Gazette notice; whilst that Gazette Legal Notice number is not hosted online, ERS guidance and the 2024 and 2026-27 Budget Speeches confirm its measures took effect on **1 July 2024**. The `Finance (Amendment) Act, 2025` adjusted border toll/road user fees and excise alignment (3.39% on alcohol and tobacco) with no income tax or VAT rate increases for 2026-27. [ERS 2024 Order Changes][order-changes] · [2024 Budget Speech, para 142][budget-2024] · [2026-27 Budget Speech, paras 165–166][budget-2026]

## Taxpayer types and rates

Separate employment income, individual business income, company or trust income and the presumptive small-business regime. The ordinary personal schedule has a **33%** top marginal rate above `SZL 200,000` (after an `SZL 8,200` primary rebate giving an `SZL 41,000` effective threshold). The corporate income tax rate is **25%** (superseding the stale 27.5% still shown on the ERS rates webpage), trusts are taxed at **33%**, and qualifying small businesses (turnover below `SZL 500,000`, excluding professionals and investment income) pay presumptive tax of **0%** up to `SZL 50,000` and **1.75%** of total gross turnover above `SZL 50,000` (`< SZL 500,000`). The standard VAT rate is **15%** with a compulsory registration threshold of `SZL 900,000`. [Income Tax Amendment Act 20 of 2023, ss 5, 39–40][amendment] · [2026 ERS annual notice, sec 5][annual-notice] · [ERS rate table][individual-rates] · [ERS VAT guidance][vat] · [ERS VAT registration][vat-reg]

Use the companion guides for [individual income tax](sz-income-tax.md), [corporate income tax](sz-corporate-income-tax.md), [VAT](sz-vat-gst.md), [payroll and social contributions](sz-payroll-social.md) and [company formation](sz-company-formation.md) for the relevant computation.

## Assessment period and filing

The ordinary assessment year runs **1 July to 30 June** (`2026` covers 1 July 2025 to 30 June 2026), unless the Commissioner General approves a substituted financial year (`ss 2, 33ter`). [Income Tax Order, ss 2, 33][income-order] · [ERS income tax guidance][ers-tax]

For the year ended 30 June 2026, the ERS annual notice requires returns to be submitted via **TaxEase ONLY** (draft financial statements are accepted on the due date pending signed audited statements; payment is by EFT, Speed points at ERS Service Centres, MoMo Pay or bank deposits — **no cash**):

- **31 October 2026:** All non-individual entities, VAT-registered businesses, non-VAT registered businesses and presumptive tax regime taxpayers.
- **30 November 2026:** Listed individual segments — gross employment income (including fringe benefits) of `SZL 1,000,000` or above (`ss 1.1(l)` and `2(a)–(b)` say `E1,000,000.00 and above`, whilst the `s 4` deadline table says `above E1,000,000.00`; confirm the exact `SZL 1,000,000` boundary with ERS if no other trigger applies), employment plus other income, movable/immovable assets above `SZL 3 million`, and high-net-worth individuals and special groups.
- **Within 4 months after financial year-end:** All taxpayers using an approved alternative tax year.

[2026 ERS annual notice, secs 1–4, 6–7][annual-notice] · [2026 ERS Return FAQs][return-faq]

[income-order]: https://www.ers.org.sz/documents/IncomeTaxOrder1975.pdf
[amendment]: https://www.ers.org.sz/documents/IncomeTaxAmendmentAct2023.pdf
[order-changes]: https://ers.org.sz/whatsnew-file/1726738466004-Income_Tax_Order_Changes__2024.pdf
[budget-2024]: http://parliament.gov.sz/media/speeches/budget/2024.pdf
[budget-2026]: https://ers.org.sz/whatsnew-file/1772201986460-2026_27_FY_Budget_Speech_2026.pdf
[ers-tax]: https://www.ers.org.sz/IncomeTax/EstwaniIncomeTax
[currency]: https://www.centralbank.org.sz/currency1/
[annual-notice]: https://ers.org.sz/whatsnew-file/1791462650754-1784270658474_Notice_for_Filing_Income_tax_Returns_Public_Notice_Final_Aligned.pdf
[return-faq]: https://ers.org.sz/whatsnew-file/1790327377834-FAQ_Guide___Income_Tax_Returns_2026.pdf
[individual-rates]: https://www.ers.org.sz/IncomeTax/RatesandThres
[vat]: https://www.ers.org.sz/VAT/Eswatini
[vat-reg]: https://www.ers.org.sz/Registration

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
