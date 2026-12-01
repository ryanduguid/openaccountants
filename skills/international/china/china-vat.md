---
name: china-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for a China VAT (增值税 / VAT) return, handle Golden Tax System (金税系统) compliance, classify transactions for Chinese VAT purposes, or advise on VAT registration and filing in China. Trigger on phrases like "增值税", "VAT return China", "增值税申报", "增值税专用发票", "金税系统", "一般纳税人", "小规模纳税人", or any China VAT request. ALWAYS read this skill before touching any China VAT work.
version: 2.2
jurisdiction: CN
tax_year: 2026
last_updated: 2026-12-01
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# China VAT

Use this guide to prepare ordinary mainland China VAT working papers under the VAT Law and its implementing regulations, effective 1 January 2026. Confirm the taxpayer's status, tax period and return in the provincial Electronic Tax Bureau (电子税务局). Refer transition periods and specialist cases to a practitioner. [VAT Law, art 38](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [State Council Decree 826](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

## Section 1 — Quick reference

| Field | Value |
| --- | --- |
| Tax | 增值税 (VAT) |
| Currency | Calculate sales in CNY. For foreign-currency sales, use the central parity rate effective on the transaction date or the first day of that month. Retain the elected approach for 12 months. |
| Standard rate | 13% for ordinary taxable goods, electricity, processing, repair and replacement services and leases of tangible movable property, subject to the listed lower rates and other special treatment. |
| Reduced rate 9% | Includes listed agricultural goods, water and gas, transport, postal services, basic telecommunications, construction, immovable-property leases and sales, and transfers of land-use rights under the general method. |
| Reduced rate 6% | Applies to other taxable services and intangibles under the general method, subject to the higher rates and specified zero rating. Examples include ordinary domestic IT consulting and value-added telecommunications. |
| Zero rate | Exports of goods unless the State Council provides otherwise. Cross-border services and intangibles qualify only within the prescribed categories and conditions. |
| Simplified levy | Statutory rate 3%. Check the temporary 1% rule and the small-scale exemption in section 5. |
| Tax authority | State Taxation Administration (国家税务总局) |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a China-licensed 注册税务师 (CTA) or 注册会计师 (CPA) |
| Skill version | 2.2 |

