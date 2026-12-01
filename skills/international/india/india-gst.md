---
name: india-gst
description: Use this skill whenever asked to prepare, review, classify, or advise on India's Goods and Services Tax (GST) for a self-employed individual, freelancer, or small business. Trigger on phrases like "GST return", "GSTR-1", "GSTR-3B", "GSTR-9", "file GST", "GST classification", "HSN code", "SAC code", "input tax credit", "ITC", "reverse charge", "e-invoicing", "e-way bill", "CGST", "SGST", "IGST", "inter-state supply", "intra-state supply", "place of supply", or any request involving Indian indirect tax compliance. This skill covers regular (non-composition) GST-registered taxpayers with a single state GSTIN only. Composition scheme, multi-state, SEZ, e-commerce operator, and ISD registrations are in the refusal catalogue. ALWAYS read this skill before touching any India GST work.
version: 2.1
jurisdiction: IN
category: international
tax_year: 2026
tax_year_notes: "2026-27"
last_updated: 2026-12-01
reviewed_by: Mayur Deokar
review_status: pending_review
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# India GST

## India GST Return Skill (GSTR-3B / GSTR-1) v2.1

> **Accountant-reviewed.** Rates and thresholds reviewed against the cited authorities by **Mayur Deokar** on 2026-06-06; the sign-off is recorded in the frontmatter (`reviewed_by`) and on the roster in `PARTNERS.md`. The verified figures are stated in the sections below with their sources (the separate "Verified rates & thresholds" list that carried them was folded into the body on 2026-09-29). Items the review flagged for clarification are excluded from that sign-off and remain marked in the text. The 31 October 2026 electricity update and the 1 December 2026 filing, rate and classification updates postdate that sign-off and await practitioner review.

## Section 1 -- Quick reference

Use this guide for ordinary FY 2026-27 GSTR-1 and GSTR-3B preparation for a regular taxpayer with one GSTIN. The specific transition dates below govern affected supplies. Confirm the registration, invoices and period in the GST portal before preparing a filing workbook.

**Quick reference fields**

