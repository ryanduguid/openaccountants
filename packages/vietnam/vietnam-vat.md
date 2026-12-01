---
name: vietnam-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for a Vietnam VAT (thuế giá trị gia tăng / GTGT) return, classify transactions for Vietnamese VAT purposes, or advise on VAT registration and filing in Vietnam. Trigger on phrases like "thuế GTGT", "Vietnam VAT", "tờ khai thuế GTGT", "hóa đơn điện tử", "phương pháp khấu trừ", "phương pháp trực tiếp", or any Vietnam VAT request. ALWAYS read this skill before touching any Vietnam VAT work.
version: 2.1
jurisdiction: VN
tax_year: 2026
tax_year_notes: "The temporary VAT reduction applies from 1 July 2025 through 31 December 2026. Revised filing and e-invoice rules took effect on 1 July 2026. Check the return version accepted for the period."
last_updated: 2026-12-01
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Vietnam VAT

## Quick reference

| Field | Value |
| --- | --- |
| Tax | Thuế giá trị gia tăng (GTGT), in Vietnamese dong (VND) |
| Ordinary rates | 10% standard, 5% for listed supplies, 0% for qualifying exports and international transport |
| Temporary rate | 8% for qualifying supplies otherwise taxed at 10%, from 1 July 2025 through 31 December 2026 |
| Ordinary deduction-method return | 01/GTGT for production and business activity. Check the form version and period in the filing system. |
| Ordinary filing deadlines | Monthly by the 20th of the following month. Quarterly by the last day of the first month of the next quarter. |
| Tax authority | Cục Thuế (Tax Department), Ministry of Finance |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a Vietnam-licensed tax agent (đại lý thuế) or CPA |
| Skill version | 2.1 |

