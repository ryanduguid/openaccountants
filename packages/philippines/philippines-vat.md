---
name: philippines-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for a Philippines VAT return (BIR Form 2550M/2550Q), classify transactions for Philippine VAT purposes, or advise on VAT registration and filing in the Philippines. Trigger on phrases like "Philippines VAT", "BIR Form 2550", "input VAT Philippines", "output VAT Philippines", "VAT-registered Philippines", "percentage tax Philippines", or any Philippines VAT request. ALWAYS read this skill before touching any Philippines VAT work.
version: 2.2
jurisdiction: PH
tax_year: 2026
last_updated: 2026-12-01
reviewed_by: Jonathan I. Ruiz, CPA
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Philippines VAT

**Jonathan I. Ruiz (CPA, Philippines)** corrected the earlier quick reference, exemptions, filing deadlines and digital-service references. Practitioner review of the current update is pending.

## Quick reference

| Field | Value |
| --- | --- |
| Tax and currency | Value-added tax (VAT), Philippine pesos (PHP) |
| Standard rate | 12%. Use 0% or exemption only when the supply meets the applicable law. |
| Ordinary threshold | PHP 3,000,000 under Tax Code section 109(CC), subject to statutory indexation. Apply the registration tests in section 236(F). |
| Mandatory ordinary return | BIR Form 2550Q. File and pay within 25 days of the close of the taxable quarter. |
| Optional monthly declaration | BIR Form 2550M under the BIR's optional route. The quarterly return remains due. |
| Tax authority | Bureau of Internal Revenue (BIR) |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a Philippine CPA or tax practitioner |
| Skill version | 2.2 |

Prepare a provisional reconciliation for an ordinary VAT-registered business. Obtain the registration details, taxpayer classification, activity, taxable quarter, sales and purchase records, sales and VAT invoices, bank records and prior accepted returns. Confirm the prescribed filing channel, form version and attachments. Use bank-only records to identify missing evidence and reconcile settlement.

## Confirm registration and period

The ordinary section 109(CC) threshold is PHP 3,000,000, subject to a three-year consumer price index adjustment. Under section 236(F), review non-exempt gross sales for the preceding 12 months and the reasonable forecast for the following 12 months. Registration is required when sales exceed the applicable threshold under either test. Check voluntary registration and special rules separately. Confirm the applicable threshold, registration date and taxpayer classification before applying VAT. [Republic Act 11976, Tax Code ss 109(CC) and 236(F)–(G)](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948)

File and pay the ordinary quarterly return within 25 days after the close of the taxable quarter. The move to quarterly filing and payment took effect on 1 January 2023. A VAT-registered taxpayer can use the BIR's optional monthly declaration and payment route. Reconcile any payment against the quarterly liability and check the required channel, relief and deadline notice. [Tax Code s 114(A), as amended by RA 11976](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948) · [BIR Circular 52-2023](https://bir-cdn.bir.gov.ph/local/pdf/RMC%20No.%2052-2023.pdf#page=1) · [BIR 2550Q instructions](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf)

## Classify supplies and support input VAT

- Confirm the actual supply, tax status, invoice, taxable quarter and rate for each material item. Verify which lines of a mixed invoice are standard-rated, zero-rated or exempt. Use the bank narrative as a prompt to obtain the record.
- Link private and inter-account transfers, loan principal, wages, tax payments and refunds to supporting records. Review each fee or other charge separately. Escalate unclassified entries before filing.
- Record the source invoice, transaction date, eligible sales or purchase value, tax, entity, filing bucket and any evidence gap. Reconcile invoice totals, settlements, credit notes, prior credits and relevant return or payment records.