| Field | Value |
| --- | --- |
| Country | India (Republic of India) |
| Tax structure | Dual GST: CGST + SGST/UTGST (intra-state) or IGST (inter-state) |
| Common rates | 5% and 18%, with 40% for specified tariff entries. Check the actual HSN or SAC, the effective date and every rate condition. [Goods schedule](https://egazette.gov.in/WriteReadData/2025/266209.pdf) · [Services schedule](https://egazette.gov.in/WriteReadData/2025/266220.pdf) |
| Rate changes | The revised schedules took effect on 22 September 2025, subject to their transition provisions and subsequent notifications. The schedules also contain other rates. [September 2025 Gazette](https://egazette.gov.in/WriteReadData/2025/266209.pdf) |
| Nil or exempt | Use the relevant exemption entry for the actual supply. [CBIC rates and exemptions](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html) |
| Zero-rated | Qualifying exports and supplies to SEZ units or developers for authorised operations follow the separate zero-rating and refund rules. [IGST Act s 16](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) |

| Primary return forms | GSTR-3B (summary + tax payment); GSTR-1 (outward supply details) |
| Filing portal | https://gst.gov.in (GST Common Portal) |
| Authority | Central Board of Indirect Taxes and Customs (CBIC) |
| Currency | INR only |
| Filing frequencies | Monthly unless a valid quarterly filing option applies. For QRMP, check PAN-based aggregate turnover of INR 5 crore or less in the current and preceding financial years, where applicable, and confirm that the taxpayer has filed the last due GSTR-3B and meets the portal's other conditions. [GST portal QRMP eligibility](https://tutorial.gst.gov.in/userguide/returns/FAQs_change_profile.htm) · [QRMP advisory](https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf) |
| GSTR-3B deadline | Ordinarily the 20th of the following month for monthly filers and the 22nd or 24th of the month after the quarter for QRMP, according to the principal place of business. Check period-specific extensions. [GST portal QRMP advisory](https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf) |
| GSTR-1 deadline | Ordinarily the 11th of the following month for monthly filers and the 13th of the month after the quarter for QRMP. Check period-specific extensions. [GST portal GSTR-1 instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm) · [QRMP advisory](https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf) |
| Registration | Apply sections 22 and 24 with the applicable location, activities, exemptions and compulsory registration rules. Optional rule 14A and its B2B output-tax limit are separate from turnover thresholds. [CGST Act ss 22 and 24](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [Notification 18/2025](https://egazette.gov.in/WriteReadData/2025/267302.pdf) |
| E-invoicing | Confirm whether the taxpayer is in the notified class, including turnover above INR 5 crore and applicable exclusions. The current threshold applies from 1 August 2023. [Notification 10/2023](https://www.gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf) |
| E-way bill | Check rule 138 and the applicable exceptions and state notifications before treating a movement as reportable. [GST e-way bill portal](https://ewaybillgst.gov.in/) |

| GSTIN format | 15-digit: 2 state code + 10 PAN + entity code + Z + checksum |
| Contributor | Open Accounting Skills Project |
| Validated by | Deep research verification, April 2026 |
| Validation date | April 2026 |

**Key GSTR-3B tables**

| Table | Meaning |
| --- | --- |
| 3.1(a) | Ordinary taxable outward supplies for which the supplier accounts for GST. Separate Table 3.1.1 supplies |
| 3.1(b) | Outward taxable supplies (zero-rated) -- exports + SEZ supplies |
| 3.1(c) | Other outward supplies (nil-rated, exempted) |
| 3.1(d) | Inward supplies (liable to reverse charge) -- RCM purchases |
| 3.1(e) | Non-GST outward supplies |
| 3.1.1 | For notified section 9(5) supplies, the registered supplier reports taxable value in 3.1.1(ii) and the operator owing the tax reports in 3.1.1(i). Use the separate 3.1(d) row for the taxpayer's inward supplies subject to reverse charge. [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm) |
| 3.2 | Inter-state supplies to unregistered persons, composition taxpayers, UIN holders |
| 4(A) | ITC Available -- imports, RCM, ISD, other ITC |
| 4(B) | ITC Reversed -- Rule 42/43 reversals, others |
| 4(C) | Net ITC Available -- 4(A) minus 4(B) |
| 4(D) | Other ITC details, including section 16(4) time-barred and place-of-supply restricted amounts in 4(D)(2). Use 4(B)(1) for permanent reversals such as blocked section 17(5) amounts included in 4(A). [CBIC Circular 170/02/2022](https://cbic-gst.gov.in/pdf/Circular-170-02-2022-GST.pdf#page=3) |
| 5.1 | Interest and late fee payable |
| 6.1 | Tax payment -- IGST, CGST, SGST -- cash + ITC utilization |

**Key GSTR-1 tables**

| Table | Meaning |
| --- | --- |
| 4A/4B | Ordinary B2B invoices, with the separate reverse-charge designation where applicable |
| 6B/6C | Supplies to SEZ and deemed exports respectively |
| 5 | Taxable inter-state supplies to unregistered buyers with invoice value over INR 1 lakh (B2C Large from the August 2024 return period) |
| 7 | Taxable intra-state supplies to unregistered buyers and taxable inter-state supplies to unregistered buyers with invoice value at or below INR 1 lakh (rate-wise from the August 2024 return period) |
| 6A | Exports (with payment / without payment of tax) |
| 8A/8B/8C/8D | Nil-rated, exempted, and non-GST supplies |
| 9A/9B | Use the correct prior-invoice amendment or credit and debit note tile for the underlying supply |
| 11A/11B | Advances and their adjustment, where taxable |
| 12 | HSN-wise summary of outward supplies |
| 14(b) | Registered supplier reporting on notified supplies for which the operator pays GST under section 9(5). Report the appropriate net summary. [GST portal Tables 14 and 15 advisory](https://tutorial.gst.gov.in/downloads/news/updated_advisory_new_table1415_cr23892_sj_10.01.2024.pdf#page=1) |

Use the threshold applicable to the return period. Up to July 2024, the boundary for the inter-state split was INR 2.5 lakh. [Notification 12/2024–Central Tax, rule 59(4)](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf#page=5) · [GST portal instructions, Tables 5 and 7](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)

**When evidence is missing**

Hold the affected return line and request the invoice or transaction facts. A merchant label, cash movement or counterparty address alone cannot establish a rate, refund, GSTIN, place of supply, reverse charge or entitlement to credit. Apply the statutory place-of-supply and ITC tests to the actual transaction. [IGST Act ss 7–13](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [CGST Act ss 16–17](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf)

**Red flag thresholds -- country slot values for reviewer brief**

| Threshold | Value |
| --- | --- |
| HIGH single-transaction size | INR 5,00,000 |
| HIGH tax-delta on a single conservative default | INR 25,000 |
| MEDIUM counterparty concentration | >40% of output OR input |
| MEDIUM conservative-default count | >4 across the return |
| LOW absolute net GST position | INR 10,00,000 |

## Section 2 -- Required inputs and refusal catalogue

### Required inputs

Confirm the GSTIN, registration type, filing frequency and return period against the GST portal. Obtain the sales and purchase registers, supporting invoices, GSTR-2B, applicable import or export documents, and any prior return that affects the period. Reconcile bank and processor activity to the registers.

A bank statement alone can identify transactions for follow-up. Hold the affected return rows until the supply, party, tax head and eligibility are established. [GST portal GSTR-1 instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### India-specific refusal catalogue

If any trigger fires, stop, output the refusal message verbatim, end the conversation. Refusal is a safety mechanism.

- **R-IN-1 -- Composition scheme taxpayer** — Trigger: client is registered under composition scheme (Sec 10), or mentions CMP-08, GSTR-4, or turnover below INR 1.5 crore with simplified filing. Message: "Composition scheme taxpayers file GSTR-4 (annual) and CMP-08 (quarterly challan), not GSTR-3B/GSTR-1. They cannot claim ITC, cannot make inter-state supplies, and pay tax at flat rates (1% for traders/manufacturers, 5% for restaurants, 6% for service providers). This skill covers regular taxpayers only. Please use a qualified GST practitioner for composition scheme returns."
- **R-IN-2 -- Multi-state registration** — Trigger: client has GSTINs in more than one state and asks to consolidate or cross-credit. Message: "Each state GSTIN is a separate taxpayer under GST law. Cross-state ITC utilization is not permitted. This skill handles a single GSTIN filing only. If you need to file for multiple GSTINs, process each separately. For ISD (Input Service Distributor) cross-charge scenarios, please use a qualified CA/GST practitioner."
- **R-IN-3 -- SEZ supplies (as supplier to SEZ)** — Trigger: client makes supplies to SEZ units or developers and asks about zero-rating, LUT filing, or refund of accumulated ITC specific to SEZ. Message: "SEZ supply documentation (endorsed invoices, SEZ authority endorsement, LUT/bond filing) requires fact-specific verification beyond this skill. Please use a qualified GST practitioner for SEZ supply compliance."
- **R-IN-4 -- E-commerce operator (TCS obligations)** — Trigger: client operates an e-commerce platform and must collect TCS under Sec 52, or is a supplier through e-commerce with specific compliance obligations. Message: "E-commerce operators have TCS collection, GSTR-8 filing, and platform-level compliance obligations that are outside the scope of this skill. Please use a qualified GST practitioner."
- **R-IN-5 -- Input Service Distributor (ISD)** — Trigger: client is registered as an ISD or needs to distribute common input services across multiple GSTINs. Message: "ISD distribution requires proportional credit allocation across GSTINs under CGST Rules. This skill covers single-GSTIN regular taxpayers only. Please use a qualified CA/GST practitioner for ISD compliance."

## Section 3 -- Invoice checks by transaction type

Use statement patterns as prompts to obtain source documents. Check the contract, taxable value, supply classification, date, invoice tax heads and GSTIN before including a line in a return.

### 3.1 Banks and payment processors

Split gross sales, processor charges, tax and settlement movements using settlement reports and invoices. Separate loan principal and interest from taxable processing or account charges. Check the actual fee and the interest exemption rather than classifying all bank charges as exempt. [CBIC rates and exemptions](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)

### 3.2 Government payments and employment

Separate tax remittances from charges for an actual licence, rent or service. Government and local authority services can require exemption or reverse-charge checks. Employee services to the employer in the course of employment fall within Schedule III item 1. Confirm employment before excluding a payment. [CGST Act s 9 and Schedule III](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf)

### 3.3 Telecom, electricity, water and fuel

Check each billed line. Separate the supply of electricity or fuel from separately charged services. For petroleum crude, high-speed diesel, motor spirit (petrol), natural gas and aviation turbine fuel, sections 9(2) and 5(2) require a notified start for the GST levy. Confirm the applicable period and the tax on any separately identified service. Pipeline transportation is a separate service entry, and a rate for it does not establish GST on a sale of natural gas. [CGST Act s 9(2)](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [IGST Act s 5(2)](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [CBIC service rates](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)

Electrical energy under HSN 2716 00 00 is exempt under entry 111 of Notification 10/2025 from 22 September 2025. Check the exemption for transmission or distribution by a utility. The separate exemption for specified ancillary services to consumers began on 10 October 2024. The 06/2025 rate amendments align its wording with transmission or distribution from 16 January 2025. Use entry 25A for central and Union territory tax and entry 26A for integrated tax. Keep the actual invoice and refer a disputed charge. [September 2025 exemptions](https://egazette.gov.in/WriteReadData/2025/266210.pdf) · [Notification 08/2024](https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-08-2024.pdf) · [Circular 234/28/2024](https://gstcouncil.gov.in/sites/default/files/2024-10/cir-cgst-234-2024.pdf#page=5) · [Notification 06/2025 Central Tax (Rate)](https://egazette.gov.in/WriteReadData/2025/260280.pdf#page=17) · [Integrated Tax (Rate)](https://egazette.gov.in/WriteReadData/2025/260280.pdf#page=19) · [Union Territory Tax (Rate)](https://egazette.gov.in/WriteReadData/2025/260280.pdf#page=21)

### 3.4 Insurance

Qualifying individual life and health insurance and specified related reinsurance are exempt from 22 September 2025. Check the actual policy and whether it meets the individual policy exemption. Treat group policies separately and apply the blocked-credit rules to any GST charged. [September 2025 services and exemptions Gazette](https://egazette.gov.in/WriteReadData/2025/266220.pdf#page=53) · [CGST Act s 17(5)](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf)

### 3.5 Domestic and imported digital services

Identify the contracting entity and check whether the service is a domestic supply, import of services or an overseas supplier's OIDAR supply to a non-taxable online recipient. A foreign merchant name or absence of an Indian GSTIN alone cannot resolve liability. Check the current section 2 definitions and section 14 before classifying an unregistered recipient. For a taxable import of services on which the registered recipient owes GST, record output in 3.1(d) and eligible credit, after paying the reverse charge, in 4(A)(2). [IGST Act ss 2, 5 and 14](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### 3.6 Travel and hotel accommodation

Check the fare class, actual supplier, underlying transport and any separate agency fee. The passenger air transport schedule has separate economy and other-than-economy entries. International travel requires its own place-of-supply and exemption check.

From 22 September 2025, hotel accommodation at a taxable value of INR 7,500 or less per unit per day or equivalent is in the 5% entry. The accommodation entry above that amount is 18%. From 1 November 2026, a supplier using the 5% entry may claim otherwise eligible credit for accommodation procured from another accommodation supplier. Where the input IGST rate exceeds 5%, the credit is capped at 5% of the input service's taxable value. Apply the corresponding central and State or Union territory provisions to a split-tax invoice. Other inputs remain subject to the 5% entry's restrictions. [CBIC heading 9963](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html) · [September 2025 rate amendment](https://egazette.gov.in/WriteReadData/2025/266220.pdf) · [November 2026 Gazette, Notification 06/2026](https://egazette.gov.in/WriteReadData/2026/277456.pdf)

### 3.7 Restaurant and delivery services

Classify restaurant service by the legal definition of specified premises for the period. Restaurant service outside specified premises falls in the 5% entry. From 1 November 2026, the supplier's otherwise eligible credit exception covers restaurant service procured from another restaurant service supplier outside specified premises. Check the separate specified-premises entry and any valid premises declaration. [September 2025 rate schedule](https://egazette.gov.in/WriteReadData/2025/266220.pdf) · [Notification 06/2026 Central Tax (Rate)](https://egazette.gov.in/WriteReadData/2026/277456.pdf#page=6) · [Integrated Tax (Rate)](https://egazette.gov.in/WriteReadData/2026/277456.pdf#page=14) · [Union Territory Tax (Rate)](https://egazette.gov.in/WriteReadData/2026/277456.pdf#page=23)

From 1 November 2026, the 5% delivery entry applies to qualifying delivery supplied through an operator by a supplier who is not liable to register under section 22(1), or delivery in relation to goods supplied through an operator. It excludes the preceding postal or courier entries and disallows the delivery supplier's input tax credit for the service. Identify separately who owes the GST under the applicable operator-liability notification. [November 2026 Gazette, Notifications 06/2026 and 09/2026](https://egazette.gov.in/WriteReadData/2026/277456.pdf)

The rate condition on a restaurant or delivery supplier is separate from the purchaser's eligibility. For a meal invoice, check section 17(5)(b), including any applicable onward-supply or employer obligation exception. [CGST Amendment Act 2018 s 9](https://www.gstcouncil.gov.in/sites/default/files/2024-03/annexure-3_cgst-amendment-act_2018.pdf#page=3)

### 3.8 Professional services and rent

Check the service and the parties before choosing forward or reverse charge. Legal services, director services and rent each have separate conditions. Verify the date, supplier and recipient registration and relevant exemption or notification. Refer property rent and transactions with an insufficient document trail. [CGST Act s 9](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [CBIC rates and exemptions](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)

## Section 4 -- Worked examples

These are hypothetical invoice classifications for a regular single-GSTIN business. Use the established tax facts in each example.

### Example 1 -- Taxable import of software services

The invoice and contract establish a taxable import on which the registered recipient owes IGST under reverse charge. The established taxable value is INR 1,000 and the applicable rate is 18%. Report INR 180 in 3.1(d) and pay it from the electronic cash ledger. Record the eligible INR 180 in 4(A)(2) only after payment and after the normal credit conditions are satisfied. [IGST Act s 5](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### Example 2 -- Domestic software invoice

An eligible supplier invoice establishes an inter-State supply with INR 20,000 taxable value and INR 3,600 IGST, for INR 23,600 total. Reconcile the invoice to GSTR-2B and check the credit conditions. Where all conditions are met, post the INR 3,600 to other eligible credit in 4(A)(5). [IGST Act ss 7–13](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### Example 3 -- Ordinary restaurant meal bought through an operator

An itemised January 2026 invoice identifies INR 1,000 for restaurant service outside specified premises and INR 50 GST. The notified operator accounts for GST on the restaurant service in this example. The purchaser is a software consultant using the meal for a meeting, with no exception to section 17(5)(b), so the purchaser claims no ITC. Apply the separate delivery rules only when the invoice includes that service. [September 2025 rate schedule](https://egazette.gov.in/WriteReadData/2025/266220.pdf) · [CGST Act s 17(5)(b)](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf)

### Example 4 -- Advocate's invoice subject to reverse charge

The recipient is a business entity outside the legal-services exemption. The invoice and place of supply establish an intra-State taxable legal service of INR 50,000 at 18%. Report INR 4,500 CGST and INR 4,500 SGST in 3.1(d). Pay INR 9,000 through the cash ledger. Claim eligible domestic reverse-charge credit in 4(A)(3) only after payment and the other conditions are satisfied. [CGST Act ss 9 and 16](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### Example 5 -- Documented business air travel

A qualifying domestic economy ticket shows INR 5,000 taxable value and INR 250 GST. The trip is for business and the ticket establishes the correct recipient and tax heads. Claim other eligible credit in 4(A)(5) only after the invoice and statutory conditions are satisfied. A holiday travel benefit to an employee needs the separate section 17(5)(b) check. [September 2025 services rate schedule](https://egazette.gov.in/WriteReadData/2025/266220.pdf) · [CGST Act ss 16 and 17](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf)

### Example 6 -- Passenger car bought by a consultant

The invoice shows an ordinary 5-seat passenger car. The consultant neither supplies such vehicles nor transports passengers or gives driving instruction. The section 17(5)(a) passenger vehicle credit block applies. Keep the tax shown by the invoice and do not claim it as ITC. [CGST Amendment Act 2018 s 9](https://www.gstcouncil.gov.in/sites/default/files/2024-03/annexure-3_cgst-amendment-act_2018.pdf#page=3)

## Section 5 -- Tier 1 classification rules (compressed)

Each rule states the legal source and the GSTR-3B table mapping. Apply silently if the data is unambiguous.

### 5.1 Applicable rate and tax heads

Use the published rate entry for the actual supply and date, including transitional rules when the rate changes between invoice, supply and payment. The September 2025 schedules and later amendments are the starting point. Determine supplier location and statutory place of supply before assigning IGST or split tax. [CGST Act ss 9 and 14](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [IGST Act ss 7–13](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [Goods schedule](https://egazette.gov.in/WriteReadData/2025/266209.pdf) · [Services schedule](https://egazette.gov.in/WriteReadData/2025/266220.pdf)

### 5.2 CGST and SGST or UTGST versus IGST

For ordinary domestic supplies compare the supplier's location with the place of supply determined under the applicable IGST Act rule. A recipient's GSTIN or address alone does not determine the result. Check the separate rules for goods, services, imports and SEZ supplies. [IGST Act ss 7–13](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile)

### 5.3 Import of services

Check the supplier and recipient locations and statutory place of supply. Apply the applicable charging notification and recipient status, including the separate OIDAR rules. Once a taxable reverse-charge obligation is confirmed, report and pay it as set out in Section 5.4. [IGST Act ss 2, 5 and 14](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile)

### 5.4 Reverse charge and import credit

Identify the notified category and confirm the supplier, recipient and any exemption. Use 3.1(d) and the electronic cash ledger for reverse-charge liability. Enter eligible credit on imported services in 4(A)(2), eligible domestic reverse charge in 4(A)(3) and eligible import-of-goods tax in 4(A)(1). Keep the payment and credit conditions separate. [CGST Act ss 9 and 16](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### 5.5 E-invoicing

From 1 August 2023, the general threshold for the notified class is aggregate turnover exceeding INR 5 crore in any relevant preceding FY from 2017-18 onwards. Check notified exclusions and document scope before using the Invoice Registration Portal. From 1 April 2025 the IRP applies a 30-day reporting window to the affected documents for businesses with annual aggregate turnover of at least INR 10 crore. [Notification 10/2023](https://www.gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf) · [IRP advisory](https://einvoice6.gst.gov.in/content/revised-time-limit-for-e-invoice-reporting-for-businesses-with-aato-of-%E2%82%B910-crores-above/)

### 5.6 ITC conditions and time limit

Check the eligible invoice or debit note, receipt, required supplier reporting to the recipient, any communicated credit restriction, payment of tax and filing of the recipient return. Reconcile GSTR-2B and the invoice. A matching GSTR-2B entry alone does not establish entitlement. [CGST Act s 16](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

Under section 16(4), the ordinary last date to take eligible invoice or debit-note credit is the earlier of 30 November after the relevant financial year and the date of furnishing its annual return. Check sections 16(5) and (6) separately for affected historical or cancelled-registration cases. [CBIC Circular 237/31/2024, section 16 time limits](https://gstcouncil.gov.in/sites/default/files/2024-10/circular-no-237-2024.pdf#page=1)

Check the statutory 180-day supplier-payment rule for ordinary purchases, including the proportionate reversal or payment and reclaim conditions. The current proportionate rule applies from 1 October 2022. Reverse-charge supplies are excepted from that supplier-payment rule. [CGST Act s 16](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [Notification 26/2022, rule 37](https://www.gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf#page=2)

### 5.7 Blocked and mixed-use credits

Apply section 17(5) to the actual acquisition. The ordinary passenger-vehicle block is for motor vehicles for transporting persons with approved seating capacity of 13 or fewer, including the driver, subject to the statutory onward supply, passenger transport and training exceptions. Check food, catering, health, insurance, employee benefits, personal use, gifts and immovable property against their own exceptions. Apply the business-use and exempt-supply apportionment rules separately. [CGST Act s 17](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [CGST Amendment Act 2018 s 9](https://www.gstcouncil.gov.in/sites/default/files/2024-03/annexure-3_cgst-amendment-act_2018.pdf#page=3)

### 5.8 ITC utilisation order

Use IGST credit first for IGST and then apply any balance to CGST and SGST or UTGST in either order. Exhaust IGST credit before using other credit. Apply each local credit against its own tax head first, then eligible IGST as prescribed. CGST credit cannot pay SGST or UTGST and State or Union territory credit cannot pay CGST. Use the cash ledger for reverse charge. [CBIC Circular 98/17/2019 and rule 88A](https://cbic-gst.gov.in/pdf/Circular-98-17-2019-GST.pdf#page=2)

### 5.9 Common credit and reversals

Identify exclusive business, exempt and non-business amounts before apportioning common credit under rules 42 and 43. Verify the period, formula inputs and annual true-up. Refer complex reversals and allocation rather than applying one percentage to all credit. [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### 5.10 Filing and payment

Use the ordinary dates in Section 1 and confirm the actual period, any notification extending it and the GST portal status. For late filing, late payment or wrong credit, determine separate interest and fee amounts from current statutory limits, waivers, the affected period and the portal. Hold contested or historical amounts for review rather than carrying over a generic rate or cap. [GST portal GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)

### 5.11 Exports and SEZ

Keep the evidence for a qualifying export or supply for authorised operations. Check the section 16 route, relevant LUT, declarations and refund conditions. For periods from 1 October 2023, check the notified categories and exclusions before using the route with payment of IGST and refund. For a qualifying export use GSTR-1 Table 6A and the zero-rated row of GSTR-3B. Review the separate SEZ routing where applicable. [IGST Act s 16](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile) · [Notification 05/2023 and related amendments](https://www.gstcouncil.gov.in/sites/default/files/gst-knowledge/Recent-Amendment.pdf#page=46) · [GSTR-1 portal instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)

### 5.12 E-way bills and invoice codes

Check rule 138 against the consignment, route, movement and state exceptions, and use the effective validity rules. Confirm the HSN or SAC classification and the notification for invoice digit requirements before preparing the return. [GST e-way bill portal](https://ewaybillgst.gov.in/) · [GSTR-1 portal instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)

### 5.13 Compensation cess and other levies

Check the classification and period against the operative rate and cess notifications. Treat tobacco transitions, compensation cess, fuel levies and other sector-specific charges as separate determinations. [September 2025 Gazette](https://egazette.gov.in/WriteReadData/2025/266209.pdf)

### 5.14 QRMP and IFF

An eligible QRMP taxpayer files GSTR-1 and GSTR-3B quarterly. For the first 2 months of the quarter use PMT-06 for the applicable deposit by the 25th of the following month. The optional IFF is for eligible B2B details in those 2 months, ordinarily by the 13th of the following month. Avoid reporting the same invoice twice in the quarterly GSTR-1. [GST portal QRMP advisory](https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf)

### 5.15 Optional rule 14A registration

From 1 November 2025, the optional rule 14A route has a limit of INR 2.5 lakh per month on output tax on supplies to registered persons. Include central, State or Union territory and integrated tax and any applicable compensation cess in that total. Check the separate eligibility, Aadhaar and same-PAN conditions before using it. [Notification 18/2025](https://egazette.gov.in/WriteReadData/2025/267302.pdf) · [GST portal GSTR-1 instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)

## Section 6 -- Tier 2 catalogue (compressed)

For each ambiguity type: pattern, why the bank statement is insufficient, conservative default, question for the structured form.

### 6.1 Vehicle costs (petrol/diesel)

Use the itemised invoice to distinguish petrol or high-speed diesel from separately billed supplies and services. Section 9(2) requires a notified start for the GST levy on supplies of those fuels. Commercial use on its own does not create GST credit on the fuel. Check the invoice, actual use and the applicable credit rules for any other charge. [CGST Act s 9(2)](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf#page=13)

### 6.2 Meals and deliveries

Obtain the invoice and separate food, delivery and other charges. Establish who accounted for tax and whether the recipient has a statutory credit exception. See Section 3.7.

### 6.3 Rent and utilities

Obtain the lease, invoice and recharge details. Separate supply of property from utility or service charges and verify GST or reverse charge by supplier, recipient and effective period before assigning credit.

### 6.4 Mixed personal and business purchases

Obtain an evidenced use allocation. Apply the credit exclusions and business or exempt-use rules before entering credit. Hold an unsupported amount. [CGST Act ss 16–17](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf)

### 6.5 Mixed B2B/B2C sales (GSTIN determination)

Verify the buyer’s status and GSTIN from the invoice and registration evidence. For an ordinary taxable inter-state sale to an unregistered buyer, report invoice values over INR 1 lakh in Table 5 and values at or below it in Table 7 from the August 2024 return period. Use Table 7 for ordinary taxable intra-state sales to unregistered buyers. Hold the classification when registration or place of supply is unresolved. [Notification 12/2024–Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf#page=5) · [GST portal instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)

### 6.6 Inter-state vs intra-state (counterparty location)

Request the invoice, supplier location and the transaction facts needed to determine the statutory place of supply. For ordinary domestic supplies the comparison is between the supplier’s location and that place of supply. Confirm exceptions such as SEZ supplies. Hold the affected return line until the tax head is established. [IGST Act ss 7–13](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile)

### 6.7 Services from abroad

Obtain the supplier invoice, contracting entity and recipient registration details. Determine the location and nature of supply and verify the applicable import or OIDAR rules before assessing liability. Hold the line while the material facts are missing. [IGST Act ss 2, 5 and 14](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile)

## Section 7 -- Excel working paper template (India-specific)

### Sheet "Transactions"

Columns:
- A: Date
- B: Counterparty / Description
- C: Debit/Credit indicator
- D: Gross amount (INR)
- E: Net amount (INR)
- F: GST amount (INR)
- G: Applicable GST rate or classification from the verified invoice and law
- H: Tax type (CGST+SGST / IGST / RCM-IGST / RCM-CGST+SGST / Nil / Excluded)
- I: GSTR-3B table reference (3.1(a), 3.1(b), 3.1(c), 3.1(d), 4(A), 4(D), Excluded)
- J: GSTR-1 table reference (4A, 5A, 7, 6A, 8A, Excluded)
- K: Default? (Y/N)
- L: Question / Notes

Use blank for excluded transactions in columns G-J.

### Sheet "GSTR-3B Summary"

One row per table. Column A = table number, Column B = description, Column C = taxable value, Column D = IGST, Column E = CGST, Column F = SGST.

```
| 3.1(a) | Outward taxable (other) | =SUMIFS(...) | ... |
| 3.1(b) | Outward taxable (zero-rated) | =SUMIFS(...) | ... |
| 3.1(c) | Other outward (nil/exempt) | =SUMIFS(...) | ... |
| 3.1(d) | Inward (reverse charge) | =SUMIFS(...) | ... |
| 4(A)   | ITC Available | =SUMIFS(...) | ... |
| 4(B)   | ITC Reversed | =SUMIFS(...) | ... |
| 4(C)   | Net ITC | =4(A)-4(B) | ... |
| 4(D)   | Other ITC details, including time or place-of-supply restrictions | =SUMIFS(...) | ... |
```

### Sheet "Tax Computation"

```
Output tax liability:
  IGST payable on outward supplies = [from 3.1(a) IGST column]
  CGST payable = [from 3.1(a) CGST column]
  SGST payable = [from 3.1(a) SGST column]
  Track RCM separately (IGST/CGST/SGST) = [from 3.1(d)], payable via cash ledger

Less: ITC utilized (per utilization order in Section 5.8):
  IGST credit applied to IGST, then remaining balance to CGST and SGST or UTGST in either order
  CGST credit applied -> CGST -> IGST
  SGST credit applied -> SGST -> IGST

Cash payable = balance of forward-charge liability after eligible credit + reverse-charge liability
```

### Color and formatting conventions

Blue for hardcoded values from bank statement (columns A-D). Black for formulas. Green for cross-sheet references. Yellow background for any row where Default? = "Y". Red text for any blocked ITC row (Sec 17(5)).

### Mandatory recalc step

After building the workbook, run:

```bash
python /mnt/skills/public/xlsx/scripts/recalc.py /mnt/user-data/outputs/india-gst-<period>-working-paper.xlsx
```

Check the JSON output. If `status` is `errors_found`, fix the formulas and re-run.

## Section 8 -- Indian bank statement reading guide

Follow the universal exclusion rules, plus these India-specific patterns.

### HDFC Bank statement format

Typical CSV columns: Date, Narration, Chq/Ref No, Value Dt, Withdrawal Amt, Deposit Amt, Closing Balance. Date format: DD/MM/YY or DD/MM/YYYY. Narration field contains the counterparty info -- often cryptic: "NEFT/RTGS/IMPS-[IFSC]-[Sender name]", "UPI-[UPI ID]-[Name]", "POS [Merchant]-[Terminal ID]", "ATM-SELF", "BIL/ONL/[Biller name]".

**HDFC narration parsing rules:**
- `NEFT-UTIB0000XXX-JOHN DOE` -> payment to/from John Doe via Axis Bank
- `UPI-rajesh@okhdfcbank-RAJESH KUMAR` -> UPI payment to/from Rajesh Kumar
- `POS 123456789012 AMAZON` -> card purchase at Amazon
- `BIL/ONL/AIRTEL` -> online bill payment to Airtel
- `INT.PD` -> interest paid (exclude)
- `CHG-GST` or `SERVICE CHARGES` -> request the bank fee statement or invoice and verify tax and credit

### SBI statement format

Typical columns: Txn Date, Value Date, Description, Ref No/Cheque No, Debit, Credit, Balance. Description format: "INB/NEFT/[Ref]-[Name]", "ATM/SELF/[Branch]", "UPI/[ID]/[Name]", "SI-[Standing Instruction]".

### ICICI Bank statement format

Typical columns: S No, Value Date, Transaction Date, Cheque Number, Transaction Remarks, Withdrawal Amount (INR), Deposit Amount (INR), Balance (INR). Remarks format: "NEFT-[IFSC]-[Name]", "UPI/[Ref]/[Name]", "MMT/IMPS/[Ref]/[Name]", "POS/[Merchant]/[Location]".

### Common patterns across all Indian bank statements

**UPI payments:** Most common. Format varies but always contains "UPI" and a UPI ID or reference. The counterparty name is usually extractable. UPI to individuals without GSTIN -> likely personal or unregistered supplier -> Tier 2 question needed.

**NEFT/RTGS/IMPS:** Payment method and bank routing clues. Obtain the underlying invoice or contract to identify the transaction.

**Card transactions (POS/online):** Merchant name is embedded but often truncated. "AMAZON", "FLIPKART", "SWIGGY" are recognizable. "POS 4XXXXX" with no name -> ask client.

**Standing instructions (SI/ECS/NACH):** Recurring debits for EMI, insurance, subscriptions. Pattern: "ECS/NACH-[Mandate]-[Payee]". Common: LIC (insurance), HDFC HOME LOAN (EMI), SIP (mutual fund).

**Internal transfers and exclusions:**
- Own-account transfers between savings/current accounts: "TRF-OWN", "SELF TRANSFER", "FD CREATION"
- Mutual fund SIPs: "BSE-MF-[Fund name]" -> investment, exclude
- FD maturity/creation: "FD-[number]" -> exclude
- ATM self-withdrawal: "ATM-SELF", "ATM WDL" -> exclude as drawing

**Refunds and reversals:** "REVERSAL", "REFUND", "RETURN-NEFT". Trace the original invoice and distinguish a bank-only correction from a tax credit note or prior-return amendment. Check the applicable GST periods and portal process.

**Salary credits (if client has employees):** "PAYROLL", "SALARY-[month]", outgoing to multiple individuals on same date. Exclude -- not a supply (Schedule III).

**Loan disbursement/repayment:** "LOAN DISB", "EMI-[Account]". Exclude -- not a supply.

**Foreign currency transactions:** Some banks show forex in narration: "FCY-USD-[amount]". Confirm the applicable GST valuation and exchange-rate basis for the supply. Record the rate and evidence in the workbook.

## Section 9 -- Onboarding fallback (only when inference fails)

Use the questionnaire to confirm filing period, registration and any material facts missing from authoritative records. Treat narration and bank profile details as prompts to verify.

### 9.1 Legal name and GSTIN

Inference rule: GSTIN sometimes appears in payment descriptions, especially in NEFT narrations. Extract and validate the 15-digit format (2 state code + 10 PAN + entity code + Z + checksum). Fallback question: "What is your GSTIN? (15-digit alphanumeric, e.g. 27AAPFU0939F1Z5)"

### 9.2 Registration type

Inference rule: if client is asking for GSTR-3B/GSTR-1, they are regular (non-composition). If they mention CMP-08 or GSTR-4 -> R-IN-1 refuses. Fallback question: "Are you a regular GST taxpayer or under the composition scheme?"

### 9.3 State of registration

Inference rule: first two digits of GSTIN. Confirm against the actual registration and invoice. Fallback question: "Which state is your GST registration in?"

### 9.4 Filing period and frequency

Check the GST portal for the assigned period and filing frequency. Fallback question: "Which period does this cover? Are you a monthly filer or quarterly (QRMP)?"

### 9.5 Business activity

Inference rule: counterparty mix, sales descriptions, HSN/SAC on invoices. IT/software, consulting, trading, manufacturing are recognizable from transaction patterns. Fallback question: "In one sentence, what does the business do?"

### 9.6 Inter-state supplies

Inference rule: if outward payments or receipts involve GSTINs from different states or IGST appears on invoices. Fallback question: "Do you make sales to buyers in other states? If so, which states?"

### 9.7 Exports

Verify the export conditions, relevant receipt evidence and documents supporting the invoice. Fallback question: "Do you export goods or services? If so, do you have a Letter of Undertaking (LUT) filed for this financial year?"

### 9.8 Reverse charge purchases

Inference rule: payments to advocates, GTA, foreign services, directors. Fallback question: "Do you receive any services from advocates, goods transport agencies, or foreign suppliers? Do you have non-employee directors?"

### 9.9 E-invoicing applicability

Inference rule: aggregate turnover from prior year GSTR-9 or from client's stated turnover. Fallback question: "Has your aggregate turnover exceeded INR 5 crore in any financial year since 2017-18?"

### 9.10 ITC brought forward

Inference rule: not inferable from a single period statement. Always ask. Question: "Do you have any ITC balance carried forward from the previous period? (IGST, CGST, SGST amounts separately)"

## Section 10 -- Reference material

### Validation status

Version 2.1 covers ordinary FY 2026-27 return preparation as checked on 1 December 2026. Apply the relevant effective dates and retain the existing accountant record. The new filing, rate and classification changes await practitioner review.

### Sources

- [CGST Act 2017](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) · [IGST Act 2017](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile)
- [GSTR-1 instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm) · [GSTR-3B instructions](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm) · [QRMP advisory](https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf)
- [September 2025 goods Gazette](https://egazette.gov.in/WriteReadData/2025/266209.pdf) · [September 2025 services Gazette](https://egazette.gov.in/WriteReadData/2025/266220.pdf) · [November 2026 Gazette](https://egazette.gov.in/WriteReadData/2026/277456.pdf)

### Known gaps

- Verify classification, state rules and actual registration, extension and interest or late-fee notices for the transaction and period. The guide covers ordinary single-GSTIN return preparation.
- Check disputed or specialist place-of-supply and refund cases, inter-State exceptions, property, composite supplies, operator liability, exempt or mixed-use credit and sector-specific cess separately.
- Refer composition, multi-GSTIN, input service distributor, SEZ and specialist operator returns. Obtain practitioner review for the new filing, rate and classification changes.

### Change log

- **v2.1 (December 2026):** Reconciled ordinary GSTR-1 and GSTR-3B filing, selected rate changes and reverse-charge reporting with the 2026 primary sources. Retained accountant attribution.

- **v2.0 (April 2026):** Full rewrite to Malta v2.0 architecture. Quick reference with GSTR-3B/GSTR-1 table structure moved to top (Section 1). Supplier pattern library added with 12 sub-tables covering Indian banks, government, telecom, insurance, SaaS, non-resident SaaS, payment processors, travel, restaurants, professional services, rent, salaries (Section 3). Six worked examples from hypothetical HDFC Bank statement (Section 4). Tier 1 rules compressed with post-GST 2.0 rates (Section 5). Tier 2 catalogue with 7 ambiguity types (Section 6). Excel working paper template (Section 7). Indian bank statement reading guide covering HDFC, SBI, ICICI formats (Section 8). Onboarding moved to fallback with inference rules (Section 9). Five India-specific refusals: R-IN-1 (composition), R-IN-2 (multi-state), R-IN-3 (SEZ), R-IN-4 (e-commerce operator), R-IN-5 (ISD).
- **v1.0 (April 2026):** Initial skill. Standalone monolithic document covering CGST/IGST Acts, rate classification, return forms, ITC rules, blocked credits, reverse charge, e-invoicing, e-way bill, composition scheme, edge cases, and test suite. Compiled from deep research verification.

### Before preparing the filing workbook

Verify registration, period, taxable value, tax heads and evidence for each material line. Reconcile invoices, settlements, GSTR-1 and GSTR-2B to the ledgers. Separate the reverse-charge cash liability from recoverable credit. Use the return preview to catch missing facts, blocked credit and duplicate reporting.

End of India GST Return Skill v2.1

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

Use the source guide and recorded validation for the version and period under review.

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
