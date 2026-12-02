---
name: india-einvoice
description: Use this skill whenever asked about India GST e-invoicing, Invoice Registration Portal (IRP), IRN generation, e-invoice JSON schema, NIC portal, GST INV-01 format, e-invoice threshold, B2B invoice reporting under GST, QR code on invoices, GSTR-1 auto-population, e-way bill integration with e-invoice, or any question about generating, validating, or troubleshooting Indian e-invoices. Also trigger when advising on e-invoice compliance for businesses crossing ₹5 crore turnover, configuring ERP/billing software for IRP integration, or handling IRP rejections. ALWAYS read this skill before touching any India e-invoice work.
version: 1.2
jurisdiction: IN
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: Mayur Deokar
review_status: pending_review
depends_on:
  - einvoice-workflow-base
category: invoicing
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# India GST e-invoicing

> **Accountant-reviewed.** Rates and thresholds reviewed against the cited authorities by **Mayur Deokar** on 2026-06-06; the sign-off is recorded in the frontmatter (`reviewed_by`) and on the roster in `PARTNERS.md`. The verified figures are stated in the sections below with their sources (the separate "Verified rates & thresholds" list that carried them was folded into the body on 2026-09-29). Items the review flagged for clarification are excluded from that sign-off and remain marked in the text.

Check the supplier's turnover, registration and document for FY 2026-27 before submitting it to an Invoice Registration Portal (IRP). The current amendments are pending practitioner review.

## Mandate and reporting dates

