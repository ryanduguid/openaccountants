---
name: cambodia-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for a Cambodia VAT return for any client. Trigger on phrases like "Cambodia VAT", "GDT filing", "tax on value added", or any request involving Cambodia VAT. MUST be loaded alongside vat-workflow-base v0.1 or later. ALWAYS read this skill before touching any Cambodia VAT work.
version: 2.1
jurisdiction: KH
category: international
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Cambodia VAT

## Rate, registration and supply

| Field | Ordinary 2026 treatment |
| --- | --- |
| Standard rate | 10% on the taxable value of ordinary domestic supplies. [Law on Taxation, art 65(1)](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=28) |
| Zero rate | Exported goods and qualifying taxable services performed outside Cambodia. Check the place of supply, any special rule and evidence of export. [Law on Taxation, arts 62 and 65(2)–(3)](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=26) |
| Non-taxable supplies | Apply the conditions for the specific art 63 category, such as public postal services or qualifying medical and dental services and incidental goods. Verify special and state-borne VAT treatment separately. [Law on Taxation, arts 63–64](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=27) |
| Companion skill | vat-workflow-base v0.1 or later — MUST be loaded |
| Validated by | Pending local practitioner validation |

Article 58 defines ordinary taxable persons by reference to the self-assessment regime and taxable supplies. Article 77 requires VAT registration within 15 days after becoming a taxable person and provides for authority registration and liability from the original due date where registration was missed. Verify the business classification, TIN, registration and actual effective date. Check the separate simplified regime for covered non-resident e-commerce. [Law on Taxation, arts 58–59 and 77](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=31) · [General Department of Taxation (GDT) tax services](https://www.tax.gov.kh/en/e-service)

For an ordinary domestic taxable supply, include the consideration and associated charges to the buyer, including transport and applicable taxes, excluding VAT itself. For an import, reconcile to the customs value and applicable duties and taxes at import under art 60. Check the classification, assessment and basis before using the amount in the return. [Law on Taxation, arts 59–60](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=26)

Article 61 generally fixes the VAT time of supply at the required invoice date or the earlier date the invoice was issued. Issue the ordinary VAT invoice no later than 7 days after delivery or performance, or after advance payment when it comes first. Check the prescribed rules for continuing or instalment supplies. [Law on Taxation, art 61(1)–(4)](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=26)

For imported goods the time of supply is when the importer files the prescribed customs declaration. For exports, match the invoice, dispatch and qualifying place of supply to customs or other evidence accepted by GDT. [Law on Taxation, arts 61(5), 62 and 65(3)](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=26)

## Invoices and input VAT

Reconcile the sales ledger, purchase records, approved invoices, customs entries, credit notes, collections and payments. Check the tax period against the invoice and supply rules where accounting records precede settlement. Ask for the underlying records if a bank description cannot establish the treatment. [GDT Instructions 37705 and 37706 of 2 December 2025](https://www.tax.gov.kh/en/instruction)

For an ordinary supply under art 78, a taxable supplier issues a serially numbered tax invoice to a buyer in the self-assessment regime and a commercial invoice to a buyer outside it. Confirm the customer status, taxable supply and prescribed invoice details. [Law on Taxation, art 78](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=31)

Check that input VAT is eligible for the activity and supported by the prescribed tax invoice or, for an import, the customs declaration and payment receipt or prescribed customs proof. For mixed taxable and non-taxable use, substantiate the taxable portion and check any specific treatment. [Law on Taxation, arts 68–69](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=29)

Separate purchases subject to art 70, which includes blocked input VAT on categories such as hospitality, entertainment, car purchases and certain petroleum products. Confirm the implementing rule and any applicable exception before claiming a credit. [Law on Taxation, art 70](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=29)

Reconcile total output VAT against the overall allowed input VAT credit for the same month. If there is excess credit, check earlier VAT owed before carrying the remaining amount forward under art 72. Review the separate refund conditions in arts 73 and 74 before claiming a refund. [Law on Taxation, arts 66 and 72–74](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=30)

## Monthly return and evidence

Article 71 sets a monthly declaration and payment due by the 20th of the following month. Check the dates for the permitted filing method. In its 2026 calendar GDT ordinarily lists manual filing on the 20th and online filing on the 25th of the following month, subject to the actual published dates. For November 2026 the published dates are 21 December 2026 for manual filing and 25 December 2026 for online filing. [Law on Taxation, art 71](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=29) · [GDT filing calendar](https://www.tax.gov.kh/en/) · [GDT monthly e-filing](https://www.tax.gov.kh/en/e-service)

On the published paper package, reconcile the ordinary VAT result to row 04 of the total monthly declaration TTR001 using schedule T7 01. The paper schedule uses Cambodian riel (KHR) and a separate state-charge section. Confirm the taxpayer's current electronic fields, branch reporting, foreign-currency conversion rules and any permitted tax treatment before you file. [GDT monthly return package, pp 1 and 4–5](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/84b4bfae-4ec5-4b51-9ffc-1539ff47abb3#page=5)

| Ordinary VAT field on the paper T7 01 schedule | What to reconcile |
| --- | --- |
| 03–06 | Tax-exclusive ordinary domestic acquisitions and associated eligible VAT in 03 and 04, and imports and associated eligible VAT in 05 and 06. |
| 07–11 | Non-taxed purchase amounts in 07 and 08, non-creditable purchases in 09 and 10 and total creditable input VAT in 11. |
| 12–15 | Tax-exclusive 10% sales and associated VAT split between taxable and non-taxable buyers. |
| 16–18 | Qualifying zero-rated exports in 16 and non-taxed sales by customer category in 17 and 18. |
| 19 | Total output VAT. Compare with field 11 and reconcile the period's payable or credit result. |

## Cross-border e-commerce

Articles 58 and 59 include covered digital goods and services supplied to Cambodia by non-residents. GDT uses its separate NR-VAT01 return for simplified VAT-registered non-resident suppliers and NR-VAT02 for self-assessment taxpayers buying covered goods or services through e-commerce from non-residents. GDT's implementation notice records 1 April 2022 as the start of the e-commerce rules. Verify the purchaser and supplier status, applicable form, remittance and the evidence for any credit. [Law on Taxation, arts 58–59](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=25) · [GDT NR-VAT forms](https://www.tax.gov.kh/en/document-form) · [GDT implementation notice](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/a215feb2-ec69-4993-8338-88c3d9b900bc#page=60)

Prakas 542's small-taxpayer reverse-charge exception is transitional. It states a 5-year period from the Prakas's effective date. The Prakas was signed on 8 September 2021 and GDT Notice 776 postponed implementation to 1 April 2022. Obtain current GDT confirmation for the transaction period before using any exception or preparing a small taxpayer's NR-VAT02. Leave the expiry and any exemption for the actual case open until confirmed. [Signed Prakas 542, arts 14(2) and 17](https://data.opendevelopmentcambodia.net/en/dataset/156ea54e-b782-45fb-b24d-dbbf0908fe6c/resource/81edb17e-225a-4b23-8d63-021f8ab36bd1/download/p45.pdf#page=6) · [GDT implementation questions, question 9](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/b0766b9e-34c4-4bee-a0e1-8d33d7bcf2d5#page=4) · [GDT NR-VAT02, p 1](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/f8b9b926-0412-4f21-bb15-3ea2b5fc610f#page=1)

## Worked reconciliation

These fictional amounts assume an ordinary registered taxpayer, eligible documents and a month with no imports, prior credit or other adjustments. [Law on Taxation, arts 65–66, 68 and 69](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/816f7e7b-e4be-4d8f-a789-e587b92dbe2e#page=28) · [GDT T7 01, p 5](https://www.tax.gov.kh/u6rhf7ogbi6/gdtstream/84b4bfae-4ec5-4b51-9ffc-1539ff47abb3#page=5)

| Case | Reconciliation |
| --- | --- |
| Ordinary taxable sale of KHR 10,000,000 excluding VAT to a taxable buyer | Output VAT of KHR 1,000,000 in field 13, included in total 19. |
| Ordinary domestic business purchase of KHR 4,000,000 excluding VAT, wholly eligible | Input VAT of KHR 400,000 in field 04, included in total 11. |
| These are the sole transactions of the period | KHR 1,000,000 less KHR 400,000 leaves KHR 600,000 payable. |

## Filing checks and outstanding evidence

Confirm the approved registration, entity and branch status, filing channel and period. Keep the reconciliation and evidence with the declaration, filing receipt and payment. Check any credit adjustment, refund, customs and export case, mixed use, property, foreign-currency conversion, non-resident or specialist treatment against the applicable documents and current regulations. Obtain local practitioner review of the updated guide.

### Change log

- v2.1 (December 2026). Corrected time of supply, filing routes, return fields, credit evidence and e-commerce reporting.
- v2.0 (April 2026). Worked examples and transaction classification workflow.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. All outputs must be reviewed by a qualified professional before filing.

The most up-to-date version is maintained at [openaccountants.com](https://openaccountants.com).

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

The most up-to-date, verified version of this skill is maintained at [openaccountants.com](https://openaccountants.com). Log in to access the latest version, request a professional review from a licensed accountant, and track updates as tax law changes.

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
