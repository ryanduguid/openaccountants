---
name: mw-corporate-income-tax
description: "Malawi corporate income tax for 2026 covering 30% and 40% (> MWK 5B) CIT rates, 0.5% Minimum Alternative Tax, CPI-indexed capital gains, dividend/interest/royalty withholding, provisional tax and transfer pricing compliance. Pending local accountant review."
jurisdiction: MW
category: international
tax_year: 2026
tax_year_notes: "Malawi's fiscal year runs 1 April to 31 March; reflects May 2025 branch-surcharge repeal, 30 December 2025 CIT/MAT/share-gain amendments, and FY 2026/27 transfer-pricing and withholding updates."
version: 1.4
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malawi corporate income tax

## Corporate income tax rates and Minimum Alternative Tax

- **Standard company rate** — **30%** on taxable income up to **MWK 5 billion** and **40%** on taxable income in excess of **MWK 5 billion** per MRA's 30 December 2025 and March 2026 public notices. *Act No. 14 of 2025* (published 23 May 2025) deleted the former 5% surcharge for companies not incorporated in Malawi, aligning branch/PE rates to 30%. *Act No. 36 of 2025* lowered the Eleventh Schedule threshold from MWK 10 billion to MWK 5 billion effective 30 December 2025 (initially referencing the paragraph `(c)(ii)` surcharge text before MRA applied the 40% excess bracket across companies and the 2026 amendment extended the general company surcharge). [Act No. 14 of 2025, s 3][act14] · [Act No. 36 of 2025, s 6][act36] · [MRA 30 December notice][mra30] · [MRA March 2026 notice][mra-mar26]
- **Minimum Alternative Tax (MAT)** — Under *Act No. 36 of 2025* (effective **30 December 2025**), a company with total annual turnover above **MWK 5 billion** that has been engaged in business for at least **3 years of assessment** compares its regular corporate income tax (after any MAT credit) against **0.5% of total turnover** and pays the higher amount. Total turnover includes exempt amounts and excludes payments subject to final withholding. Excess MAT over regular CIT creates a non-refundable tax credit usable for up to **6 subsequent years of assessment** (`s 66B`). [Act No. 36 of 2025, ss 3–4 and 6][act36] · [MRA March 2026 notice][mra-mar26]
- **Tax base and losses** — Taxable income equals gross Malawi-source income less allowable deductions and capital allowances (`ss 28, 33`); general business losses carry forward up to **6 years** under section 42 (10 years for mining). Companies in gazetted priority industries qualify for **0%** CIT for up to **10 years**, and mining companies face a **10%** resource rent tax on after-tax profits if their rate of return exceeds 20%. [Taxation Act, ss 11, 27–28, 33, 42 and Eleventh Schedule][act] · [MRA Tax Incentives Handbook][incentives]
- **Capital gains and CPI indexation** — Capital gains are included in taxable income and taxed at the applicable corporate rate (`30%`/`40%`). Under section 2, the cost basis of non-depreciable capital assets is indexed using National Statistical Office CPI (`CPI_disposal / CPI_acquisition`), and 100% of the resulting gain is taxable (capital losses offset capital gains). Effective **30 December 2025**, *Act No. 36 of 2025* repealed the 12-month holding exemption for listed shares (`First Schedule para (hb)`). [MRA CPI notice, 17 Nov 2026][cpi] · [Act No. 36 of 2025, s 5][act36]

**Example (MAT vs regular CIT).** A manufacturing company operating for 5 years has MWK 8,000,000,000 in annual turnover and MWK 100,000,000 in taxable income. Regular CIT is `100,000,000 x 30% = 30,000,000` (MWK 30,000,000). MAT is `8,000,000,000 x 0.5% = 40,000,000` (MWK 40,000,000). Because MAT is higher, the company pays **MWK 40,000,000** and carries forward a non-refundable MAT credit of **MWK 10,000,000** (`40,000,000 - 30,000,000 = 10,000,000`) for up to 6 subsequent years of assessment.

## Withholding taxes