The standard rate is 12% for ordinary taxable domestic supplies. Under the accrual rules effective 27 April 2024, gross sales include the agreed amounts for services already rendered or property already supplied, subject to statutory exclusions. For services rendered before that date, declare outstanding receivables in the quarter of collection under the transition. Check separate rules for advances and adjustments. [Tax Code ss 106 and 108](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948) · [Revenue Regulations 3-2024, ss 3 and 7](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.3-%202024.pdf) · [BIR Circular 116-2024 digest](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20116-2024%20Digest.pdf#page=2)

Verify zero-rating and exemption against the actual supply. For ordinary export services under section 108(B)(2), check that the VAT-registered supplier performed eligible services in the Philippines for a business conducted abroad or a nonresident non-business customer who was abroad at the time. Verify payment in acceptable foreign currency and accounting under Bangko Sentral ng Pilipinas rules. Obtain the contract and payment evidence. Check the distinct rules for processing, manufacturing, repacking, export enterprises and CREATE MORE incentives. [Tax Code ss 106, 108(B) and 109 as amended by RA 12066](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/98085) · [BIR Revenue Regulations 10-2025 digest](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf)

A VAT-registered seller must issue a VAT invoice for every sale. Verify the required supplier and purchaser identifiers, amounts, tax, date and description. Check the separate VAT amount, the breakdown on mixed supplies and any zero-rated or exempt label. For input VAT, obtain the appropriate VAT invoice, import VAT payment evidence or applicable withholding proof and confirm the statutory credit conditions. Review incomplete or disputed evidence under the rules for the specific defect. [Tax Code ss 110 and 113 as amended by RA 11976](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948) · [BIR Circular 77-2024, Q29–30](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2077-2024.pdf#page=11) · [BIR 2550Q instructions](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf)

For imports, use the customs records, applicable liability and paid VAT evidence before entering a credit. Keep customs duty and other charges separate in the reconciliation. Check attributable input on exempt sales and the allocation of shared inputs. Determine whether the special adjustment rules apply if sales remain uncollected or purchases remain unpaid. In the eligible seller's uncollected-receivable case, section 110(D) permits adjustment in the next quarter after the agreed payment period expires, subject to its conditions. Check recovery and corresponding purchaser adjustments separately. [Tax Code s 110, including s 110(D)](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948) · [BIR Form 2550Q, Part IV and Schedule 2](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf#page=2)

## Check electronic invoicing

Revenue Regulations 26-2025 gives 4 groups until 31 December 2026 to issue electronic invoices. They are small, medium and large e-commerce or internet taxpayers, taxpayers under the Large Taxpayers Service, taxpayers classified as large under RA 11976 and RR 8-2024, and covered users of a Computerized Accounting System (CAS), Computerized Books of Accounts (CBA) with electronic invoicing or other invoicing software. The e-commerce category exempts micro taxpayers. Exporters and registered businesses availing of tax incentives that fall outside the covered software category, POS users and other taxpayers designated by the Commissioner are subject to separate implementing regulations once the required BIR system exists. Use the category guidance in Circular 98-2026 of 22 September 2026 to confirm the taxpayer's classification, approved system and later implementation dates. Check separate regulations for electronic sales reporting. [Revenue Regulations 26-2025, transitional paragraphs 1–8](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2026-2025.pdf) · [BIR Circular 98-2026 digest](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2098-2026%20Digest.pdf)

## Digital services bought from a nonresident

Apply the Philippine digital service legislation to covered digital services consumed in the Philippines. The ordinary rate is 12%. Nonresident digital service VAT started on 2 June 2025. Check the contracting entity, Philippine consumption, whether the service is essentially automated, the tax base and any exemption or zero-rating. [RA 12023, Tax Code ss 105, 108, 108-A and 108-B](https://elibrary.judiciary.gov.ph//thebookshelf//showdocs/2/97876) · [Revenue Regulations 14-2025 digest](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2014-2025.pdf) · [BIR Circular 59-2026](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2059-2026.pdf)

For a non-VAT consumer, Tax Code section 108-B allocates VAT to the nonresident provider. It refers VAT-registered consumers to section 114(D) for buyer withholding and remittance. The BIR separately directs a wider group of covered business and government buyers, including non-VAT buyers, to withhold and remit on purchases from nonresident providers. For a confirmed buyer withholding obligation, file and remit on Form 1600-VT within 10 days after the end of the month of withholding. For a non-VAT buyer or where the contracting party, buyer status or allocation is disputed, hold the case-specific allocation and Form 1600-VT filing pending written BIR clarification or a case-specific determination by a Philippine tax practitioner. Seek that determination promptly to meet the applicable deadline. For ordinary consumer purchases, verify which supplier or platform accounts for VAT. [RA 12023, Tax Code ss 108-B and 114(D)](https://elibrary.judiciary.gov.ph//thebookshelf//showdocs/2/97876) · [Revenue Regulations 3-2025, ss 6–7](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%203-2025.pdf) · [BIR Circular 47-2025, A13 and A18](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025.pdf) · [BIR Circular 59-2026, Q3](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2059-2026.pdf#page=2)

Only VAT-registered buyers can claim an eligible input credit. The BIR accepts the filed withholding VAT return as support. Keep the invoice, return and payment records with the working paper. Check the commercial consideration and whether it is VAT-inclusive before calculating the withheld amount. Review any applicable exemption or registered-activity treatment. [Revenue Regulations 3-2025, ss 6–7 and 10](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%203-2025.pdf) · [BIR Circular 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025.pdf)

For prepaid contracts spanning the start date, check later guidance before allocating. In Circular 59-2026 Q4, the BIR instructs the Philippine business buyer in its December 2024 prepaid cloud example to withhold and remit 12% for the covered June to November 2025 portion, even though the invoice omitted VAT. Check the contract, consumption period and current BIR position for other transition cases or cost-sharing. [BIR Circular 59-2026, Q2 and Q4](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2059-2026.pdf#page=3)

## Prepare Form 2550Q

Use the BIR's April 2024 ENCS paper layout to reconcile the ordinary fields below. Confirm the version and any field mapping in the active filing system. Prepare applicable attachments and check the acceptance and payment receipts. [BIR Form 2550Q, April 2024 ENCS](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf)

| Field | Ordinary purpose |
| --- | --- |
| 31A and 31B | VATable sales exclusive of VAT and the associated output VAT |
| 32A and 33A | Zero-rated and exempt sales in separate fields |
| 34B and 37B | Total output VAT and output VAT after the adjustments in fields 35 and 36 |
| 38B | Input VAT carried forward from the previous quarter |
| 44A/B, 45A/B and 46A/B | Domestic purchases, nonresident services and imports, with eligible input VAT |
| 50B, 51B and 60B | Current input VAT, total available input VAT and allowable input VAT after applicable adjustments |
| 61 and 15 | Net VAT after subtracting allowable input VAT. Carry field 61 to field 15. |
| 16 to 25 | Credits, payments and penalties in their assigned fields |
| 26 | Total amount payable or excess credits |

### Worked example

A fictional VAT-registered business bills PHP 100,000 of ordinary taxable domestic services plus PHP 12,000 of VAT. It makes PHP 20,000 of ordinary domestic purchases plus PHP 2,400 of fully eligible input VAT, supported by compliant invoices. Assume the relevant sales and purchases belong to the same quarter and the business has no other adjustments, credits, payments or penalties.

| Working paper item | PHP |
| --- | ---: |
| Domestic sales exclusive of VAT, field 31A | 100,000 |
| Output VAT, fields 31B and 37B in this case | 12,000 |
| Eligible input VAT, fields 44B and 60B in this case | 2,400 |
| Net ordinary VAT, fields 61 and 15 | 9,600 |
| Total payable, field 26 | 9,600 |

In a separate example, if a fully taxable nonresident digital-service charge is PHP 10,000 exclusive of VAT and a VAT-registered business has a confirmed buyer withholding obligation, VAT is PHP 1,200. Reconcile it to the withholding filing for the applicable month. Confirm any input credit separately. [Tax Code ss 108 and 114(D)](https://elibrary.judiciary.gov.ph//thebookshelf//showdocs/2/97876) · [BIR Circular 59-2026, Q3](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2059-2026.pdf#page=2)

## Evidence still required

- Actual registration, VAT status, thresholds, period, electronic invoice category, accepted return version, filing channel and separate attachments.
- Invoice and payment support, exact import and export treatment, allocation, refunds and special real estate, capital goods, incentive or uncollected-receivable cases.
- Supplier and buyer status, overseas service classification, special or prepaid contract allocation, withholding receipts and eligibility for credit. Hold case-specific filing for non-VAT buyers or disputed allocation pending written clarification or practitioner determination.
- Practitioner sign-off on the current amendments.

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 2.2 | 1 December 2026 | Corrected the ordinary 2550Q field map, registration and invoice instructions. Updated the digital service and electronic invoice guidance. |
| 2.1 | 1 November 2026 | Made Form 2550M optional throughout, with no prescribed deadline; replaced Official Receipts with the single Invoice and accrual-basis output VAT on services (RR 3-2024); corrected the housing exemption threshold in the quick reference to PHP 3,600,000 |
| 2.0 | 31 October 2026 | Corrected the digital services citation to RA 12023 and rewrote Section 3.6 and related rules around the reverse charge |
| 2.0 | April 2026 | Full v2.0 rewrite: pattern library, worked examples, Digital Economy Act note, no inline tier tags |
| 1.0 | 2024 | Initial release |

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
