---
name: thailand-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for a Thailand VAT (ภาษีมูลค่าเพิ่ม) return (PP.30), classify transactions for Thai VAT purposes, or advise on VAT registration and filing in Thailand. Trigger on phrases like "ภาษีมูลค่าเพิ่ม", "Thai VAT", "PP.30", "VAT Thailand", "Revenue Department Thailand", or any Thailand VAT request. ALWAYS read this skill before touching any Thailand VAT work.
version: 2.2
jurisdiction: TH
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Thailand VAT

## Rate and registration

| Field | Ordinary treatment |
| --- | --- |
| Standard VAT | 7% including local tax on ordinary taxable transactions within the reduced-rate period. Royal Decree No. 807, effective 1 October 2026, extends the 6.3% central rate through 30 September 2027. Check the enacted rule for the actual tax point. [Royal Decree No. 807, ss 2–3](https://www.rd.go.th/fileadmin/user_upload/kormor/newlaw/dc807.pdf) · [Thai Government combined-rate explanation](https://www.thaigov.go.th/th/news/166956) |
| Zero rate | Check the specific category in s 80/1, such as qualifying exported goods or services performed in Thailand and used abroad under the prescribed conditions. Keep the required evidence. [Revenue Code, s 80/1](https://www.rd.go.th/5206.html) |
| Exemption | Confirm the category and conditions in s 81, such as specified agricultural goods, education or medical services. Record each exemption separately. [Revenue Code, s 81](https://www.rd.go.th/5206.html) |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a Thai-licensed CPA or tax consultant |

The ordinary small-business exemption under s 81/1 and Royal Decree No. 432 uses an annual tax base of up to THB 1.8 million. Where an ordinary taxable business exceeds that amount, apply to register within 30 days under s 85/1. Confirm the actual threshold date, registration and branch details and any exemption or voluntary registration. [Revenue Department threshold ruling](https://www.rd.go.th/35961.html) · [Revenue Code, s 85/1](https://www.rd.go.th/english/37741.html)

## Documents and period

Use the invoices, delivery and service records, credit or debit notes, customs proof and VAT ledger to establish the treatment. Match bank receipts and payments to those records. Check the actual supply, taxpayer status and tax point where a description leaves any of those facts uncertain.

For an ordinary sale of goods, VAT arises on delivery, or on earlier transfer of title, payment or issue of the tax invoice to the extent of the earlier event. For an ordinary service, it generally arises on receipt of payment, or on earlier issue of the tax invoice or use of the service to the extent of the earlier event. Check special tax points separately. [Revenue Code, ss 78 and 78/1](https://www.rd.go.th/english/37719.html)

Check the invoice issue date against the tax point and the prescribed full invoice details. Verify any permitted abbreviated, electronic or authorised foreign-currency form before relying on it. [Revenue Code, ss 86, 86/4 and 86/6](https://www.rd.go.th/english/37741.html)

Deduct eligible business input VAT from output VAT for the tax month. Confirm the required invoice, correct details, taxable use and any blocked categories, including entertainment. Check separately any apportionment or rule for a credit arising in another period. [Revenue Code, ss 82/3 and 82/5–82/6](https://www.rd.go.th/5206.html)

For an import, reconcile the customs entry, valuation and VAT payment. A qualifying Customs VAT receipt is treated as a tax invoice under s 86/14. Check the importer, eligibility of the VAT and any assessment or facility before claiming credit. [Revenue Code, s 79/2](https://www.rd.go.th/english/37719.html) · [Revenue Code, s 83/8](https://www.rd.go.th/english/37735.html) · [Revenue Code, s 86/14](https://www.rd.go.th/english/37741.html)

Ordinary import VAT is paid to Customs with import duty. Section 83/8 permits prescribed security instead of immediate VAT payment for goods placed in a bonded warehouse and for qualifying machinery or raw materials used by an investment-promoted exporter. Under s 83/9, a liable importer removing goods from a bonded warehouse or Customs free zone for a purpose other than export must declare and pay VAT to Customs with any import duty. Verify each facility and the Customs evidence before accounting for release or claiming credit. [Revenue Code, ss 83/8–83/9](https://www.rd.go.th/english/37735.html)

## P.P.30 and payment

Ordinary registrants file P.P.30 for each tax month, including a month with no sales or services, and pay any VAT due by the 15th of the following month. File by establishment where required and use joint filing only with approval. [Revenue Code, s 83](https://www.rd.go.th/english/37735.html) · [Revenue Department form instructions](https://www.rd.go.th/fileadmin/tax_pdf/vat/2568/pp30_010968.pdf#page=2)

The electronic filing and payment extension under Finance Ministry Notice No. 7, as amended by No. 8, applies to covered deadlines from 1 February 2024 to 31 January 2027. The ordinary calendar dates are the 23rd for online P.P.30 and the 15th for online P.P.36. Confirm the published date, holidays, payment and any later extension for the tax month. [Consolidated extension notice](https://rd.go.th/fileadmin/user_upload/kormor/newlaw/mofexpandfornet7A.pdf) · [Revenue Department December 2026 tax calendar](https://www.rd.go.th/62348/archive/2026/12.html?cHash=03aa222324b62d7231b89646c610448f)

The Revenue Department's published paper P.P.30 uses these fields. Check the taxpayer's live electronic return, filing period and branch approval before entry. [Revenue Department P.P.30, p 1](https://www.rd.go.th/fileadmin/tax_pdf/vat/2568/pp30_010968.pdf#page=1)

| Paper field | What to reconcile |
| --- | --- |
| 1–4 | Total sales, zero-rated sales, exempt sales and taxable sales respectively. Field 4 is field 1 less fields 2 and 3. |
| 5 | Output VAT for the month. |
| 6 and 7 | Purchases with deductible input VAT and the corresponding eligible input VAT. |
| 8 and 9 | Current-month payable if field 5 exceeds field 7, or current-month excess if field 7 exceeds field 5. |
| 10–12 | Excess brought forward in field 10. Field 11 is net VAT payable or field 12 is the net excess, as applicable. |
| 13–16 | Surcharge, penalty and final amount payable or excess for a late or additional return, as applicable. |

Match any carried-forward amount or claim for refund to the prior filing and applicable rules. If a submitted return was incorrect, check the additional-return procedure and verify the figures and supporting documents. [Revenue Code, ss 83/4 and 84](https://www.rd.go.th/english/37735.html) · [Revenue Department P.P.30 instructions](https://www.rd.go.th/fileadmin/tax_pdf/vat/2568/pp30_010968.pdf#page=2)

## Cross-border services

Where s 83/6 requires a Thai payer to remit VAT on covered payments, including qualifying services performed abroad and used in Thailand, use the applicable P.P.36 process. The ordinary payer files and remits by the 7th of the month after payment, with the applicable electronic extension and calendar adjustment. Check whether the charge applies, the payment date and any credit eligibility. A Revenue Department receipt for VAT remitted under s 83/6 is treated as a tax invoice under s 86/14. [Revenue Code, s 83/6](https://www.rd.go.th/english/37735.html) · [Revenue Department P.P.36 instructions](https://www.rd.go.th/fileadmin/tax_pdf/vat/2568/pp36_010968.pdf#page=2) · [Revenue Code, s 86/14](https://www.rd.go.th/english/37741.html)

From 1 September 2021, covered non-resident electronic service suppliers or platforms with more than THB 1.8 million in annual qualifying revenue from customers without Thai VAT registration use the VAT for Electronic Service system. Registered operators file P.P.30.9 and pay monthly under that regime, without deducting input VAT. Check the supplier or platform's role, the customer and the applicable period before choosing the route. [Revenue Code Amendment Act No. 53](https://www.rd.go.th/fileadmin/user_upload/kormor/eng/rca53_2564.pdf) · [Revenue Department VES guidance](https://www.rd.go.th/fileadmin/download/eService.pdf#page=18)

## Worked reconciliation

The following fictional baht amounts assume ordinary 7% supplies, a fully eligible domestic input tax invoice and a period within the reduced-rate window. [Royal Decree No. 807](https://www.rd.go.th/fileadmin/user_upload/kormor/newlaw/dc807.pdf) · [Revenue Department P.P.30](https://www.rd.go.th/fileadmin/tax_pdf/vat/2568/pp30_010968.pdf#page=1)

| Case | P.P.30 reconciliation |
| --- | --- |
| Sale of THB 107,000 including VAT, with no exempt or zero-rated sales | Tax-exclusive sales are THB 100,000 in fields 1 and 4. Output VAT is THB 7,000 in field 5. |
| Domestic purchase of THB 40,000 before VAT, fully eligible | THB 40,000 in field 6 and THB 2,800 input VAT in field 7. |
| Only those transactions, with no other adjustments or credit brought forward | THB 4,200 in current-month payable field 8 and net payable field 11. |
| Same transactions with a verified THB 500 credit brought forward | Enter THB 500 in field 10. Net payable in field 11 is THB 3,700. |

## Filing checks and outstanding evidence

Confirm the approved registration, filing period and branch, form and payment method. Keep source invoices, customs proof, calculation, submission and payment records. Check special tax points, export proof, valuation and special imports, restricted or apportioned input credit, refunds, property, corrections, electronic invoicing and cross-border rules against the applicable transaction and period. Obtain local practitioner review.

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 2.2 | 2 December 2026 | Verified the enacted rate period, P.P.30 fields, separate remittance routes and input evidence |

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes. All outputs must be reviewed by a qualified professional before filing.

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