- **Dividend withholding** — Section 70A requires a Malawi-incorporated company to withhold **10% final tax** on any dividend distribution and remit it **within 14 days from the date of distribution** (subject to the inter-company holding/subsidiary carve-out where previously taxed). For non-resident shareholders, confirm the interaction of section 70A with section 76A (15% general non-resident charge) and any applicable double tax treaty before distributing. [Taxation Act, ss 70A and 76A][act] · [Act No. 15 of 2021, schedule][act15]
- **Interest and royalties** — Fourteenth Schedule resident withholding is **20%** on gross royalties (creditable under `s 104A`) and **20%** on gross interest (excluding interest paid to exempt persons, interest subject to `s 76A`, and interest paid to licensed banks). Non-resident interest and royalties not attributable to a Malawi permanent establishment are subject to **15% final tax** under section 76A(1). Confirm post-2014 statutory treatment of bank interest as a final tax for individuals. [Taxation Act, ss 76A, 102A, 104A and Fourteenth Schedule][act] · [MRA WHT brochure][wht-brochure]
- **Other domestic WHT and remittance deadline** — Fourteenth Schedule deductions (including `20%` fees, services, commissions and rent; `10%` carriage/haulage and building/construction contractors under `Act No. 17 of 2023`; `3%` supplies/farm produce; `1%` farmers' clubs final) must be remitted **within 14 days from the end of the month during which the deduction was made**. Effective **30 December 2025**, all betting, gambling and lottery winnings carry a **15% final WHT** without tax-free thresholds. [Act No. 17 of 2023, s 12][act17] · [Act No. 36 of 2025, s 7][act36] · [MRA WHT brochure][wht-brochure]
- **Non-resident payments** — Section 76A(1) imposes a **15% final tax** on gross Malawi-source income payable to a non-resident not having a Malawi permanent establishment, deductible on accrual, payment, remittance or credit and payable **forthwith**. (Note: secondary summaries report a reduced 10% non-resident WHT for mining projects, whose post-2014 amending statutory text remains unverified here.) [Taxation Act, s 76A][act]

## Provisional tax, returns and transfer pricing

- **Provisional (quarterly) tax** — Under section 84A and *Tax Administration Act, 2021* section 86, companies pay provisional tax (`Form PTF1`) in quarterly instalments **within 25 days after the end of each quarter**, totalling **at least 90%** of actual tax liability for the year of assessment. [Taxation Act, s 84A][act] · [Tax Administration Act, s 86][taa]
- **Corporate return and balance payment** — *Act No. 15 of 2021* deleted the former `s 84` 180-day return subsections upon commencement of the *Tax Administration Act, 2021* (`ss 40 and 42`, effective 1 April 2025). Registered taxpayers file `ITF12` electronically via Msonkho Online; MRA operational guidance continues to reference **180 days** (6 months) from the company's accounting year-end. [Act No. 15 of 2021, schedule][act15] · [Tax Administration Act, ss 40 and 42][taa]
- **Transfer pricing (from 14 April 2026)** — *Act No. 6 of 2026* amended the *Tax Administration Act, 2021* so taxpayers under transfer pricing audit must retain all relevant records until written notice of audit completion (`s 39(3)(e)`) and raised the first-month penalty for failing to comply with a transfer pricing documentation notice to **40,000 currency points** (`s 91`; 1 currency point = MWK 1,000). [Act No. 6 of 2026, ss 3 and 5][act6] · [Tax Administration Act, Schedule][taa]

[act]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/06b35bf5-faa2-4fa1-81f7-af650cce4dff/content
[act15]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/e43a8644-e1e1-46d8-82d7-7e80afd5fd50/content
[act17]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/72477a6a-7348-4dd8-8a05-a7ea265a5e00/content
[act14]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/fb807c0f-1335-442a-a1ce-9d6644186525/content
[act36]: https://www.mra.mw/admin/storage/download_files/1767960355_Taxation%20%28Amendment%29%20ACT.pdf
[act6]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/21540b28-6bfd-45b5-a910-b80f13db59b4/content
[taa]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/42eb322b-f2a9-48b9-baaf-01c2ade040f5/content
[mra30]: https://www.mra.mw/admin/storage/download_files/1767182853_NEW%20TAX%20MEASURES.pdf
[mra-mar26]: https://www.mra.mw/admin/storage/download_files/1774423425_NEW%20TAX%20MEASURES%20UNDER%20AMENDED%20TAXATION%20AND%20VALUE%20ADDED%20TAX%20LAWS%20%20March%202026.pdf
[cpi]: https://www.mra.mw/admin/storage/download_files/1794914665_USE%20OF%20CONSUMER%20PRICE%20INDICES%20%28CPIs%29%20FOR%20ADJUSTING%20BASIS%20OF%20A%20CAPITAL%20ASSET%20UNDER%20SECTION%202%20OF%20THE%20TAXATION%20ACT%20-%2017%20nov%202026.pdf
[wht-brochure]: https://www.mra.mw/admin/storage/downloads/WITHHOLDING_TAX_Tri-Fold_2020_2021.pdf
[incentives]: https://www.mra.mw/admin/storage/download_files/1791539973_Malawi%20Tax%20Incentives%20Handbook%20Official..pdf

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
