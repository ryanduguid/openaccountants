---
name: mw-income-tax
description: "Malawi personal income tax (PAYE, non-PAYE individual tax and residential rental income tax) for 2026, covering 30 December 2025 bands, prior 2024/25 scale, residence, pension deduction and FBT. Pending local accountant review."
jurisdiction: MW
category: international
tax_year: 2026
tax_year_notes: "Malawi's fiscal year runs 1 April to 31 March; reflects PAYE and personal income tax reforms effective 30 December 2025 alongside the 19 April 2024 – 29 December 2025 PAYE scale and 14 April 2026 residential rental tax."
version: 1.2
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malawi personal income tax

Malawi levies income tax on a source basis under the *Taxation Act* (Cap. 41:01), covering income from a source within or deemed to be within Malawi. Amounts below are in Malawi kwacha (MWK). [Taxation Act, ss 11 and 27][act]

## Residence and non-resident individuals

- **183-day individual residence test** — Under section 2, a "person resident in Malawi" includes any individual present in Malawi for an aggregate of 183 days or more in any 12-month period commencing or ending in the year of assessment (consolidated editions also state in the year of assessment). [Taxation Act, s 2][act]
- **Non-resident individual rate** — Income payable to a non-resident from a Malawi source that is not attributable to a permanent establishment in Malawi is subject to a **15% final non-resident tax** on the gross amount under section 76A(1). Deemed income includes Malawi-source income not restricted to physical presence. Confirm with the MRA whether non-resident employment without a Malawi permanent establishment is settled via PAYE or section 76A withholding. [Taxation Act, s 76A][act] · [Act No. 17 of 2023, s 2][act17]

## Employment income (PAYE) bands — effective 30 December 2025

The *Taxation (Amendment) (No. 2) Act, 2025* (published **30 December 2025**) replaced Appendix Table B of the Eleventh Schedule, removing the 25% band and introducing a 40% top rate effective **30 December 2025** (note MRA's 31 December 2025 notice printed `31st December 2025`, while MRA's 30 December 2025 and March 2026 notices state **30th December 2025**). [Act No. 36 of 2025, s 6][act36] · [MRA 30 December notice][mra30] · [MRA March 2026 notice][mra-mar26]

| Monthly taxable pay | Annual taxable income | PAYE rate |
| --- | --- | ---: |
| First MWK 170,000 | First MWK 2,040,000 | 0% |
| Next MWK 1,400,000 (MWK 170,001–1,570,000) | Next MWK 16,800,000 | 30% |
| Next MWK 8,430,000 (MWK 1,570,001–10,000,000) | Next MWK 101,160,000 | 35% |
| Excess over MWK 10,000,000 | Excess over MWK 120,000,000 | 40% |

**Example (monthly PAYE from 30 December 2025).** An employee earns MWK 2,000,000 gross monthly pay (all pensionable) and contributes 5% (MWK 100,000) to a pension fund, leaving MWK 1,900,000 taxable pay (`2,000,000 - 100,000 = 1,900,000`). Tax is `0%` on the first MWK 170,000 (`0`), `30%` on the next MWK 1,400,000 (`1,400,000 x 30% = 420,000`), and `35%` on the remaining MWK 330,000 (`330,000 x 35% = 115,500`), giving total monthly PAYE of **MWK 535,500** (`420,000 + 115,500 = 535,500`).

## Prior PAYE bands — 19 April 2024 to 29 December 2025

For pay periods from **19 April 2024** to **29 December 2025**, the Eleventh Schedule applied the following monthly brackets per MRA's 2024–2025 PAYE brochure. [MRA PAYE brochure 2024–2025][paye24]

| Monthly taxable pay (19 Apr 2024 – 29 Dec 2025) | Annual equivalent | PAYE rate |
| --- | --- | ---: |
| First MWK 150,000 | First MWK 1,800,000 | 0% |
| Next MWK 350,000 (MWK 150,001–500,000) | Next MWK 4,200,000 | 25% |
| Next MWK 2,050,000 (MWK 500,001–2,550,000) | Next MWK 24,600,000 | 30% |
| Excess over MWK 2,550,000 | Excess over MWK 30,600,000 | 35% |

## Non-PAYE individual income and residential rental tax

