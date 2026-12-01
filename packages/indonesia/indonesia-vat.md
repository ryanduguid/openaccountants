---
name: indonesia-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for an Indonesia VAT (PPN — Pajak Pertambahan Nilai) return (SPT Masa PPN), handle e-Faktur compliance, or advise on PPN registration and filing in Indonesia. Trigger on phrases like "PPN Indonesia", "Pajak Pertambahan Nilai", "SPT Masa PPN", "e-Faktur", "Faktur Pajak", "PKP registration", "Pengusaha Kena Pajak", or any Indonesia PPN request. ALWAYS read this skill before touching any Indonesia PPN work.
version: 2.2
jurisdiction: ID
tax_year: 2026
last_updated: 2026-12-01
reviewed_by: RILIA PUTRI
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Indonesia VAT

**RILIA PUTRI** reviewed the earlier rates and thresholds on 2026-06-03. The frontmatter and practitioner roster retain that review. The current filing and evidence changes await practitioner review.

Use this guide to prepare ordinary 2026 PPN working papers for a taxable entrepreneur (Pengusaha Kena Pajak or PKP). Check the taxpayer, transaction, actual filing period and form in Coretax.

## Section 1 — Quick reference

| Field | Value |
| --- | --- |
| Tax | PPN (Pajak Pertambahan Nilai) |
| Currency | Indonesian rupiah (IDR) |
| Statutory rate | 12% from 1 January 2025. |
| Ordinary non-luxury transaction covered by PMK 131/2024 | Apply 12% to a tax base of 11/12 of the applicable tax-exclusive selling price, import value or consideration. This is equivalent to 11% of that value. |
| Specified luxury goods subject to PPnBM | Apply 12% to the full applicable base for imports and supplies covered by article 2. The January 2025 transition applied to covered supplies to final consumers. Confirm whether PPnBM also applies. |
| Exports | Apply 0% to qualifying exports of taxable tangible goods, intangible goods or services under the VAT law. Verify eligibility and export documents. |
| Filing | Monthly SPT Masa PPN through Coretax for the ordinary route. |
| Tax authority | Direktorat Jenderal Pajak (DJP) |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a licensed Indonesian tax consultant (Konsultan Pajak) |
| Skill version | 2.2 |