- **Mandate threshold.** From 1 August 2023 a registered supplier in the notified class must issue an e-invoice for a covered supply if its aggregate turnover exceeded INR 5 crore in any preceding financial year from FY 2017-18 onward. Exactly INR 5 crore in the only relevant year is below the trigger. A lower current-year turnover does not undo a qualifying prior year. [Notification 13/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-13-central-tax-english-2020.pdf), [Notification 70/2020-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf) and [Notification 10/2023-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf).
- **Compute turnover across the PAN.** Aggregate taxable and exempt supplies, exports and inter-State supplies of persons with the same PAN across India. Exclude GST and cess and the value of inward supplies on which the recipient pays tax under reverse charge. Reconcile the GSTN turnover record to the underlying returns. [CGST Act s 2(6)](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) and [GSTN e-invoice glossary](https://tutorial.gst.gov.in/downloads/news/glossary_on_e_invoicing_v1_1.pdf).
- **Issuer exceptions.** Check the exclusions for an SEZ unit, a government department, a local authority and the persons specified in CGST Rule 54(2), (3), (4) and (4A). Apply the issuer test to an SEZ unit separately from an SEZ developer or a supplier invoicing a registered SEZ customer. A taxable supply to a government body registered solely for TDS can still be covered for an issuer subject to e-invoicing. [Notification 70/2020](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf), [Notification 23/2021-Central Tax](https://gstcouncil.gov.in/node/4309), [CBIC Circular 198/10/2023](https://taxinformation.cbic.gov.in/view-pdf/1003172/ENG/Circulars) and [IRP mandate guidance](https://einvoice6.gst.gov.in/content/einvoice-mandate/).
- **Covered documents.** Report the covered tax invoice, credit note or debit note for supplies to a registered recipient or for exports. The IRP document types are `INV`, `CRN` and `DBN`. Ordinary domestic B2C invoices fall outside this IRN mandate. Check the separate requirements for B2C documentation and any dynamic QR code. [Notification 70/2020](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf) and [GSTN Advisory 543](https://services.gst.gov.in/services/advisoryandreleases/read/543).
- **30-day IRP restriction.** From 1 April 2025 an issuer with AATO of at least INR 10 crore must report a covered invoice, credit note or debit note within the 30-day IRP window. GSTN's example gives 30 April 2025 as the final day for the 1 April 2025 invoice. Issuers below INR 10 crore are outside this advisory's reporting restriction. Apply the ordinary statutory invoicing deadlines and check current portal notices for the actual document. [GSTN Advisory 543 of 5 November 2024](https://services.gst.gov.in/services/advisoryandreleases/read/543).
- **Effect of a missing IRN.** Rule 48(5) treats a covered invoice issued outside Rule 48(4) as invalid as an invoice. Resolve a rejected, duplicate or late record against the actual supply, tax period and supplier documentation. Establish the buyer's credit separately under CGST Act s 16, including the prescribed document and other qualifying conditions. [CGST Rule 48(4) and (5), IRP guide](https://einvoice6.gst.gov.in/content/e-invoice-under-gst-as-per-rule-484-of-cgst-rules-2017/) and [CGST Act s 16](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf).

## Prepare, submit and reconcile

- **Schema and validation.** Format the invoice from the current GST INV-01 JSON schema and IRP master data. Check document date and type, supplier and buyer identifiers where applicable, supply type, place of supply, item classification, line values and invoice totals. Check conditional fields for exports, reverse charge, notes and e-way bills before submission. [GSTN e-invoice glossary](https://tutorial.gst.gov.in/downloads/news/glossary_on_e_invoicing_v1_1.pdf) and [IRP validation rules](https://einvoice6.gst.gov.in/content/validation-rules-for-e-invoicing-that-you-must-take-care-to-avoid-errors/).
- **HSN or SAC on invoices.** From 1 April 2021 the ordinary invoice requirement uses six digits for preceding-year turnover above INR 5 crore and four for up to INR 5 crore, with an exception for invoices issued to unregistered persons in the latter class. Check the classification and the selected portal's current validation for the actual item and period. [Notification 78/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-hindi-2020.pdf) and [CBIC HSN and SAC guidance](https://gstcouncil.gov.in/sites/default/files/2024-02/press_release_hs_code_sac_issue.pdf).
- **Tax values.** Determine the tax head from the supplier location, the statutory place of supply and any special inter-State rule. Apply the notified rate, valuation, discount and cess rules for the item, supply and effective date before reconciling the JSON tax totals. [IGST Act ss 7–13](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile), [CGST Act s 15](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf) and [IRP value validation](https://einvoice6.gst.gov.in/content/validation-rules-for-e-invoicing-that-you-must-take-care-to-avoid-errors/).
- **Submission and confirmation.** Use an authorised IRP with the supported portal, bulk or API route. The IRP validates the payload and returns an invoice reference number (IRN) and signed QR code. The GSTN identifies the supplier GSTIN, financial year, document type and number as the IRN hash inputs. Keep the IRP response and verify the signed record, issuer and document identity. [GSTN e-invoice glossary](https://tutorial.gst.gov.in/downloads/news/glossary_on_e_invoicing_v1_1.pdf), [GSTN e-invoice portal](https://einvoice.gst.gov.in/) and [IRP integration guidance](https://einvoice6.gst.gov.in/content/api-integration/).
- **Corrections.** The IRP cancellation window is 24 hours from IRN generation. Check any linked e-way bill and applicable cancellation rules first. After the window, identify the lawful credit note, debit note, return correction or other route for the actual error and retain both the original and correction records. [IRP cancellation FAQ](https://einvoice6.gst.gov.in/content/faq-powered-by-irisirp/) and [CGST Act s 34](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf).
- **Return reconciliation.** Validated invoice data feed the supplier's GSTR-1. Reconcile them to the sales and credit or debit note ledgers, check the relevant period and tables and resolve discrepancies before filing. Verify the actual e-way bill and purchaser credit workflows separately where applicable. [GSTN e-invoice glossary](https://tutorial.gst.gov.in/downloads/news/glossary_on_e_invoicing_v1_1.pdf) and [GSTN GSTR-1 instructions](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm).
- **Retention.** Keep the required accounts and records for 72 months from the due date of the relevant annual return. Section 36 can require retention until one year after final disposal of specified proceedings or investigation, if later. Keep the payload, IRP response, QR, corrections and return reconciliation with the underlying records. [CGST Act ss 35–36](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf).
- **Compliance consequences.** Check the actual offence, applicable tax and assessment process under CGST Act ss 122 and 125. Issuing an invoice incorrectly and issuing an invoice without an underlying supply are separate cases. Preserve the document, response, notice and supporting facts before estimating a penalty or assuming credit treatment. [CGST Act ss 122 and 125](https://indiacode.nic.in/bitstream/123456789/7771/1/cgst-act.pdf).

## Evidence still required

Confirm payment and filing records, earlier turnover and registration facts, exemptions, classifications, transaction dates and current portal status. Hold API versions and endpoints, field tolerances, specialised documents, unusual GST and e-way bill cases, penalty outcomes and local sign-off until the actual evidence is available.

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