- **Non-employment personal income tax (from 30 December 2025)** — Under Table A of the amended Eleventh Schedule, taxable income other than employment income (e.g. sole-trader business profits) is taxed at **0%** on the first MWK 2,040,000 per year and **30%** on the excess over MWK 2,040,000. [Act No. 36 of 2025, s 6][act36] · [MRA March 2026 notice][mra-mar26]
- **Residential rental income tax (from 14 April 2026)** — Individuals earning residential rental income pay a **15% final tax** on gross rental income, declared quarterly (by the 20th day following each quarter per MRA's FY 2026/27 announcement) with credits only for withholding or provisional tax and no deductions. [MRA quarterly residential rental return][rental-form]

## Deductions, fringe benefits and filing

- **Employee pension deduction** — Ordinary employee contributions to an approved pension fund (minimum 5% of pensionable emoluments; see `mw-payroll-social`) are deductible under section 37 and the Fifth Schedule before computing PAYE. [Taxation Act, s 37][act] · [Act No. 17 of 2023, s 4][act17]
- **Fringe benefits tax (FBT)** — Employers (other than the Government) are liable for **30% FBT** on the taxable value of employee fringe benefits, remitted quarterly within **14 days** after each quarter-end (for example, Q1 April–June 2026 due 14 July 2026). Employees are not taxed personally on benefits subject to employer FBT. [Taxation Act, ss 94A–94D and Eleventh Schedule (e)][act] · [MRA FBT Q1 2026 notice][fbt-q1]
- **Capital gains indexation and listed shares** — For non-depreciable capital assets, cost basis is adjusted using National Statistical Office CPI (`CPI_disposal / CPI_acquisition`) under section 2, and 100% of the net gain is taxable (capital losses offset capital gains). Effective **30 December 2025**, *Act No. 36 of 2025* repealed the 12-month holding exemption for listed shares. [MRA CPI notice, 17 Nov 2026][cpi] · [Act No. 36 of 2025, s 5][act36]
- **Individual returns and provisional tax** — *Act No. 15 of 2021* deleted the old section 84 filing subsections and the proviso to section 104 (leaving the PAYE-only non-assessment rule in section 104 in force) on commencement of the *Tax Administration Act, 2021* (`ss 40 and 42`). Self-employed individuals and individuals with non-PAYE income file `ITF1` electronically via Msonkho Online (MRA operational guidance cites 180 days from accounting year-end) and pay quarterly provisional tax within **25 days** after each quarter totalling at least **90%** of actual annual tax unless exempt under section 84B. [Act No. 15 of 2021, schedule][act15] · [Tax Administration Act, ss 40, 42 and 86][taa] · [Taxation Act, ss 84A–84B and 104][act]

[act]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/06b35bf5-faa2-4fa1-81f7-af650cce4dff/content
[act15]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/e43a8644-e1e1-46d8-82d7-7e80afd5fd50/content
[act17]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/72477a6a-7348-4dd8-8a05-a7ea265a5e00/content
[act36]: https://www.mra.mw/admin/storage/download_files/1767960355_Taxation%20%28Amendment%29%20ACT.pdf
[taa]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/42eb322b-f2a9-48b9-baaf-01c2ade040f5/content
[mra30]: https://www.mra.mw/admin/storage/download_files/1767182853_NEW%20TAX%20MEASURES.pdf
[mra-mar26]: https://www.mra.mw/admin/storage/download_files/1774423425_NEW%20TAX%20MEASURES%20UNDER%20AMENDED%20TAXATION%20AND%20VALUE%20ADDED%20TAX%20LAWS%20%20March%202026.pdf
[paye24]: https://web.archive.org/web/20240528011103id_/https://www.mra.mw/assets/upload/downloads/PAYE_Brochure_English_April_2024-March_2025.pdf
[fbt-q1]: https://www.mra.mw/admin/storage/download_files/1783499857_APPLICABLE%20COMMERCIAL%20RATE%20FOR%20FRINGE%20BENEFIT%20TAX%20ON%20EMPLOYER%20PROVIDED%20CONCESSIONAL%20LOANS%20FOR%20THE%20FIRST%20QUARTER%20%28APRIL%20TO%20JUNE%202026%29.pdf
[cpi]: https://www.mra.mw/admin/storage/download_files/1794914665_USE%20OF%20CONSUMER%20PRICE%20INDICES%20%28CPIs%29%20FOR%20ADJUSTING%20BASIS%20OF%20A%20CAPITAL%20ASSET%20UNDER%20SECTION%202%20OF%20THE%20TAXATION%20ACT%20-%2017%20nov%202026.pdf
[rental-form]: https://www.mra.mw/admin/storage/download_files/1791451211_QUARTERLY%20RENTAL%20INCOME%20TAX%20RETURN%20FOR%20RESIDENTIAL%20PROPERTIES%20%281%29%20%281%29.pdf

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
