---
name: id-einvoice-coretax
description: Use this skill whenever asked about filing, invoicing, or submitting any Indonesian tax obligation through the Coretax DJP system that went live 1 January 2025. Trigger on phrases like "Coretax DJP", "Coretax pajak", "Coretax login", "e-Faktur Indonesia", "e-Bupot Unifikasi", "NSFP", "Nomor Seri Faktur Pajak", "SPT Masa Unifikasi", "Indonesia tax filing system", "DJP Online vs Coretax", "Coretax Form", "Coretax Mobile", "NIK as NPWP", "16-digit NPWP", "pajak.go.id new system", "Coretax onboarding", or any operational query about how to file, issue invoices, or pay tax to the Indonesian DJP from 2025 onward. This skill covers the Coretax platform mechanics, account activation, NIK/NPWP integration, e-Faktur issuance and NSFP management within Coretax, e-Bupot Unifikasi withholding slip workflow, SPT filing channels, and the DJP Online to Coretax cutover. It does NOT compute the underlying tax — VAT (PPN) sits in indonesia-vat, withholding PPh 21 sits in id-payroll-pph21, and corporate / individual income tax sits in their respective skills. ALWAYS read this skill when filing or invoicing through Coretax DJP.
jurisdiction: ID
category: invoicing
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: RILIA PUTRI
review_status: pending_review
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Indonesia Coretax DJP, e-Faktur and eBupot

> **Accountant-reviewed.** Rates and thresholds reviewed against the cited authorities by **RILIA PUTRI** on 2026-06-03; the sign-off is recorded in the frontmatter (`reviewed_by`) and on the roster in `PARTNERS.md`. The verified figures are stated in the sections below with their sources (the separate "Verified rates & thresholds" list that carried them was folded into the body on 2026-09-29). Items the review flagged for clarification are excluded from that sign-off and remain marked in the text.

| Attribution | Record |
| --- | --- |
| Contributor | Open Accountants Community |
| Validated by | Pending — Konsultan Pajak sign-off required |

Use this guide to issue tax invoices and withholding certificates and lodge the associated returns in Coretax. Work out the actual tax and evidence first using `indonesia-vat`, `id-payroll-pph21`, `id-withholding` or the applicable income tax guide. These amendments are pending Indonesian practitioner review.

## Confirm the period, account and authority to act

