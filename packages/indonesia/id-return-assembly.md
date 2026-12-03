---
name: id-return-assembly
description: Assemble Indonesia's Coretax annual individual or corporate return working paper. Reconcile existing income tax, withholding, bookkeeping and VAT schedules, output a reviewer brief and taxpayer action list, and confirm the filing and payment evidence.
jurisdiction: ID
category: orchestrator
tax_year: 2026
last_updated: 2026-12-03
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# ID Return Assembly

Reconcile the upstream calculations, then prepare a master working paper, a reviewer brief and a taxpayer action list. Use the period's actual Coretax return fields. An authorised filer completes submission after practitioner review.

| Review record | Recorded status |
| --- | --- |
| Validated by | Pending — requires sign-off by Konsultan Pajak bersertifikat (certified Indonesian tax consultant) |

## 1. Establish the filing period

- **Select the filing route.** Coretax began on 1 January 2025. Use the current individual or corporate annual return and its assigned attachments for tax year 2025 onwards. Retain forms 1770, 1770S, 1770SS and 1771 as references for the periods and cases in which the legacy route applies. [DJP launch notice](https://www.pajak.go.id/sites/default/files/2024-12/Pemberitahuan%20Pelaksanaan%20Praimplementasi%20Coretax%20DJP_1.pdf) and [PER-11/PJ/2025](https://www.pajak.go.id/id/peraturan/v10R4cRjbl).

- **Ordinary annual deadlines.** File the individual return within 3 months and the corporate return within 4 months of the tax year end. For the calendar 2026 tax year, the ordinary dates are 31 March 2027 and 30 April 2027 respectively. Verify any applicable extension or separate notice. [KUP Law, article 3(3)](https://www.pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf) and [DJP filing and payment deadlines](https://www.pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran).

- **Late annual returns.** Under KUP article 7, the ordinary administrative fine for a late annual income tax return is IDR 100,000 for an individual or IDR 1,000,000 for a company. Check the valid filing deadline, any extension and the exceptions in article 7(2). A late payment has its own rules. [KUP Law, article 7(1) and (2)](https://jdih.kemenkeu.go.id/api/download/fulltext/2007/28TAHUN2007UU.htm).

- **Extension notification.** The ordinary filing extension is up to 2 months. File the notification within the original period with the required provisional calculation and evidence of any required payment. Read the authority's acknowledgement and confirm the revised deadline. [KUP Law, article 3(4)–(5)](https://www.pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf) and [DJP corporate extension guide](https://www.pajak.go.id/sites/default/files/2025-12/Tutorial%20Perpanjangan%20Penyampaian%20SPT%20Tahunan%20Badan%20%28Portal%29.pdf#page=3).

- **Corrections from October 2026.** For corrections, check the original period, receipt and the route that applies under PER-12/PJ/2026 from 1 October 2026. Confirm whether article 80A and Annex G apply for the individual annual return. Use the form and attachments applicable to the correction. [PER-12/PJ/2026](https://www.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026).

## 2. Match upstream inputs to the return

| Input | Reconcile |
| --- | --- |
| `id-income-tax` and `id-corporate-tax` | Classification, fiscal adjustments, chargeable income, rates and relief for the actual taxpayer |
| `id-bookkeeping` | Accounts, books or records, reconciled expenses, and eligibility and notice evidence for an authorised method |
| `id-pph-final-umkm` | Qualifying final income, payments and period, with separate receipts and rate |
| `id-payroll-pph21` | Employee income and withheld tax, or the employer's recorded costs and separate reporting |
| `id-withholding` | Match issued and received withholding evidence to the correct period and credit category |
| `indonesia-vat` and `id-einvoice-coretax` | Compare VAT and income-tax sales, dates, excluded income and invoice records. Record valid differences. |

- **Individual return attachments.** Use the actual Coretax parent form and generated attachments. Domestic business or independent professional income for a taxpayer using pencatatan ordinarily appears in Lampiran 3A-4. Reconcile year-end assets, debts and family or dependant details to Lampiran 1. Check the applicable attachments for books, final tax, foreign income and withholding credits separately. [PER-11/PJ/2025, individual attachments](https://www.pajak.go.id/sites/default/files/lampiran/PER-11_PJ_2025_0.pdf#page=70) and [DJP individual filing guide](https://www.pajak.go.id/id/coretaxpedia/lapor-spt-tahunan-orang-pribadi). [DJP individual filing and Lampiran 1](https://www.pajak.go.id/id/wajib-pajak/pribadi/profesi/pelaporan/spt-tahunan).

- **Corporate return attachments.** Select the appropriate activity sector in the corporate parent form and reconcile commercial accounts to tax in its Lampiran 1. Match the balance sheet and income statement to the accounts used in the return. Record whether a public accountant audited the financial statements and, where applicable, the opinion and audit firm's identifier. Check the required financial statements, audit evidence, other attachments, corrections and related-party disclosures against the actual filing. [DJP corporate filing guide](https://www.pajak.go.id/id/coretaxpedia/lapor-spt-tahunan-badan).

- **Final tax.** Determine the taxpayer and period under PP 55/2022 as amended by PP 20/2026 from 22 April 2026. For ordinary entry, check that the resident taxpayer is an eligible individual, one-person company or cooperative and that qualifying turnover is within the IDR 4.8 billion ceiling. Check aggregation, excluded activities and the transitional rules before allocating receipts. Record qualifying final income and tax in the applicable attachments and keep it separate from ordinary taxable income and credits. [PP 20/2026, articles I–III](https://jdih.kemenkeu.go.id/api/download/d057ff82-50e7-4127-b66b-f704a36f071d/2026pp020.pdf).

- **Existing final-tax periods.** Article II of PP 20/2026 extends qualifying individuals whose earlier period ended in 2024 through tax years 2025 and 2026. Qualifying individuals and one-person companies whose period ended in 2025 can use it for 2026. For a cooperative registered before the amendment with an earlier expiry in 2024–2029, test the protection through 2029 and continuing eligibility. An otherwise eligible CV, firma, ordinary PT or village enterprise can finish its unexpired earlier period. Check the separate 2026 exception in article II(1)(f) and keep the registration and eligibility evidence. [PP 20/2026, article II(1)(a)–(f)](https://jdih.kemenkeu.go.id/api/download/d057ff82-50e7-4127-b66b-f704a36f071d/2026pp020.pdf#page=8).

- **Ordinary credits and instalments.** Reconcile supported credits under article 28 to the correct taxpayer, period and tax type. Article 25 generally calculates the next instalment from prior annual tax after the credit categories specified in that article. Keep prior instalments in the annual settlement reconciliation. Determine any special instalment route separately. [Income Tax Law, articles 25 and 28](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm).
- **Age ordinary fiscal losses by year.** For tax year 2026, reconcile each ordinary fiscal loss to the filed return and any later tax assessment or decision. Record its origin year, earlier use, amount available and final year of use. Article 6(2) allows an eligible loss against income in the next 5 consecutive tax years. For a calendar-year taxpayer, 2026 is the last ordinary year for an unused 2021 loss. An unused 2020 loss expired after 2025. Check any approved investment facility under Article 31A(1)(c), which can extend the period up to 10 years. [Income Tax Law, Article 6(2)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf#page=173) and [Article 31A(1)(c)](https://jdih.kemenkeu.go.id/api/download/50e4f976-7d46-4bbc-9230-e213a1674197/SDSN%20Pajak.pdf#page=250).
- **Map a loss claim to the return.** For Coretax annual returns from tax year 2025, use Attachment 5 for an individual claiming fiscal losses and Attachment 7 for an ordinary corporate rupiah return. Reconcile the allowable current-year amount to the applicable return field and carry the unused, unexpired balance forward by origin year. In the 2025 individual form, the Attachment 5 Section A, column 8 total goes to Section B, row 6, column 4. Verify the submitted form and receipt for the actual period. [PER-11/PJ/2025, Articles 83 and 85](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) and [DJP 2025 individual return, Attachment 5, page 17](https://web.archive.org/web/20260421102450/https://www.pajak.go.id/sites/default/files/2026-01/Formulir%20SPT%20Tahunan%20Orang%20Pribadi%202025.pdf#page=17).

- **Foreign tax credit.** Check the article 24 source, matching tax year, actual foreign tax and applicable limit under PMK 192/2018, which applies from tax year 2018. Hold entitlement and the amount until the records and any treaty condition are established. [Income Tax Law, article 24](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) and [DJP publication of PMK 192/2018](https://www.pajak.go.id/sites/default/files/2025-05/Regulation%20of%20MoF%20192%202018%20-%20Treaty.pdf).

- **Related-party documentation.** PMK 172/2023 sets preparation and reporting rules for covered cases. Determine the actual requirement under article 16. Article 18 gives up to 4 months after year-end for the master and local files and up to 12 months for the country-by-country report. Article 19 governs the reporting summary and other return attachments. [PMK 172/2023, articles 16–19](https://jdih.kemenkeu.go.id/api/download/b0b74668-cf4d-456b-bb23-be5e1aeac2cb/2023pmkeuangan172.pdf#page=24).

## 3. Prepare the working paper and reviewer brief

1. Use a taxpayer alias in shared workpapers and record the tax year, return category, relevant authority and assigned form.
2. Map each confirmed amount to the applicable Coretax field. Reconcile commercial and fiscal income, withholding, ordinary instalments, final-tax balances and foreign credits. Document adjustments with evidence.
3. Match tariff or payroll data and VAT revenue to the relevant registers. Separate the entity's own tax credits from amounts it collected or withheld for others.
4. Reconcile the actual annual balance and supporting documents. Record every unresolved item in the reviewer brief with the source, period, amount affected and person responsible.
5. Obtain sign-off from the applicable Indonesian practitioner before issuing filing instructions. Keep actual credentials and personal identifiers in the filing system.

The master workbook contains an intake summary, a field mapping, reconciliation schedules, source notes and an unresolved items register. Save the reviewer brief as `reviewer_brief.md` and the client-facing action list as `taxpayer_action_list.md`.

## 4. Use the filing and payment records

- **Authority and signing.** An authorised taxpayer or representative uses the applicable Coretax access and signature route and checks the actual attachment and submission requirements. Keep credentials and complete personal identifiers in the authorised filing system. [PER-3/PJ/2026](https://www.pajak.go.id/id/peraturan/XD3LOZQlkm-per-3-pj-2026) and [DJP signing guidance](https://www.pajak.go.id/id/coretaxpedia/bagaimana-mendapat-kode-otorisasi).

- **Underpaid annual return.** Article 29 requires settlement before submission. In Coretax the 'Bayar dan Lapor' option can allocate sufficient available deposit or generate a billing code for the specific return. A billing-code return moves from awaiting payment to filed after successful payment. Check the actual payment and filing statuses. [Income Tax Law, article 29](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) and [DJP underpaid return procedure](https://www.pajak.go.id/id/coretaxpedia/cara-membayar-spt-kurang-bayar).

- **Filing date and receipt.** DJP uses the billing-code payment date or the successful 'Bayar dan Lapor' date when paying from deposit. Inspect the recorded return, electronic receipt and proof of payment. Resolve differences before treating the return as filed. [DJP filing date guidance](https://www.pajak.go.id/coretaxpedia/tanggal-pelaporan-spt) and [DJP individual filing guide](https://www.pajak.go.id/id/coretaxpedia/lapor-spt-tahunan-orang-pribadi).

- **Record retention.** Under KUP article 28(11), retain books, records and underlying documents, including applicable electronic data, for 10 years in Indonesia. Preserve the return, supporting computations, withholding evidence, payment record and electronic receipt for reconciliation. [KUP Law, article 28(11)](https://www.pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf).

For the action list, state the actual due date, attachments and acknowledgement fields, the authorised party responsible for filing, the selected payment route and the later dates the taxpayer must confirm. Keep applicable monthly withholding, instalments, VAT and corrections as separate tasks. Use the DJP guidance for the actual period and payment type.

## Evidence still required

Confirm taxpayer and tax year, active authorisation, actual income and credits, final-tax transition, bookkeeping and location, sector, audit, foreign and related-party facts, relevant attachments and official dated extensions or correction rules. Review late or incomplete filings, payments, electronic receipts, assessments and sanctions with the actual evidence. Obtain a qualified Indonesian practitioner's review.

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
