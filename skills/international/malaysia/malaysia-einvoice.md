---
name: malaysia-einvoice
description: Use this skill whenever asked about Malaysia e-invoicing, MyInvois system, LHDN/LHDNM/IRBM e-invoice, Inland Revenue Board Malaysia, UBL 2.1 for Malaysia, e-invoice mandatory timeline, RM threshold phases, MyInvois portal, MyInvois API, e-invoice validation, digital signature for Malaysian e-invoice, self-billed invoice, consolidated invoice, B2B/B2C/B2G e-invoice Malaysia, or any question about generating, submitting, validating, or troubleshooting Malaysian e-invoices. Also trigger when advising on compliance phases, relaxation periods, exemptions, or technical integration with IRBM. ALWAYS read this skill before touching any Malaysia e-invoice work.
version: 1.1
jurisdiction: MY
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: MUHAMMAD HANIS MAT HUSSIN, CA-53636
review_status: pending_review
depends_on:
  - einvoice-workflow-base
category: invoicing
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malaysia e-invoicing with MyInvois



Apply the HASiL guidance in force for the transaction. This guide uses e-Invoice Guideline 4.8 of 30 August 2026, Specific Guideline 4.9 of 7 September 2026 and the accompanying FAQ. Practitioner review of the amendments remains pending.

## Determine the implementation date

- **Phase dates.** The ordinary phase dates are 1 August 2024 for turnover or revenue above MYR 100 million, 1 January 2025 for above MYR 25 million through MYR 100 million, 1 July 2025 for above MYR 5 million through MYR 25 million and 1 January 2026 for the remaining phase up to MYR 5 million. Check the small-taxpayer exemption, applicable basis period and specific commencement rules before applying those dates. [HASiL implementation timeline](https://www.hasil.gov.my/en/e-invois/pelaksanaan-e-invois-di-malaysia/garis-masa-pelaksanaan-e-invois/) and [Guideline 4.8 s 1.5](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Guideline.pdf#page=13).
- **Small-taxpayer exemption.** The 30 August 2026 guidance generally exempts taxpayers with annual turnover or revenue below MYR 3 million from issuing e-invoices, including self-billed e-invoices. Section 1.6.10 excludes a taxpayer with a non-individual shareholder or equivalent, a holding company of which the taxpayer is a subsidiary, or a related company or joint venture, where the applicable other party has turnover or revenue of at least MYR 3 million. Verify the relationship, measure and period. [Guideline 4.8 ss 1.6.1–1.6.3 and 1.6.10](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Guideline.pdf#page=15) and [HASiL general FAQ](https://www.hasil.gov.my/wp-content/uploads/lhdnm-e-invoice-general-faqs.pdf).
- **Turnover evidence and new business dates.** Use the relevant basis in Guideline 4.8 s 1.5, which normally uses FY 2022 audited statements or the YA 2022 return for established taxpayers and annualises the specified changed year end. For new operations begun in 2023–25 with annual turnover or revenue of at least MYR 3 million, check the 1 July 2026 date. For 2026 onward check the later applicable start at 1 July 2026 or commencement, the related-party exceptions and the first-year or subsequent threshold rules. [Guideline 4.8 s 1.5](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Guideline.pdf#page=13) and [HASiL general FAQ, implementation timeline](https://www.hasil.gov.my/wp-content/uploads/lhdnm-e-invoice-general-faqs.pdf#page=4).
- **Worked threshold transition.** An eligible standalone calendar-year business that began in 2026 with yearly turnover below MYR 3 million and first reaches exactly MYR 3 million in YA 2027 implements e-invoicing on 1 January 2029 under the second-year rule. For the separate 2026 threshold change, qualifying businesses that already implemented under the previous MYR 1 million threshold can stop or continue voluntarily as described in FAQ questions 18–20. Verify actual exemption eligibility and turnover history. [HASiL general FAQ, questions 18–20 and MSME guidance](https://www.hasil.gov.my/wp-content/uploads/lhdnm-e-invoice-general-faqs.pdf).
- **Interim relief.** For covered taxpayers up to MYR 5 million with a 1 January or 1 July 2026 implementation date, the Specific Guideline grants conditional relaxation through 31 December 2027. Section 16 permits consolidation, including specified otherwise non-consolidatable transactions and covered self-billing, on its terms. Apply the section 16.2 requirements and retain proof before relying on the section 16.3 prosecution treatment. [Specific Guideline 4.9 s 16](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Specific-Guideline.pdf#page=123).

## Choose and validate the document

- **Ordinary consolidation.** Where consolidation is permitted and the buyer does not request an individual e-invoice, keep the transaction receipts and submit the monthly consolidation within 7 calendar days after month end. From 1 January 2026, the ordinary rules exclude a single transaction exceeding MYR 10,000 and specified activities from consolidation. Check the separate section 16 relief first when the taxpayer qualifies. [Specific Guideline 4.9 ss 3.6, 3.7 and 16](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Specific-Guideline.pdf#page=19).
- **Self-billing.** The buyer issues a self-billed e-invoice only in the applicable circumstances in Specific Guideline 4.9 s 8.3, which include specified transactions with foreign suppliers. Check the import of goods or services rules, relevant date and validation record under s 10. Apply the ordinary supplier workflow where it governs the transaction. [Specific Guideline 4.9 ss 8 and 10](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Specific-Guideline.pdf).
- **Submission and formats.** Submit through MyInvois Portal or the approved API. For API documents use the applicable UBL 2.1 XML or JSON format and SDK document version. Check party and product identification, the tax category, values, and signature requirements for that version. The validated response carries the identifier used to share and verify the document. [Guideline 4.8 ss 2.3–2.4](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Guideline.pdf#page=18) and [MyInvois SDK document types](https://sdk.myinvois.hasil.gov.my/types/).
- **Correction window.** The buyer may request rejection and the supplier may cancel within 72 hours from validation. The rejection request does not itself cancel the e-invoice. After the window, make the applicable adjustment through a credit note, debit note or refund note e-invoice and preserve both records. [Guideline 4.8 ss 2.3.6 and 2.4.6](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Guideline.pdf#page=25).
- **Records.** Section 82 sets the ordinary 7-year retention period for records of a business, subject to the provision's separate late-return rule. Retain the transaction, electronic invoice, validation response and supporting records required under s 82C(6). Reconcile submitted invoices, adjustments and the returns to the business records. [Income Tax Act 1967 ss 82 and 82C, January 2026 text](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) and [Guideline 4.8 s 2.3.7](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Guideline.pdf#page=27).
- **Enforcement.** Check actual obligations under s 82C, any applicable section 16 relaxation and the offence and enforcement conditions under s 120(1)(d). Preserve issue, receipt, validation and correction evidence before assessing any liability. [Income Tax Act 1967 ss 82C and 120](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) and [Specific Guideline 4.9 s 16](https://www.hasil.gov.my/wp-content/uploads/IRBM-e-Invoice-Specific-Guideline.pdf#page=123).

## Evidence still required

Confirm the taxpayer's start date, basis periods, turnover and ownership links. Verify document type, special sector or cross-border rules, live SDK, signatures, validation, filing and record retention for the actual case. Check any voluntary disclosure, enforcement and practitioner review separately.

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
