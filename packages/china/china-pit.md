---
name: china-pit
description: Use this skill whenever asked to prepare, review, or classify transactions for China Personal Income Tax (个人所得税 / IIT), annual comprehensive income settlement (汇算清缴), or advise on Chinese tax brackets and special deductions. Trigger on phrases like "个人所得税", "IIT China", "综合所得", "汇算清缴", "专项附加扣除", "China income tax", or any PRC personal tax request. ALWAYS read this skill before touching any China PIT work.
version: 1.1
jurisdiction: CN
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mainland China individual income tax

Use this guide for ordinary mainland China individual income tax (IIT) and the annual settlement of comprehensive income. Use `cn-iit` for the Mandarin workflow and check specialist cases with a Chinese practitioner.

## Quick reference

| Field | Value |
| --- | --- |
| Currency | CNY (yuan, 元) |
| Tax year | Calendar year, 1 January to 31 December |
| Tax authority | State Taxation Administration (国家税务总局) |
| Source credit | `cn/individual-income-tax-law` (PRC IIT Law full text) |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a Chinese CPA (注册会计师) or tax advisor |

## Residence and income

- **Residence.** Under the IIT Law in force from 1 January 2019, a person domiciled in mainland China or an undomiciled person who spends at least 183 days there in the calendar year is ordinarily taxed as a resident on worldwide income. A nonresident is taxed on mainland China-source income. Verify domicile, travel, source, applicable exemptions and any treaty. [IIT Law, art 1](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)
- **Undomiciled individuals.** Count days with a full 24 hours in mainland China. If the current year reaches 183 days, check each of the previous 6 years from 2019 onwards. If any preceding year had fewer than 183 days or a departure longer than 30 consecutive days, verify the exemption for current-year foreign-source income paid by a foreign entity or individual and the required reporting. [MOF and STA Announcement 34 of 2019](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5202334/content.html)
- **Resident comprehensive income.** Combine wages and salary, labour remuneration, authors' remuneration and royalties for the year. Include wages in full, 80% of gross labour remuneration and royalties and 70% of the 80% amount for authors' remuneration. Apply the CNY 60,000 annual basic deduction and verified other deductions and relief. [IIT Law, arts 2 and 6](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [STA Order 57, art 3](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202502/t475327.html)
- **Other income.** Calculate business income separately after allowable costs, expenses and losses. The statutory rate on interest, dividends, rental income, property transfers and incidental income is 20%, before applicable exemptions and special rules. For monthly rental receipts up to CNY 4,000, the ordinary expense deduction is CNY 800. Above that threshold, the deduction equals 20% of the month's receipts. For property transfers, deduct original cost and allowable expenses. Confirm the specific income and date before applying a concession. [IIT Law, arts 2, 3 and 6](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [IIT Implementing Regulations, art 14](https://jdjc.mof.gov.cn/fgzd/202202/t20220207_3786214.htm)
- **Nonresident computation.** Use the monthly equivalent individual scale for wages after the monthly CNY 5,000 deduction and calculate labour remuneration, authors' remuneration and royalties per payment. Hold mixed residence, change of status, multiple employers and treaty cases until the facts and filing route are verified. [IIT Law, arts 6 and 10–13](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [STA Announcement 61 of 2018, art 9](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194838/content.html)

## Comprehensive and business income scales

The annual resident comprehensive income scale has applied since 1 January 2019. Multiply taxable income by the applicable rate and subtract the quick deduction. The quick deductions are calculated from the statutory bands. [IIT Law, tax rate table 1](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)

| Annual taxable income in CNY | Rate | Quick deduction in CNY |
| --- | --- | --- |
| Up to 36,000 | 3% | 0 |
| Over 36,000 up to 144,000 | 10% | 2,520 |
| Over 144,000 up to 300,000 | 20% | 16,920 |
| Over 300,000 up to 420,000 | 25% | 31,920 |
| Over 420,000 up to 660,000 | 30% | 52,920 |
| Over 660,000 up to 960,000 | 35% | 85,920 |
| Over 960,000 | 45% | 181,920 |

The separate annual business income scale has applied since 1 January 2019. Verify whether the individual is an eligible sole business owner, investor in an individual proprietorship or natural-person partner. The quick deductions are calculated from the statutory bands. [IIT Law, tax rate table 2](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)

| Annual taxable business income in CNY | Rate | Quick deduction in CNY |
| --- | --- | --- |
| Up to 30,000 | 5% | 0 |
| Over 30,000 up to 90,000 | 10% | 1,500 |
| Over 90,000 up to 300,000 | 20% | 10,500 |
| Over 300,000 up to 500,000 | 30% | 40,500 |
| Over 500,000 | 35% | 65,500 |

## Withholding and deductions

- **Resident wages.** Under the ordinary cumulative method, subtract eligible cumulative deductions from taxable wages, apply the withholding scale and deduct any cumulative relief and amounts already withheld by that payer. The ordinary cumulative basic deduction is CNY 5,000 for each month employed by the payer in the year. Check exceptional withholding rules for new entrants, job changes and other special cases. [STA Announcement 61 of 2018, art 6 and prepayment table 1](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194838/content.html)
- **Resident non-wage withholding.** For each covered payment of labour remuneration, authors' remuneration or royalties, deduct CNY 800 in expenses from a payment up to CNY 4,000 or 20% if above CNY 4,000. Apply the labour withholding scale to labour remuneration. Apply a 20% withholding rate to royalties and to 70% of the post-expense amount for authors' remuneration. Recalculate the income amounts under the annual rules when settling. [STA Announcement 61 of 2018, art 8 and prepayment table 2](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194838/content.html) · [IIT Law, art 6](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)
- **Employee statutory deductions.** Verify actual qualifying basic pension, medical and unemployment contributions and housing provident fund amounts against payroll records and the applicable local base and limits. [IIT Law, art 6](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)
- **Additional deductions.** From 1 January 2023 the child education and under-3 childcare amounts are each CNY 2,000 per qualifying child per month. The elder support amount is CNY 3,000 per month, with a CNY 1,500 individual monthly cap for a non-only child. Verify eligibility, family allocation and the applicable months. [State Council Notice 13 of 2023](https://m.mof.gov.cn/czxw/202308/t20230831_3905100.htm)
- **Other family and personal deductions.** Verify education, qualifying out-of-pocket medical costs, mortgage or rent and other eligibility under the applicable measures. Apply the statutory restriction on claiming housing rent and mortgage interest in the same year and confirm who can claim. Confirm continuing employer deductions in December and keep the required records for 5 years after the statutory settlement window. [State Council Interim Measures, arts 8–21 and 25](https://12366.chinatax.gov.cn/bzds/067/067-4-5.html) · [STA Announcement 7 of 2022, arts 9 and 24](https://guangdong.chinatax.gov.cn/gdsw/fssw_gkwj/2022-03/31/content_178fb62abe284ef69af0c72a2ef40743.shtml)
- **Both comprehensive and business income.** From 26 February 2025, eligible basic, statutory, special additional and other qualifying deductions may be claimed in one of the two income categories. Reconcile the returns so these deductions are applied once. [STA Order 57, art 10](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202502/t475327.html)

## Annual settlement and filing

- **Ordinary filing period.** Resident comprehensive income settlement is ordinarily from 1 March to 30 June following the income year. The specific 2025 settlement window was 1 March to 30 June 2026. Confirm the administrative calendar for the return under review. [STA Order 57, art 5](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202502/t475327.html) · [STA Notice 1 of 2026](https://fgk.chinatax.gov.cn/zcfgk/c102424/c5247612/content.html)
- **Settlement decision.** Reconcile annual liability to amounts prepaid. Settle to claim a refund or pay any required additional tax. Where prepayment was lawful, matching amounts and a qualified refund the taxpayer chooses to forgo can fall outside mandatory settlement. Check omitted or incorrectly classified income, missing withholding agents and defective withholding. [STA Order 57, arts 6–7](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202502/t475327.html)
- **Small top-ups.** For covered comprehensive income from 1 January 2024 to 31 December 2027, a resident owing a top-up can generally skip settlement if annual comprehensive income is at most CNY 120,000 or the top-up is at most CNY 400. The exemption excludes cases in which the withholding agent failed to withhold as required. [MOF and STA Announcement 32 of 2023](https://www.mof.gov.cn/jrttts/202308/t20230828_3904464.htm)
- **Filing and refund.** Verify the return against payslips, withholding and other income evidence, any employer or representative authority and the competent tax office. Use the official IIT app or tax portal, assisted filing or an accepted route. Confirm a qualifying domestic bank account for a refund and retain submission and payment or refund records. [STA Order 57, arts 14–17 and 26](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202502/t475327.html) · [Natural Person Electronic Tax Bureau](https://etax.chinatax.gov.cn)
- **Business income filing.** The ordinary individual-business timeline is prepayment within 15 days after month or quarter end and final settlement by 31 March following the year. Obtain the books, applicable form and actual acceptance. [IIT Law, art 12](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)
- **Foreign income and credits.** For residents, verify source, payment, tax year, treaty and any exemption before filing. Under rules for 2019 and later, calculate qualifying paid foreign income tax against the country or region ceilings and keep proof. Eligible excess may carry forward for 5 tax years. The ordinary foreign income filing window is 1 March to 30 June of the following year. [MOF and STA Announcement 3 of 2020, arts 3, 6, 7 and 10](https://12366.chinatax.gov.cn/bzds/081/081-5-9.html)

## Worked resident example for 2025

Assume an employee resident in mainland China has CNY 360,000 of salary, CNY 54,000 in documented qualifying employee contributions, CNY 24,000 qualifying child education deduction, CNY 12,000 qualifying mortgage interest deduction and CNY 36,000 qualifying only-child elder support deduction. Assume no other income, relief, deductions or adjustments. Use the 2025 rules and confirm the actual family and contribution evidence before applying them. [IIT Law, art 6 and table 1](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [State Council Interim Measures](https://12366.chinatax.gov.cn/bzds/067/067-4-5.html) · [State Council Notice 13 of 2023](https://m.mof.gov.cn/czxw/202308/t20230831_3905100.htm)

| Calculation | CNY |
| --- | ---: |
| Annual salary | 360,000 |
| Annual basic deduction | 60,000 |
| Verified employee contributions assumed | 54,000 |
| Child education deduction | 24,000 |
| First-home mortgage interest deduction | 12,000 |
| Elder support deduction | 36,000 |
| Taxable comprehensive income | 174,000 |
| Annual IIT at 20% less CNY 16,920 | 17,880 |
| Prepaid IIT assumed | 18,500 |
| Calculated refund before acceptance | 620 |

## Case review

Get the actual residence and travel records, employer reports, receipts, income category, deductions, bank account and accepted filing before applying the result. Refer equity awards, digital assets, foreign assignments, treaty relief, rental concessions and other special cases for practitioner review. Confirm the 2026 income-year filing calendar when available.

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
