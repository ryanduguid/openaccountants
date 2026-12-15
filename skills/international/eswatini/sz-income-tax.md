---
name: sz-income-tax
description: "Personal income tax for Eswatini (year ended 30 June 2026) — progressive bands, rebates, lump-sum rates, resident investment withholding, residence holds and TaxEase filing. Pending local-accountant review."
jurisdiction: SZ
category: international
tax_year: 2026
last_updated: 2026-12-15
version: 1.2
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Eswatini personal income tax

Amounts below are in emalangeni (`SZL`) for the standard year of assessment ended **30 June 2026** (1 July 2025 to 30 June 2026). Check `sz-tax-overview.md` for source rules and alternative financial years.

## Ordinary personal income tax bands and rebates

Individuals (other than companies or trusts) are taxed on Eswatini-source taxable income under the Third Schedule Part II scale (enacted by Act No. 20 of 2023 s 39, effective 1 July 2024):

| Taxable income (SZL) | Tax rate |
| --- | --- |
| 0 – 100,000 | 20% of taxable income |
| 100,001 – 150,000 | SZL 20,000 + 25% of excess over 100,000 |
| 150,001 – 200,000 | SZL 32,500 + 30% of excess over 150,000 |
| Above 200,000 | SZL 47,500 + 33% of excess over 200,000 |

Note on drafting: the printed table on page S30 of Act 20 of 2023 inserts `250 000` in the `Does Not Exceed` cell of the `> 200 000` row with no band above it; both the consolidated Order and the ERS rates table leave the upper bound open. [Income Tax Amendment Act 20 of 2023, s 39 (Third Sch Part II, p. S30)][amendment] · [ERS Rates and Thresholds][rates-thres]

- **Primary rebate (`SZL 8,200`) and tax-free threshold (`SZL 41,000`):** Natural persons receive an annual rebate of up to `SZL 8,200` (apportioned pro rata when the assessment period is under 12 months), creating an effective tax-free threshold of `SZL 41,000` at the 20% lowest rate. [Income Tax Amendment Act 20 of 2023, s 39 (Third Sch Part I para 1(b)(i))][amendment] · [ERS PAYE Quick Guide][ers-paye]
- **Senior citizen rebate (age 60+):** An additional `SZL 2,700` per year applies if the individual is over 60 years of age on the last day of the year of assessment, giving a combined rebate of `SZL 10,900` (`SZL 54,500` effective threshold at 20%). [Income Tax Amendment Act 20 of 2023, s 39 (Third Sch Part I para 1(b)(ii))][amendment] · [ERS 2026 PAYE Reconciliation Guide, p. 5][paye-recon]
- **Trusts and non-complying funds:** Taxed at a flat **33%** (`Third Sch Part I para 1(c)–(d)`). [Income Tax Amendment Act 20 of 2023, s 39][amendment]

**Example (ordinary PIT, under age 60):** On `SZL 250,000` of taxable income, gross tax is `47,500 + (50,000 * 33%) = 64,000`, and net tax after the `8,200` primary rebate is `64,000 - 8,200 = 55,800` (`SZL 55,800`).

## Redundancy and retirement lump sums

The first **SZL 60,000** of a qualifying lump sum payable on employer cessation of trade, general/class redundancy, retirement age or ill health is exempt (`s 12(1)(j)(iv)`). (Act 20 of 2023 p. S31 erroneously refers to `section 14(1)(l)(i)`, whereas `s 12(1)(j)(iv)` of the consolidated Order and ERS guidance govern the `SZL 60,000` exemption.) The taxable excess above `SZL 60,000` is charged under Third Schedule Part III without any primary or senior rebate (`s 8`, `Third Sch Part I para 1(g)`):

| Excess lump sum above SZL 60,000 (SZL) | Tax rate |
| --- | --- |
| 0 – 330,000 | 25% of excess lump sum |
| Above 330,000 | SZL 82,500 + 30% of excess over 330,000 |

Note that the ERS `RatesandThres` webpage still prints the superseded pre-2023 Part III table (`0–200,000: 25%`, `200,001–300,000: 30%`, `>300,000: 33%`); the enacted Third Schedule Part III in Act 20 of 2023 (p. S31) governs. [Income Tax Order, s 12(1)(j)(iv)][income-order] · [Income Tax Amendment Act 20 of 2023, s 39 (Third Sch Part I para 1(g) & Part III, p. S31)][amendment] · [ERS Retirement and Redundancy][ers-retire]