PMK 131 of 2024 applies from 1 January 2025. Article 4 preserves the separate rules for supplies with a prescribed alternative base or fixed VAT amount. Confirm any exemption, non-collection facility or special tax base under the instrument for the transaction. [VAT Law, art 7 as amended](https://peraturan.bpk.go.id/Home/Download/178620/UU%20Nomor%207%20Tahun%202021.pdf) · [PMK 131/2024, arts 2–5](https://jdih.kemenkeu.go.id/dok/pmk-131-tahun-2024/overview)

### PKP status

For ordinary businesses, gross turnover or receipts exceeding IDR 4.8 billion during a book year trigger a PKP application by the end of that year. The ordinary start of PKP rights and obligations is the first tax period of the following book year. Check the approval, any earlier effective period elected and the late-registration rules. A small entrepreneur within the threshold can apply voluntarily. [PMK 164/2023, arts 17–20](https://jdih.kemenkeu.go.id/api/download/a99b8e80-9694-46ab-8de1-63c2484aa636/2023pmkeuangan164.pdf#page=16)

### Return and payment dates

File the ordinary monthly VAT return by the end of the following month. Pay any VAT due before submitting the return and by that same month-end. Check the official treatment of holidays, extensions and any separately regulated collection route. [VAT Law, art 15A](https://pajak.go.id/id/undang-undang-nomor-42-tahun-2009) · [DJP Coretax deadlines](https://pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran)

## Section 2 — Records and classification

Obtain the PKP confirmation, sales and purchase ledger, tax period, previous return, approved e-Faktur and equivalent records. Reconcile any Coretax prefilled data against contracts, invoices, customs evidence and the ledger. Use the bank statements to reconcile cash and payment processor settlements.

| Entry to check | Evidence to obtain |
| --- | --- |
| Sale paid in instalments or advance | Contract, delivery date, receipts and invoices. Check the actual tax-invoice date and any advance invoice. |
| Settlement after card or platform fees | Underlying sales, refunds, adjustments and separate fee evidence. Reconcile the gross sales to the net receipt. |
| A purchase described as freight, utility or grocery | Actual goods or services, any special tax base or facility, invoice and eligible business use. |
| Foreign software or other remote service | Supplier entity, place of use, collection designation and evidence of the PPN charged or paid. |
| Customs or international dispatch | Customs documents, the actual import or export and evidence of tax payment or eligibility for zero rating. |
| Transfers or deposits | Underlying account, contract and entries. Determine whether any amount is consideration for a supply. |

Under VAT Law art 13, issue a tax invoice at the relevant supply event or at receipt of an advance payment when it comes first. Check the separate timing for progress payments and other prescribed cases. Follow the form and approval rules for the taxpayer's applicable e-Faktur channel. [VAT Law, art 13](https://pajak.go.id/id/undang-undang-nomor-42-tahun-2009) · [PER-11/PJ/2025](https://www.pajak.go.id/id/peraturan/v10R4cRjbl)

## Section 3 — SPT Masa PPN preparation

Use the main return and its applicable schedules. The ordinary PKP schedules include the following under PER-11/PJ/2025, art 72. Confirm whether the taxpayer uses a prescribed input-credit calculation with a different set of schedules. [PER-11/PJ/2025, art 72](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) · [DJP corporate Coretax guide, 20 November 2026](https://www.pajak.go.id/en/taxpayer/corporate/reporting/vat-return)

| Schedule | What to reconcile |
| --- | --- |
| A1 | Exports of taxable tangible goods, intangible goods or services |
| A2 | Output VAT on domestic supplies documented by tax invoices |
| B1 | Creditable input VAT on imports and use of foreign taxable intangibles or services in Indonesia |
| B2 | Creditable input VAT on domestic taxable acquisitions |
| B3 | Input VAT excluded from credit or receiving a facility |
| C | PPN or PPN and PPnBM collected by other parties |

DJP's November 2026 corporate guide directs taxpayers to report output tax invoices on A2 in the period of issue. Check the invoice, filing period and any amendment before posting. If a replacement or cancellation changes an invoice already reported, review the correction for that original return period. [DJP corporate Coretax guide](https://www.pajak.go.id/en/taxpayer/corporate/reporting/vat-return)

PER-12/PJ/2026 took effect on 1 October 2026 and revises Annex E of PER-11/PJ/2025. Article II keeps the prior rules for filings or corrections already submitted and still pending on that date. The new rules apply to corrections submitted from that date to pre-existing returns for tax periods starting January 2025. [PER-12/PJ/2026, arts I(15) and II](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

File outstanding monthly returns in order. Article 29A allows a later return if the outstanding preceding period is under examination or open preliminary-evidence examination. Under art 29B, correct a filed return before either examination starts on the return being corrected. [PER-12/PJ/2026, arts 29A–29B](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

Recalculate PPN and PPnBM separately under art 29B. Include underpayment settlements and the relevant issued refund decisions for the corrected period, including adjustments to those decisions. Pay any resulting shortfall. A PPN overpayment may be carried forward or claimed for refund. A PPnBM overpayment may be claimed for refund. Check the applicable refund rules and use the calculation examples in the revised Annex E. [PER-12/PJ/2026, art 29B(2)–(7)](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

Adjust carried-forward PPN under art 29C after a qualifying correction. Reflect the positive or negative adjustment in the first unfiled normal return after the corrected period. If deregistration, liquidation or dissolution leaves no such return, use the last required return under art 29C(4). Under art 29D, adjustments following a relevant assessment or legal decision go in the first unfiled normal return after the examined period. [PER-12/PJ/2026, arts 29C–29D](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

Where an overpayment from December 2024 or an earlier period carried into January 2025 is corrected to a refund or a lower carry-forward, art 29E requires a January 2025 correction. If the taxpayer already adjusted it in a return for a period before the new rules took effect, correct that period's return instead. Attach the supporting document using the revised Annex E format. Confirm the actual Coretax form, open return and Annex E entries before using any balance. [PER-12/PJ/2026, art 29E](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

DJP's November 2026 instructions require whole rupiah for the tax base, PPN and PPnBM in the return and tax invoice. Round fractions below 0.50 down and fractions of 0.50 or above up. [DJP corporate Coretax guide](https://www.pajak.go.id/en/taxpayer/corporate/reporting/vat-return)

## Section 4 — Input PPN and cross-border records

Claim eligible input PPN against output PPN on the basis of a valid tax invoice or prescribed equivalent document. Confirm the purchaser, taxable business use, documentary validity and any facility or exclusion. Check exempt and mixed-use supplies separately. [VAT Law, arts 9, 13 and 16B as amended](https://peraturan.bpk.go.id/Home/Download/178620/UU%20Nomor%207%20Tahun%202021.pdf)

Article 9 generally credits input PPN in the same period. Article 9(9) permits eligible credit within 3 tax periods after the end of the invoice period if the PPN remains unexpensed and uncapitalised in the acquisition cost of the taxable goods or services and the other credit conditions are met. Confirm the invoice period and accounting treatment. [VAT Law, art 9(9) as amended](https://peraturan.bpk.go.id/Home/Download/178620/UU%20Nomor%207%20Tahun%202021.pdf#page=74) · [DJP input credit guidance](https://pajak.go.id/id/siaran-pers/pengkreditan-pajak-masukan-pasca-implementasi-coretax)

For taxable use in Indonesia of foreign digital goods or services under PMSE, verify who is the designated collector and obtain its evidence of collection. Under the current ordinary route, the collector applies 12% to 11/12 of the amount paid excluding PPN. Confirm the prescribed commercial document and purchaser details before claiming any input credit. Check the purchaser's obligations separately if the seller or platform was not designated or did not collect the tax. [DJP digital tax guidance](https://pajak.go.id/id/tentang-pajak/digital) · [PMK 81/2024 as amended](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024/files)

DJP uses thresholds exceeding IDR 600 million in transactions a year or IDR 50 million a month with Indonesian users, or exceeding 12,000 Indonesian visits or accesses a year or 1,000 a month, for designation consideration. Verify the actual designation and effective date. DJP can consider a voluntary notification below the criteria. [DJP digital tax guidance](https://pajak.go.id/id/tentang-pajak/digital)

## Section 5 — Worked examples

The fictional 2026 amounts assume ordinary treatment under PMK 131/2024 and eligible supporting records. Use the actual invoice, settlement and tax period when preparing the return. [PMK 131/2024, arts 2–4](https://jdih.kemenkeu.go.id/dok/pmk-131-tahun-2024/overview)

| Case | Calculation and reporting |
| --- | --- |
| Ordinary domestic supply with tax-exclusive consideration of IDR 120,000,000 | The 11/12 base is IDR 110,000,000. At 12%, output PPN is IDR 13,200,000. Reconcile the tax invoice to A2. |
| Ordinary domestic business purchase with a tax-exclusive value of IDR 12,000,000, valid tax invoice and fully creditable use | The 11/12 base is IDR 11,000,000. Creditable input PPN is IDR 1,320,000. Reconcile it to B2. |
| Those domestic transactions are the sole entries of the period and there are no credits brought forward, collections or adjustments | Output PPN of IDR 13,200,000 less creditable input PPN of IDR 1,320,000 leaves IDR 11,880,000 payable. |
| Covered foreign digital service invoiced at IDR 12,000,000 before PPN by a designated collector | The 11/12 base is IDR 11,000,000 and PPN charged is IDR 1,320,000. Confirm the credit evidence and eligibility before entering any input amount. |

## Section 6 — Review and submission

1. Confirm PKP status, the period and deadlines, the current Coretax form and any notification.
2. Reconcile the main form and schedules to the ledger, approved invoices and other evidence. Check supplies at the statutory rate, alternative base, zero rate and under any facility separately.
3. Verify input credit eligibility, the period, collections by others and any prior compensation balance. Check the rules for correcting an earlier return or claiming a refund before using either route.
4. Reconcile payment and confirm DJP receipt of the submitted return. Retain filing, payment and supporting records.

Hold any case involving specialist trade, exemptions, fixed-amount regimes, PPnBM, late registration or invoice approval, unsupported imported or exported services, refund eligibility or a sector-specific rule until the applicable authority and transaction evidence are available.

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 2.0 | April 2026 | Pattern library, worked examples and PMSE section |
| 2.1 | May 2026 | PMK 131/2024 and Coretax filing added |
| 2.2 | 1 December 2026 | Updated 2026 PKP timing, official return schedules, evidence requirements and correction rules |

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for errors, omissions, or outcomes. All outputs must be reviewed by a qualified professional before filing.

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