- **Coretax rollout.** DJP launched Coretax on 1 January 2025. Choose the assigned route for the obligation, document and tax period. PER-11/PJ/2025 contains separate pre-2025 forms and transition procedures, including for prior annual income tax returns and certain branch VAT returns and corrections. For individual or corporate return submission check the current procedure under PER-3/PJ/2026. [DJP launch notice](https://www.pajak.go.id/sites/default/files/2024-12/Pemberitahuan%20Pelaksanaan%20Praimplementasi%20Coretax%20DJP_1.pdf), [PER-11/PJ/2025](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) and [PER-3/PJ/2026](https://www.pajak.go.id/id/peraturan/XD3LOZQlkm-per-3-pj-2026).
- **Taxpayer and business location.** Verify the registered 16-digit taxpayer identifier. PER-7/PJ/2025 distinguishes use of the matched NIK for individuals who are residents under the registration rules from an assigned 16-digit NPWP for other covered taxpayers. Check the registered business-location number (NITKU) where relevant. Use the taxpayer's actual identifiers from DJP. [PER-7/PJ/2025, registration provisions](https://stats.pajak.go.id/id/peraturan/petunjuk-pelaksanaan-administrasi-nomor-pokok-wajib-pajak-pengusaha-kena-pajak-objek) and [current DJP corporate registration guide](https://pajak.go.id/id/wajib-pajak/badan/pendaftaran/wajib-pajak-baru).
- **Account and signing.** Confirm digital access and an authorised representative with the assigned role for the document or return. Use the active DJP authorisation code or electronic certificate in the applicable signing process. In a company check the person in charge and the selected representative or taxpayer role before signing. Keep passwords and signing material with the authorised user. [DJP authorisation instructions](https://www.pajak.go.id/id/coretaxpedia/bagaimana-mendapat-kode-otorisasi) and [DJP representative role guide](https://www.pajak.go.id/sites/default/files/2025-01/Buku%20Panduan%20Penanggung%20Jawab%2C%20Impersonate%20dan%20Penambahan%20Role%20Akses%20WP%20Badan.pdf).

## Issue and check e-Faktur

- **Eligible channels.** PER-11/PJ/2025 arts 40–42 govern the Coretax e-Faktur module and integrated providers. Verify PKP status, access and the signing credential. DJP separately allows the e-Faktur Client Desktop route under KEP-54/PJ/2025 for eligible invoices and taxpayers, subject to stated exceptions. Check the current permission before choosing the desktop route. [PER-11/PJ/2025 arts 40–42](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) and [DJP desktop availability notice](https://pajak.go.id/id/pengumuman/pembuatan-faktur-pajak-melalui-aplikasi-e-faktur-client-desktop).
- **Invoice and serial number.** Use the live input form or the appropriate official XML template. Confirm recipient details, issue date, transaction code, base and tax. For Coretax e-Faktur, the serial number is issued automatically when the e-Faktur is uploaded and receives DJP approval. Verify the approved record and keep the transaction and invoice identifiers. [PER-11/PJ/2025 arts 31–44](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) and [DJP e-Faktur instructions](https://www.pajak.go.id/id/coretaxpedia/cara-membuat-faktur).
- **Upload and approval.** Under art 44 upload the e-Faktur and obtain DJP approval by the 20th day of the month following its creation. An e-Faktur without approval does not constitute a tax invoice. This clock is distinct from the underlying creation date and VAT return deadline. A qualifying e-Faktur created on 15 October 2026 has an ordinary upload and approval limit of 20 November 2026, with the October VAT return and payment due by 30 November 2026 and payment before filing. Verify any published exception for the actual period. [PER-11/PJ/2025 art 44](https://www.pajak.go.id/id/peraturan/v10R4cRjbl), [VAT Law art 15A](https://pajak.go.id/id/undang-undang-nomor-42-tahun-2009) and [DJP Coretax deadlines](https://www.pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran).
- **Invoice corrections.** Establish whether the transaction requires replacement or cancellation. PER-11/PJ/2025 distinguishes an erroneous invoice requiring replacement from a cancelled transaction or an incorrect purchaser identity requiring cancellation, with a new invoice where the rules require it. Verify original-period VAT reporting and any correction on both sides. [PER-11/PJ/2025 arts 48–52 and 60](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) and [DJP VAT return guidance](https://www.pajak.go.id/en/taxpayer/corporate/reporting/vat-return).

## Prepare eBupot and file

- **Monthly withholding documents.** Check whether the payment uses the separate PPh 21/26 workflow or PPh Unifikasi. Under PER-11/PJ/2025 as amended, use the applicable eBupot module to create, correct or cancel the withholding or collection record. Verify the payment category, tax base, rate, recipient identification, signing role and any treaty documents under the actual withholding rules. [PER-11/PJ/2025 arts 4–25](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) and [PER-12/PJ/2026 art I(3) and (8)–(10)](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026).
- **Monthly Unifikasi deadlines.** For covered ordinary withholding, pay by the 15th of the following month and file by the 20th. Verify the article, collection or self-payment status and any separate deadline. Reconcile the underlying ledger, payment validation and withholding statements before signing. [DJP Coretax deadlines](https://www.pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran) and [PER-11/PJ/2025 arts 15–25](https://www.pajak.go.id/id/peraturan/v10R4cRjbl).
- **Corrections from 1 October 2026.** PER-12/PJ/2026 modifies withholding, VAT and annual income tax correction procedures from this date. Article II distinguishes unresolved filings or corrections received before commencement from qualifying later corrections to returns for January 2025 onward or tax year 2025 onward. For VAT check arts 29A–29E, the sequence, any earlier examination and the applicable Annex E records. [PER-12/PJ/2026 arts I and II](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026).
- **Filing and checks.** Select the permitted Coretax or other official channel for the form and period. Verify acceptance and reconcile the electronic acknowledgement (BPE), payment confirmation and any follow-up. Retain statutory books, records and underlying documents for 10 years under KUP art 28(11). Check current DJP announcements for relief after an outage and retain the timestamped attempt and reference. [PER-3/PJ/2026](https://www.pajak.go.id/id/peraturan/XD3LOZQlkm-per-3-pj-2026), [DJP Coretax help](https://www.pajak.go.id/id/coretaxpedia) and [KUP art 28(11), DJP statutory compilation](https://pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf).

## Evidence still required

Confirm the actual taxpayer, business location and role, approved invoice and withholding data, applicable form and exception, billing and acceptance, extension and correction route. Verify the live XML, any legacy desktop serial or rejection process, foreign taxpayers' identification, specialist invoice handling, specific withholding categories and practitioner review.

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