The rates and CNY rule above apply from 1 January 2026 under VAT Law arts 10, 11 and 18 and Decree 826, art 17. Use the official descriptions to confirm the item or service. [VAT Law](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [MOF and STA Announcement 9 of 2026](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247431/content.html)

### VAT status

- The small-scale standard is annual taxable sales of up to CNY 5 million. Test cumulative taxable sales over a continuous operating period of up to 12 months or 4 quarters, including periods with zero sales. The registration announcement excludes occasional sales of intangibles and transfers of immovable property from this test. [VAT Law, art 9](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [STA Announcement 2 of 2026, para 3](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5246538/content.html)
- An ordinary entity or individual business must register for general-taxpayer status if it exceeds the standard. Natural persons are small-scale. A non-enterprise unit can elect small-scale treatment if it makes taxable transactions infrequently and its main activity falls outside VAT. A taxpayer within the standard can register for the general method if it keeps sound accounts and can provide accurate tax information. Decree 826 bars a return to small-scale status after general-taxpayer registration. [Decree 826, arts 7 and 36](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [STA Announcement 2 of 2026, paras 1–2](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5246538/content.html)
- For an ordinary threshold crossing, register within the following month's filing period. General status normally takes effect on day 1 of the period in which the taxpayer exceeded the standard. A crossing caused by a sales adjustment has a separate 10-business-day deadline. Verify the effective date and correct any affected small-scale returns under Announcement 2. [STA Announcement 2 of 2026, paras 5–7 and 11](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5246538/content.html)

### Filing deadlines and forms

| Assigned tax period | Ordinary deadline |
| --- | --- |
| Month or quarter | File and pay within 15 days after the period ends. Check the calendar for holiday adjustments and confirm any taxpayer-specific extension. |
| 10 or 15 days | Prepay within 5 days after the period ends. File and pay within 15 days from the first day of the following month. |
| Per transaction | Check the applicable transaction and payment route. |

For filings covered by the 15-day rule and due in December 2026, the STA calendar gives 15 December. Check the assigned period, local notice and portal before using a calendar date. Customs sets separate deadlines for VAT on imported goods. [VAT Law, arts 30–32](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [STA 2026 filing calendar](https://shanghai.chinatax.gov.cn/tax/zcfw/zcfgk/swzsgl/202512/t478680.html)

Article 43 permits quarterly periods for small-scale taxpayers and specified categories of general taxpayers. Use the period confirmed by the competent tax authority. [Decree 826, art 43](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

For ordinary non-pilot returns, STA Announcement 6 of 2026 retains the existing general-taxpayer, small-scale and prepayment forms and adjusts specified fields from 1 February 2026, subject to its exceptions. Use the applicable schedules to reconcile the main form. Confirm whether the tax authority has assigned a pilot form before using these line numbers. [STA Announcement 6 of 2026](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247507/content.html) · [Small-scale form](https://12366.chinatax.gov.cn/bzds/003/003.html)

| General-taxpayer main form line | Meaning |
| --- | --- |
| 1 | Sales taxed at applicable general-method rates |
| 11 | Output VAT |
| 12 | Input VAT |
| 13 | Prior-period retained credit |
| 14 | Input VAT transferred out |
| 19 | VAT due under the general method |
| 20 | Period-end retained input credit |

Use the general-taxpayer schedules and instructions for the actual return, including periods without sales. Designated taxpayers in local pilots use the version assigned by their authority. Shanghai introduced its pilot on 5 June 2026 and Guangdong outside Shenzhen introduced its pilot on 1 October 2026. [General-taxpayer form](https://12366.chinatax.gov.cn/bzds/009/009.html) · [Shanghai pilot](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/zzs/202606/t480523.html) · [Guangdong pilot](https://guangdong.chinatax.gov.cn/gdsw/ssfggds/2026-09/30/content_186f16bd364742a7a220b234c45ffedc.shtml)

For an ordinary non-pilot small-scale return above the threshold, enter eligible 1% sales in the main form's 3% taxable-sales line 1 at their tax-exclusive value. Divide a VAT-inclusive amount by 1.01. Report the 2% reduction on those net sales in line 16 and the relief schedule. Confirm the form and relief code in the actual portal. [STA small-scale form](https://12366.chinatax.gov.cn/bzds/003/003.html) · [Guangxi tax authority filing instructions, 19 October 2026](https://guangxi.chinatax.gov.cn/nsfw/nszx/rdwd/202610/t20261019_441386.html)

## Section 2 — Required inputs

Obtain the taxpayer category and assigned period, prior return, sales and purchase records, fapiao (发票) and other deduction documents. For cross-border items, obtain the contract, actual supplier and purchaser, delivery or consumption facts and any customs or withholding records relevant to the treatment.

Reconcile transactions to the ledger and underlying records. A bank statement can help find unmatched receipts and payments. Record missing evidence and leave the classification open until the facts and treatment are supported. Keep ordinary taxable, simplified, exempt, zero-rated and out-of-scope items distinct in the working paper.

For ordinary taxable sales the tax point is generally when the supplier receives the consideration or obtains evidence of the entitlement to collect it. An earlier invoice sets the tax point on its issue date. Verify advance payments, deemed transactions, prepayments and corrections separately. [VAT Law, art 28](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

## Section 3 — Transaction checks

| Bank or ledger clue | Evidence to obtain |
| --- | --- |
| Bank charges or deposit interest (手续费 / 存款利息) | Identify each service and distinguish charges from deposit interest. Check the actual invoice for any credit claim. |
| Card or payment-platform settlement | Match orders, returns, rebates, withheld fees and the amounts reported at settlement. Use the sales records to establish the taxable consideration. |
| Electricity, water, gas or telecom | Match the service, itemised charges and invoice. Check the prescribed rate for each supply and any rule for a combined transaction. |
| Freight, courier or travel | Establish whether the charge is transport, an ancillary service, or a trip used for private consumption. Check qualifying passenger documents where relevant. |
| Retail or catering | Check the invoice lines and what the business bought. Hold directly consumed catering from the input claim. |
| Software and other services | Confirm the invoicing entity, the service and the place of consumption. Review withholding if the supplier is outside mainland China. |
| Payroll, inter-account transfers, deposits and loan payments | Match payroll or transfers to the underlying records. For deposits and loan payments, separate any consideration or fees from amounts held or repaid. |

Employee services to an employer for wages or salary and receipt of deposit interest are outside VAT under article 6 from 1 January 2026. Confirm the relationship or the type of interest before using that rule. [VAT Law, art 6](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html)

For separate taxable transactions subject to different rates or levies, account for the sales separately. If the taxpayer fails to do so, apply the statutory higher-rate rule. For a single transaction with an identifiable principal and ancillary supplies, check the main-business rule and any specific exception before selecting a rate. [VAT Law, arts 12–13](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826, art 10](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

## Section 4 — Worked examples

These examples use fictional 2026 figures. The domestic general-method examples assume the stated classification and valid supporting records. Reconcile each figure to its supporting schedule before transferring it to the main form.

| Transaction | Result |
| --- | --- |
| Domestic taxable IT consulting, CNY 530,000 including VAT at 6% | Net sales CNY 500,000 and output VAT CNY 30,000. |
| Business computers, CNY 113,000 including VAT at 13%, eligible taxable use and a verified special VAT invoice | Net purchase CNY 100,000 and deductible input VAT CNY 13,000. |
| Domestic freight, CNY 10,900 including VAT at 9%, eligible taxable use and a verified special VAT invoice | Net expense CNY 10,000 and deductible input VAT CNY 900. |
| Ordinary domestic cloud service, CNY 10,600 including VAT at 6%, eligible taxable use and a verified special VAT invoice | Net expense CNY 10,000 and deductible input VAT CNY 600. |
| Wages paid to employees for services to their employer | Classify outside VAT and reconcile to payroll. |
| Ordinary small-scale business, CNY 120,000 in tax-exclusive monthly taxable sales fully eligible for 1% with no other relief | CNY 1,200 VAT on the whole amount. |

The calculations apply the rates, tax-exclusive sales and deduction rules in VAT Law arts 6, 10, 14, 16, 17 and 23 and the temporary levy in Announcement 10. [VAT Law](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [MOF and STA Announcement 10 of 2026](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html)

In the small-scale example, line 1 shows CNY 120,000, the VAT before the rate reduction is CNY 3,600 and the reduction is CNY 2,400 in line 16 and the relief schedule. The remaining VAT is CNY 1,200 before prepayments or other adjustments. [STA small-scale form](https://12366.chinatax.gov.cn/bzds/003/003.html) · [Guangxi tax authority filing instructions](https://guangxi.chinatax.gov.cn/nsfw/nszx/rdwd/202610/t20261019_441386.html)

## Section 5 — Input VAT and small-scale rules

### 5.1 General-method deductions

Use eligible input VAT from the prescribed deduction document. Depending on the transaction, this can be a special VAT invoice, a customs import VAT payment certificate, a tax payment certificate or a qualifying agricultural or other prescribed deduction document. Match the taxpayer and invoice, verify its status, confirm the prescribed use in the applicable service platform and trace the amount to the return. [VAT Law, art 16](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826, arts 11–12](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

Hold an ordinary invoice unless it qualifies as a prescribed deduction document. For example, a qualifying domestic rail electronic ticket can support an input claim under the rules effective 1 January 2026. Check the purchaser and passenger conditions and the allowed amount. [MOF and STA Announcement 13 of 2026](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247494/content.html)

STA Announcement 45 of 2019 removed the former certification, comparison and deduction deadlines from 1 March 2020 for its listed documents issued from 1 January 2017. Continue to confirm their use when filing. Paper and electronic VAT invoices have equal legal effect under article 34 from 1 January 2026. [STA Announcement 45 of 2019, para 1](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194904/content.html) · [VAT Law, art 34](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html)

The national fully digital invoice programme applies from 1 December 2024. For eligible fully digital invoices, use the tax platform to verify the invoice, confirm its deduction purpose and check any red-letter correction before retaining the file. [STA Announcement 11 of 2024](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

Exclude input VAT attributable to simplified or exempt items and input VAT on purchases used for collective welfare or personal consumption. Article 22 also excludes specified abnormal losses and directly consumed catering, residents' daily services and entertainment. Confirm the allocation and adjustment rules before claiming shared-cost VAT. [VAT Law, art 22](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

### 5.2 Small-scale VAT

- Under the simplified method, multiply tax-exclusive sales by the applicable levy rate. The statutory rate is 3%. There is no input deduction in the simplified-method calculation. [VAT Law, arts 11, 14, 17 and 22](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html)
- From 1 January 2026 to 31 December 2027 the thresholds are CNY 100,000 per month, CNY 300,000 per quarter or CNY 1,000 per transaction or day for taxpayers taxed per transaction. Combine multiple transactions on the same day for the daily test. The threshold exemption requires sales below the relevant amount. At the threshold, calculate VAT on the full taxable amount subject to any other relief. [VAT Law, art 23](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [MOF and STA Announcement 10 of 2026, part 1](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html)
- For that same period, the ordinary 3% levy is reduced to 1% for eligible small-scale transactions. The temporary rule excludes sales and leases of immovable property and transfers of land-use rights. Confirm applicable special rates separately for used assets and goods, vehicles and housing. [MOF and STA Announcement 10 of 2026, part 3(3)](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html)
- Issue a 1% VAT invoice when applying the 1% levy. An eligible small-scale taxpayer can give up the threshold exemption or the levy reduction for some or all transactions and issue a special VAT invoice, subject to the applicable conditions. Confirm any election and the correct sales and relief fields before filing. [STA Announcement 4 of 2026, paras 1 and 4](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247426/content.html)
- Natural persons generally apply the per-transaction test, with specific cases using total taxable sales for the month. Check which route applies and whether a domestic payer must withhold. [STA Announcement 4 of 2026, paras 2–3](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247426/content.html)

## Section 6 — Cross-border and specialist cases

- Verify that an exported service is in a prescribed zero-rated category and satisfies the conditions for that category. For example, qualifying software services supplied to an overseas entity must be consumed entirely abroad. Review the service, customer, consumption evidence and filing route before using zero rating. [VAT Law, arts 10 and 33](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826, art 9](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)
- For an overseas supplier's taxable transaction in mainland China, the purchaser generally withholds VAT. The law provides an exception when an authorised domestic agent files and pays under the applicable rules. Check the domestic-consumption test and any exception. For a deduction based on a tax payment certificate, obtain the certificate, written contract, proof of payment and the overseas supplier's statement or invoice. [VAT Law, arts 4, 15–16](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [Decree 826, arts 4 and 12](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [MOF and STA Announcement 13 of 2026, part 1(5)](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247494/content.html)
- Refer exporter refunds, complex exemptions and input allocation, property, construction, retroactive adjustments, special small-scale treatments and domestic-payer withholding for natural persons to a practitioner. Record which fact, instrument or actual portal instruction must be confirmed.

## Section 7 — Working paper and filing

1. Record the period, status, assigned form and filing deadline. Check whether the taxpayer has an official pilot assignment or specific notice.
2. Total net sales and VAT by actual rate, levy and treatment. Reconcile the output schedules to the ledger.
3. For the general method, total eligible input VAT from the documents, reconcile transfers out and validate any prior-period credit against the previous return. An excess of eligible input over output is subject to the carry-forward or refund rules. [VAT Law, arts 14 and 21](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [General-taxpayer form](https://12366.chinatax.gov.cn/bzds/009/009.html)
4. For an ordinary non-pilot small-scale taxpayer, reconcile taxable, exempt and reduced-levy sales in the assigned small-scale return. Check the thresholds and elections. A general taxpayer reports eligible simplified-method transactions on the assigned general-taxpayer return and schedules. The ordinary non-pilot general return uses line 5 for simplified-method sales and line 21 for the VAT calculated by that method. Confirm eligibility, any election and actual pilot form assignment. [MOF and STA Announcement 10 of 2026, Part III](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html) · [STA Announcement 6 of 2026](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247507/content.html) · [STA general-taxpayer return](https://12366.chinatax.gov.cn/bzds/009/009.html)
5. Check the schedules against the form, confirm filing and payment dates in the portal and retain the working papers and receipts.

For late tax payment or late remittance of withheld tax, article 32 applies a daily surcharge of 0.05% to overdue tax. Check the actual statutory due date, payment date and the authority's assessment. [Tax Collection Administration Law, art 32](https://shanxi.chinatax.gov.cn/zcfg/detail/sx-11400-3815-1698071) · [Implementing rules, art 75](https://12366.chinatax.gov.cn/bzds/116/116-5-2.html)

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2024 | Initial release |
| 2.0 | April 2026 | Pattern library and worked examples |
| 2.0 | 31 October 2026 | Small-scale threshold, exemption and temporary levy updated |
| 2.1 | 1 November 2026 | Electricity and telecom rates updated |
| 2.2 | 1 December 2026 | Corrected return lines and deadlines, credit evidence and bank reconciliation for the 2026 law |

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes. All outputs must be reviewed by a qualified professional (注册税务师 or 注册会计师) before filing.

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
