---
name: taiwan-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for a Taiwan Business Tax (營業稅) return, handle uniform invoice (統一發票) compliance, or advise on VAT registration and filing in Taiwan. Trigger on phrases like "營業稅", "Taiwan business tax", "統一發票", "uniform invoice", "401 return", "403 return", "申報營業稅", or any Taiwan VAT/business tax request. ALWAYS read this skill before touching any Taiwan business tax work.
version: 2.2
jurisdiction: TW
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Taiwan VAT

## Rate, registration and assessment

| Field | Ordinary 2026 treatment |
| --- | --- |
| Standard rate | 5% on ordinary taxable sales subject to general calculation. [Ministry of Finance (MOF) business tax calculation](https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-saving-manual/national/business-tax/6opmkDW) |
| Zero rate | Check the specific category in art 7 and retain the required evidence. It covers exported goods and, subject to the provision, export-related services or services supplied in Taiwan and used abroad. [Business Tax Act, art 7](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080) |
| Exemption | Check the exact exemption and transaction in art 8. Track exempt turnover separately because it can affect input credit and the form. [Business Tax Act, arts 8 and 19](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080) |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a Taiwan-licensed 會計師 (CPA) |

Article 28 generally requires separate tax registration for the head office and branches with fixed business premises before operations begin. Article 29 lists specific exceptions. Check the registration record, sales channels and applicable exception with the National Taxation Bureau. [Business Tax Act, arts 28–30](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

From 1 January 2025 the assessed small-business taxable-sales thresholds under the MOF decree are NT$100,000 in average monthly sales for listed industries including trading, manufacturing and general food and beverage services, and NT$50,000 for listed industries including repair, accommodation and design. Identify the applicable category before using either amount. [MOF Decree No. 11304677940](https://law-out.mof.gov.tw/EngLawContent.aspx?id=20819&lan=E)

For an assessed small business in both groups, add each group's average monthly sales as a proportion of its own threshold. Tax applies when the total reaches 100%. Confirm the authority's assessment and whether it requires uniform invoices. [MOF Decree No. 11304677940](https://law-out.mof.gov.tw/EngLawContent.aspx?id=20819&lan=E) · [Business Tax Act, arts 13, 23 and 32](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

For an ordinary small business assessed under arts 13 and 23, use the authority's assessment at the applicable rate, ordinarily 1%, and its payment notice, generally issued every 3 months under art 40. Check special categories and any approved deduction under art 25 separately. [Business Tax Act, arts 13, 23, 25 and 40](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

## Invoices and bank reconciliation

Reconcile the sales ledger, approved uniform invoices (統一發票), credit notes, customs records and settlement account. Use bank movements to match collections and payments to the source records. Ask for the contract or invoice where the record does not establish the supply, exemption, rate or tax period.

Issue and retain the required uniform invoice unless an applicable exception allows a different document. When issuing electronic uniform invoices, transmit the prescribed details to the MOF E-Invoice Platform. [Business Tax Act, arts 32–32-1](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

From 1 January 2025 the MOF table gives 7 days for ordinary electronic invoice transmission if the buyer is a business and 2 days if the buyer is a non-business entity, counted from the day after issue. Check the separate timing and data fields for voids, returns, allowances and exceptions. [MOF Decree No. 11304654280 and its table](https://law-out.mof.gov.tw/EngLawContent.aspx?id=20714&lan=E)

Under general calculation, reconcile output tax to eligible input tax. Keep the documents prescribed by art 33, such as a qualifying uniform invoice showing the required information or other approved evidence. In customs cases match the import entry and eligible proof of business tax paid. [Business Tax Act, arts 14, 15, 33 and 41](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

Separate non-business purchases, entertainment, rewards to individual employees, own-use passenger cars and claims without prescribed records. Apply the art 19 restrictions and check any statutory exceptions. Split taxable and exempt use under the applicable mixed-use rules before claiming a credit. [Business Tax Act, art 19](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

## Return and payment

Under art 35, ordinary filers report every 2 months, including periods with no sales. Pay any business tax due before submitting the return and file within the first 15 days of the following period. Confirm any holiday or filing extension separately from the online service window. An art 7 zero-rated business may apply to file monthly. After approval it cannot apply to change the period within a year. [Business Tax Act, art 35](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080) · [MOF electronic filing guidance](https://www.tax.nat.gov.tw/alltax-faq.html?id=2)

Use Form 401 for an ordinary general-calculation business with only taxable or zero-rated sales. Use Form 403 if that business reports exempt or specially calculated sales as well. Use the separately assigned route where the authority assesses the tax. Confirm the active filing channel and period using the taxpayer's records. [MOF return forms 401, 403 and 404](https://www.etax.nat.gov.tw/etwmain/api/functions/etw212w/download/189b50a490600000c0cddfef1a752804/%E7%87%9F%E6%A5%AD%E4%BA%BA%E9%8A%B7%E5%94%AE%E9%A1%8D%E8%88%87%E7%A8%85%E9%A1%8D%E7%94%B3%E5%A0%B1%E6%9B%B8%E5%8F%8A%E8%AA%AA%E6%98%8E%E6%AC%84%28401%E3%80%81403%E5%8F%8A404%29A4%E6%A0%BC%E5%BC%8F.pdf#page=1) · [Business Tax Act, arts 23, 35 and 40](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

The official paper Form 401 identifies the following codes. Check the active electronic layout before entry. [Published Form 401, page 1](https://www.etax.nat.gov.tw/etwmain/api/functions/etw212w/download/189b50a490600000c0cddfef1a752804/%E7%87%9F%E6%A5%AD%E4%BA%BA%E9%8A%B7%E5%94%AE%E9%A1%8D%E8%88%87%E7%A8%85%E9%A1%8D%E7%94%B3%E5%A0%B1%E6%9B%B8%E5%8F%8A%E8%AA%AA%E6%98%8E%E6%AC%84%28401%E3%80%81403%E5%8F%8A404%29A4%E6%A0%BC%E5%BC%8F.pdf#page=1)

| Form 401 code | What to reconcile |
| --- | --- |
| 21, 22 and 23 | Taxable sales total, output tax and zero-rated sales total respectively, net of reported returns and allowances. |
| 45 and 47 | Credit-eligible input tax on purchases and expenses, and on fixed assets, respectively. |
| 101, 107 and 108 | Current-period output tax, current credit-eligible input tax and prior accumulated credit balance respectively. |
| 111 and 112 | Tax payable or credit balance reported on this return, as applicable. |
| 113, 114 and 115 | Refund cap, amount refundable and accumulated credit carried forward respectively. |
| 74 | Reportable remuneration paid for purchased foreign services. |

For a claimed refund, check whether the overpayment results from qualifying zero-rated sales, fixed assets, a qualifying cancellation of registration or another approved circumstance. Other overpayments generally carry forward. Reconcile any refund or credit with the authority before relying on it. [Business Tax Act, art 39](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080)

## Cross-border services

From 7 April 2025 the tax registration threshold for a foreign seller providing electronic services to individuals in Taiwan is annual relevant sales exceeding NT$600,000. Confirm the seller, Taiwan consumer location and seller's registration under art 28-1. A covered registration has its own filing and cloud-invoice procedures. [MOF Decree No. 11404515420](https://law-out.mof.gov.tw/EngLawContent.aspx?id=20732&lan=E) · [MOF cross-border guidance](https://www.etax.nat.gov.tw/etwmain/en/cbec-tax-area/business-tax/taxation-system-intro/q-and-a/OgevYEJ)

For foreign services bought from a supplier with no fixed place of business in Taiwan, check the purchaser's liability under art 36 and the period in which remuneration was paid. For a business using general calculation and using the purchased services exclusively for its taxable business, the art 36 exemption applies. The MOF still directs the purchaser to report the amount paid in field 74 within the first 15 days of the period after payment. [Business Tax Act, art 36](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=G0340080) · [MOF purchaser guidance, 10 July 2026](https://www.mof.gov.tw/eng/singlehtml/f48d641f159a4866b1d31c0916fbcc71?cntId=7868024563a940e3a26ccf0f9721d3c3)

Where the buyer both makes taxable and exempt supplies, reconcile its payment to field 74 and determine the tax due under the dual-status rules. For an organisation or institution in the MOF's stated art 36 case, complete Form 408 and pay within the first 15 days of the period after payment. Check the actual buyer and applicable method before selecting either route. [MOF purchaser guidance, 10 July 2026](https://www.mof.gov.tw/eng/singlehtml/f48d641f159a4866b1d31c0916fbcc71?cntId=7868024563a940e3a26ccf0f9721d3c3)

## Worked reconciliations

These fictional amounts assume eligible records, the stated classification and current ordinary rules. Currency is New Taiwan dollars. [MOF calculation guidance](https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-saving-manual/national/business-tax/6opmkDW) · [MOF Decree No. 11304677940](https://law-out.mof.gov.tw/EngLawContent.aspx?id=20819&lan=E)

| Case | Reconciliation |
| --- | --- |
| General-calculation business with NT$100,000 net taxable sales at 5% | Output tax is NT$5,000 in Form 401 code 101. |
| NT$40,000 net ordinary business purchases at 5%, with all input tax eligible | Input tax is NT$2,000 in code 107. |
| Only the above transactions, with no other adjustments or carry-forward | Pay NT$3,000 in code 111. |
| Assessed small business averaging NT$60,000 trading turnover and NT$20,000 repair turnover each month | NT$60,000 ÷ NT$100,000 plus NT$20,000 ÷ NT$50,000 equals 100%. The threshold is met, subject to confirmation of the categories and assessment. |

## Filing checks and remaining evidence

Check actual registration, branch reporting, form, filing period and any approved exception. Match the return, payment and filing receipt to the ledger and keep the supporting records. Refer export proof, customs valuation, mixed use, property, specialist regimes, purchaser classification, refunds and amendments for checking against the relevant transaction and current instructions. Obtain practitioner review of the guide.

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2024 | Initial release |
| 2.0 | April 2026 | Pattern library and worked examples |
| 2.2 | 2 December 2026 | Corrected assessment thresholds, current filing form and fields, invoice evidence and foreign-service treatment |

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes. All outputs must be reviewed by a qualified professional (會計師 or equivalent) before filing.

The most up-to-date version is maintained at openaccountants.com.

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