## Resident investment withholding and non-residents

- **Resident interest (`s 32C`):** **10%** final withholding tax applies to interest or society-share dividends paid to a person ordinarily resident in Eswatini (excluding companies and exempt institutions) by a financial institution, unit trust company, building society or mutual loan society. Ordinary savings account interest of natural persons is exempt (`s 12(1)(qq)`). [Income Tax Amendment Act 20 of 2023, ss 7(c)–(d), 13, 39][amendment] · [ERS 2024 Order Changes, p. 3][order-changes]
- **Resident dividends (`s 32D`):** **10%** withholding tax on dividends paid by a resident company to a person (other than a company) ordinarily resident or carrying on business in Eswatini (`Third Sch Part I para 1(e)`). [Income Tax Order, s 32D][income-order] · [Income Tax Amendment Act 20 of 2023, s 39][amendment]
- **Residence test hold (`s 2`):** Eswatini taxes on a source/deemed-source basis (`ss 7, 11`). Section 2 of the Order contains **no statutory day-count test** for individual tax residence; specific provisions use `ordinarily resident` (`ss 11, 22(1)(a), 27, 32A–32D`, Sixth Schedule) without defining that phrase in the statute. [Income Tax Order, ss 2, 7, 11][income-order]
- **Non-resident minimum tax:** Non-residents are taxed on Eswatini-source income at the Part II rates, but the rebate cannot reduce their total tax below **10%** of taxable income, or **3%** on any portion that consists of a pension (`Third Sch Part I para 2`). [Income Tax Amendment Act 20 of 2023, s 39 (Third Sch Part I para 2, p. S30)][amendment]

## PAYE and 2026 annual return filing

- **Monthly PAYE remittance:** Employers must withhold PAYE and remit it together with a monthly declaration return **within 7 days** after the end of the month in which remuneration was paid (`Second Sch para 14(2)`; late return penalty is `SZL 200` per day under `para 14(3A)`). [Income Tax Amendment Act 20 of 2023, s 38(d) (pp. S28–S29)][amendment] · [ERS PAYE Quick Guide][ers-paye]
- **2026 annual return filing (`TaxEase ONLY`):**
  - **31 October 2026:** Individuals carrying on a business (VAT-registered, non-VAT registered or presumptive tax regime with turnover below `SZL 500,000`).
  - **30 November 2026:** Listed individuals required to file under the 2026 ERS notice — including employees whose gross employment income (including fringe benefits) was **SZL 1,000,000** or above (lowered from `SZL 3 million` in 2025; note `ss 1.1(l)` and `2(a)–(b)` state `E1,000,000.00 and above`, whereas the `s 4` deadline table states `above E1,000,000.00`), employees with simultaneous employers or business/property/other income, company directors, independent professionals and individuals with movable/immovable assets above `SZL 3 million`.
  - **Exemption (`s 2`):** An employee in continuous or sequential employment whose only income was remuneration subject to the Final Deduction System (FDS) and below the `SZL 1,000,000` threshold (or whose only other income was a dividend subjected to final withholding tax) is not required to file an annual return.

[2026 ERS annual notice, paras 1.1, 2, 3.1, 4][annual-notice] · [2026 ERS Return FAQs][return-faq]

[income-order]: https://www.ers.org.sz/documents/IncomeTaxOrder1975.pdf
[amendment]: https://www.ers.org.sz/documents/IncomeTaxAmendmentAct2023.pdf
[order-changes]: https://ers.org.sz/whatsnew-file/1726738466004-Income_Tax_Order_Changes__2024.pdf
[rates-thres]: https://www.ers.org.sz/IncomeTax/RatesandThres
[ers-paye]: https://www.ers.org.sz/IncomeTax/Paye
[paye-recon]: https://ers.org.sz/whatsnew-file/1785760698450-PAYE_Recon_Step_by_Step_Guide_and_FAQs.pdf
[ers-retire]: https://www.ers.org.sz/IncomeTax/Retirement
[annual-notice]: https://ers.org.sz/whatsnew-file/1791462650754-1784270658474_Notice_for_Filing_Income_tax_Returns_Public_Notice_Final_Aligned.pdf
[return-faq]: https://ers.org.sz/whatsnew-file/1790327377834-FAQ_Guide___Income_Tax_Returns_2026.pdf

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