Use this guide to prepare a provisional ordinary VAT reconciliation. Confirm the entity, activities, registered method and filing period. Check the period in [the Tax Department's eTax service](https://thuedientu.gdt.gov.vn/) or the applicable filing channel. Assign a responsible person to review the return and submit it.

## Identify the method and period

For a business that keeps the required accounts and invoices, the deduction method generally applies from VND 1 billion in annual sales and service revenue. Eligible businesses can elect it. Apply articles 11 and 12 separately to household and individual businesses, foreign suppliers and other special cases. [VAT Law 48/2024/QH15, arts 11–12, consolidated through Law 09/2026/QH16](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm)

From 1 January 2026, goods and services of a household or individual business with annual revenue of VND 1 billion or less are outside VAT under the revenue threshold. Check the separate household and individual rules for the applicable base and filing above the threshold. Below-threshold enterprises still need a VAT method determination. [Law 09/2026/QH16, art 2](https://vanban.chinhphu.vn/?docid=218095&pageid=27160) · [Decree 141/2026/NĐ-CP, arts 1 and 3](https://vanban.chinhphu.vn/?classid=0&docid=217960&pageid=27160)

The direct method on value added applies to trading or processing gold, silver and gemstones. The direct method on revenue uses 1% for distribution and supply of goods, 5% for services or construction without materials, 3% for production, transport, services tied to goods or construction with materials and 2% for other activities. Under Circular 89 the ordinary value-added direct form is 03/GTGT and the ordinary revenue direct form is 04/GTGT. Household and individual businesses have their own procedures. Confirm the applicable version and base. Keep direct-method receipts out of the deduction-method input-credit working paper. [VAT Law, art 12](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm) · [Circular 89/2026/TT-BTC, art 19 and Annex I](https://vanban.chinhphu.vn/?docid=218974&pageid=27160)

Ordinary VAT is filed monthly. Under the rules effective 1 July 2026, a monthly filer with eligible previous calendar year goods and services revenue of VND 50 billion or less may elect to file quarterly. A newly operating business may choose quarters. If revenue in its first calendar year exceeds VND 50 billion, monthly filing applies from the next calendar year. Use the chosen period consistently for the calendar year. To change from monthly to eligible quarterly filing, send form 01/ĐK-TĐKTT by 31 January of the first quarterly year and check the response. For this test, use the aggregate revenue on the previous calendar year's VAT returns. Include dependent units and business locations where their returns are filed centrally. [Circular 89/2026/TT-BTC, art 19(1)](https://vanban.chinhphu.vn/?docid=218974&pageid=27160)

Use the 20th of the following month for monthly returns and the final day of the first month of the next quarter for quarterly returns. If the statutory deadline falls on a recognised holiday or rest day, use the next working day. In ordinary self-assessment, payment is due by the return deadline. Check payment extensions and notices separately. Check for a filing exception before omitting a zero-payable return. [Tax Administration Law 108/2025/QH15, art 14](https://vanban.chinhphu.vn/?docid=216541&orggroupid=1&pageid=27160) · [Decree 252/2026/NĐ-CP, arts 3(7), 10 and 11](https://vanban.chinhphu.vn/?docid=218690&pageid=27160) · [Tax authority filing and payment guidance](https://xaydungchinhsach.chinhphu.vn/nguoi-nop-thue-can-chu-dong-khai-va-nop-thue-dung-han-119260918153128809.htm)

## Assemble the working papers

- Obtain sales and purchases ledgers, invoice register, bank records, prior accepted return and taxpayer registration. Use a bank-only intake to identify gaps and reconcile cash settlements.
- Match entries to the actual supply, supply date, invoice and payment evidence. Split mixed invoices by line. Confirm the base, rate and any relief. Escalate unresolved classifications before finalising.
- Record invoice identifier, entity, supply period, currency, rate, VND net value and tax, supporting payment, proposed return bucket and any unresolved question.
- Reconcile receipts and payments to invoices, timing differences and adjustments. Link transfers between the taxpayer's accounts. Check the supporting record for bank fees, interest, payroll, tax, deposits and customs amounts before classifying them.

For current e-invoices, use Decree 254/2026/NĐ-CP and Circular 91/2026/TT-BTC, effective 1 July 2026. Check the applicable invoice type, required information and any correction or replacement for the transaction date. [Decree 254/2026/NĐ-CP](https://vanban.chinhphu.vn/?docid=218689&pageid=27160) · [Circular 91/2026/TT-BTC](https://vanban.chinhphu.vn/?docid=219006&pageid=27160)

### Output VAT

Use 10% for ordinary supplies to which no other rate, exclusion or relief applies. Article 9(2) lists items taxed at 5%, including clean water for production and household use, with exclusions such as bottled water. Article 5 lists supplies outside VAT, including specified medical, teaching, credit and software services. Verify the actual service before classifying a fee, software subscription or cloud service. [VAT Law, arts 5 and 9](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm)

Temporary relief reduces eligible supplies from 10% to 8% from 1 July 2025 through 31 December 2026. The exclusions cover telecommunications, finance, banking, securities, insurance, real estate business, metal products, mining products other than coal and goods and services subject to special consumption tax other than petrol. Check Decree 174's Annexes I and II. Reduce the applicable direct-method percentage by 20% on eligible sales and record the reduction on the invoice. [Resolution 204/2025/QH15, arts 1–2](https://vanban.chinhphu.vn/default.aspx?docid=214209&pageid=27160) · [Decree 174/2025/NĐ-CP, art 1 and Annexes I–III](https://vanban.chinhphu.vn/?docid=214310&pageid=27160)

For eligible supplies send Form 01 in Annex III of Decree 174 with the VAT declaration. If an eligible supply is invoiced at 10%, obtain the invoice correction before adjusting input tax. Check enacted rules for supplies after 31 December 2026. [Decree 174/2025/NĐ-CP, arts 1(3)–(6) and 2](https://vanban.chinhphu.vn/?docid=214310&pageid=27160)

For an ordinary service exported directly to a foreign customer, verify overseas consumption, the contract, non-cash payment and statutory exclusions before using 0%. Separate tests apply to non-tariff zones and special export classes. Decree 421 replaced Annex II of the general VAT implementation Decree 181 on 26 November 2026. Check that schedule when classifying exports of resource or mineral products. [VAT Law, art 9(1)](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm) · [Consolidated Decree 181/2025/NĐ-CP, arts 17–18](https://vanban.chinhphu.vn/?docid=220406&pageid=27160) · [Decree 421/2026/NĐ-CP](https://vanban.chinhphu.vn/?docid=220382&orggroupid=2&pageid=27160)

### Input VAT

Under the deduction method, subtract eligible input VAT from output VAT. Check the compliant VAT invoice or the tax payment document for imports or VAT paid on behalf of an eligible overseas supplier. Check business use and shared-input allocation before claiming. The ordinary non-cash payment evidence threshold for purchases is VND 5 million inclusive of VAT, subject to article 26 conditions and exceptions, including same-day aggregation for a single supplier. [VAT Law, arts 11(1) and 14](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm) · [Consolidated Decree 181/2025/NĐ-CP, arts 25–26](https://vanban.chinhphu.vn/?docid=220406&pageid=27160)

For qualifying deferred purchases at the article 26 threshold, review the contract, invoice, due date and payment evidence. The printed 01/GTGT notes direct adjustments to [37] when required non-cash evidence is missing at the contractual due date and to [38] when qualifying evidence is subsequently obtained. Reconcile those fields separately from ordinary period input in [25]. Check the article 26 exceptions and the separate supplementary declaration rules for any other correction. [Decree 181 as consolidated, art 26](https://vanban.chinhphu.vn/?docid=220406&pageid=27160) · [Government guidance on Decree 181, art 26(2)(g)](https://chinhsachonline.chinhphu.vn/ke-khai-khau-tru-thue-gtgt-can-luu-y-gi-82180.htm) · [Circular 89, Annex I, form 01/GTGT note 5](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/89-btc.signed.pdf#page=242)

For imported services, confirm the supplier, platform or purchaser route before deciding who accounts for VAT. Have a specialist verify withholding, rates and documentary requirements. If the buyer pays VAT on a supplier's behalf, verify the payment document and deduction conditions. [VAT Law, arts 4, 11 and 14](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm) · [Decree 252/2026/NĐ-CP, arts 40–46](https://vanban.chinhphu.vn/?docid=218690&pageid=27160)

## Prepare and check form 01/GTGT

Circular 89/2026/TT-BTC applies from 1 July 2026. For periods before that date, article 100(1) directs filers to the earlier forms. Electronic adoption follows the Tax Department's instructions under article 99(2). Obtain the applicable official instruction and confirm the version accepted for the taxpayer's exact period and filing type. [Circular 89, arts 99–100](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/89-btc.signed.pdf#page=197)

### Key return form lines

| Field in Circular 89's printed form | Meaning |
| --- | --- |
| [21] and [22] | No purchases or sales indicator and prior credit brought forward |
| [23] and [24] | Purchase value and VAT, with goods imports as a subset in [23a] and [24a] |
| [25] | Eligible input VAT deductible in the period |
| [26] | Sales in the non-taxable category (không chịu thuế) |
| [29] | Zero-rated sales value |
| [30] and [31] | 5% sales value and output VAT |
| [32] and [33] | Sales value and output VAT on the row labelled 10% in the printed form |
| [32a] and [32b] | Sales with no declaration or payment obligation and items excluded from the VAT calculation base |
| [34a] | Sales outside the scope of the VAT legislation for which the form requires the reporting category |
| [35] and [36] | Total output VAT and current-period difference [35] minus [25] |
| [37] and [38] | Decrease and increase adjustments to VAT credit from earlier periods |
| [40a] and [40] | Production and business VAT payable and payable after any eligible project offset |
| [41], [42] and [43] | Excess credit, amount requested as a refund and amount carried forward |

The printed form has no dedicated 8% row. The live field for 8% sales remains unverified. Before filing, obtain the official mapping for the taxpayer's accepted form and reconcile the Annex III relief attachment to the sales evidence. Verify the required treatment of any refund or excess credit in the accepted form. [Circular 89, Annex I, form 01/GTGT](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/89-btc.signed.pdf#page=241) · [Decree 174, art 1(6)](https://vanban.chinhphu.vn/?docid=214310&pageid=27160)

### Worked example

An ordinary deduction-method business has documented VND 100,000,000 of net domestic sales eligible for 8% in November 2026. Its VAT invoice totals VND 108,000,000, including VND 8,000,000 of VAT. A clean water invoice includes VND 2,000,000 of net value and VND 100,000 of 5% VAT. The business confirms full input eligibility and has VND 400,000 of prior credit. It has no other purchases, sales, adjustments or offsets.

| Working paper item | VND |
| --- | ---: |
| Current output VAT | 8,000,000 |
| Current eligible input VAT, [25] on the Circular 89 form | 100,000 |
| Current-period difference | 7,900,000 |
| Prior credit brought forward, [22] | 400,000 |
| Ordinary payable with no other adjustments | 7,500,000 |

The VND 7,500,000 is an illustrative working-paper balance. [40] is the payable line on the printed form. To transfer the result into an actual return, verify the taxpayer's 8% eligibility, deductible invoice, available credit and adjustments, then confirm the accepted version, live 8% field and Annex III reconciliation. An eligible zero-rated export would use [29] on the printed form at the evidenced VND value and contribute zero output VAT. [VAT Law, arts 9, 11 and 14](https://xaydungchinhsach.chinhphu.vn/van-ban-hop-nhat-114-vbhn-vpqh-hop-nhat-luat-thue-gia-tri-gia-tang-119260605094756577.htm) · [Decree 174, arts 1(2) and 1(6)](https://vanban.chinhphu.vn/?docid=214310&pageid=27160) · [Circular 89, Annex I](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/89-btc.signed.pdf#page=241)

### Working paper and review

```text
Period, taxpayer reference, VAT method and return version
Output by supply class and rate, supported by invoice totals
Total current output VAT
Current eligible input VAT and import VAT subset
Current-period difference and prior accepted credit
Separate decrease, increase, transferred credit and project offset fields
Reconciled payable or eligible credit, with separate refund proposal if applicable
Relief attachment reconciliation, pending questions and reviewer
```

Check the submission receipt and reconcile payment separately. Decree 245 provides payment extensions in 2026 for eligible taxpayers. Verify the sector, application and actual extended date. Late payment ordinarily accrues at 0.03% per day on the unpaid amount. Confirm the basis and period before calculating the amount. [Decree 245/2026/NĐ-CP](https://chinhphu.vn/?classid=1&docid=218598&pageid=27160) · [Tax authority late payment guidance](https://xaydungchinhsach.chinhphu.vn/nguoi-nop-thue-can-chu-dong-khai-va-nop-thue-dung-han-119260918153128809.htm)

For an error, retain the original submission and reconcile the evidence. Check the applicable rule and form before posting a current-period adjustment or filing a supplement. [Tax Administration Law 108/2025/QH15, art 12](https://vanban.chinhphu.vn/?docid=216541&orggroupid=1&pageid=27160) · [Decree 252/2026/NĐ-CP, art 12](https://vanban.chinhphu.vn/?docid=218690&pageid=27160) · [Circular 89, art 17 and Annexes I–II](https://vanban.chinhphu.vn/?docid=218974&pageid=27160)

## Evidence still required

- Taxpayer registration and period, official release or filing instruction, accepted return version, live 8% field, Annex III reconciliation, filing and payment receipts and any granted payment extension.
- Export evidence, special export product schedule, import value and VAT payment proof, supplier registration and imported-service treatment.
- Input allocation, vehicles, refund eligibility, property and construction, separate household rules and any special e-invoice or correction case.
- Enacted terms for supplies after 31 December 2026. Any later 8% relief requires separate enacted authority and a check of the supply. Obtain independent practitioner sign-off before changing the review status.

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2024 | Initial release |
| 2.0 | April 2026 | Added reconciliation, worked examples and foreign contractor tax notes |
| 2.0 | 31 October 2026 | Added the temporary 8% rate and updated statutory references |
| 2.1 | 1 December 2026 | Corrected return fields, filing deadlines and 2026 invoicing references. Replaced supplier-name classifications with supply and document checks. |

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for errors, omissions, or outcomes. All outputs must be reviewed by a qualified professional before filing.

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
