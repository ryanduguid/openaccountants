---
name: id-freelance-intake
description: "Intake for Indonesian resident freelancers, sole proprietors, online traders and small companies. Determines actual entity, tax period, UMKM or NPPN eligibility, records, PKP registration, payroll, withholding and Coretax filing routes before annual return assembly."
jurisdiction: ID
category: orchestrator
tax_year: 2026
last_updated: 2026-12-03
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Indonesia Freelance Intake

Use this intake for ordinary Indonesian resident freelancer, household trader and small business return preparation for tax year 2026. Start with the period, taxpayer type, activity and evidence. Compile the records and route the relevant calculations before `id-return-assembly` produces the review package.

## Residence, registration and entity

- **Resident individual.** From 9 December 2025, PER-23/PJ/2025 provides the tests for an individual who resides in Indonesia, is present for more than 183 days in 12 months or is present during the tax year with evidence of an intention to reside. The day calculation counts part of a day as one day. Check the person's actual arrival, departure, home and intention facts. Send cross-border and split-year cases for separate review. [PER-23/PJ/2025, Articles 3–4 and commencement](https://pajak.go.id/id/peraturan/Ar1PvQwleX-per-23-pj-2025).
- **Registration and legal form.** In the 2026 Coretax records, check the activated NIK or assigned NPWP and the registered taxpayer. A PT Perorangan is a separate company and uses the applicable corporate return, whilst the individual's income is reported separately. Check the registration and actual entity before routing to `id-formation`, `id-income-tax` or `id-corporate-tax`. [DJP registration FAQ](https://stats.pajak.go.id/id/kenali-coretax/daftar/faq) · [PP 8/2021](https://peraturan.bpk.go.id/Download/154507/PP%20Nomor%208%20Tahun%202021.pdf) · [DJP corporate return workflow](https://www.pajak.go.id/id/coretaxpedia/lapor-spt-tahunan-badan).

## Ordinary individual business routes

- **Qualifying UMKM activity.** From 22 April 2026 check the resident individual, single-founder PT Perorangan or cooperative route. For the IDR 4.8 billion ceiling collect prior-year gross business and professional receipts before discounts, including foreign and separately taxed receipts. Combine an individual with their single-founder companies for the linked test. In the separate spouse cases under Article 8(2)(b) or (c) include both spouses and their single-founder companies. Identify excluded professional work and the separate founder-service exclusion. Record any ordinary-rate election. [PP 20/2026, Article I](https://jdih.kemenkeu.go.id/api/download/d057ff82-50e7-4127-b66b-f704a36f071d/2026pp020.pdf).
- **Existing registrations.** Under PP 20/2026 from 22 April, qualifying individuals and single-founder companies no longer have the former fixed term. A cooperative ordinarily counts 4 tax years from its registration year inclusive. Recheck eligibility each year. If an individual’s old term ended in 2024, test 2025 and 2026 relief. For an individual or single-founder company whose term ended in 2025, test 2026. For a cooperative registered before commencement with an old term ending in 2024–29, check the 2025–29 window. These transitions require the former criteria. [PP 20/2026, Articles I and II](https://jdih.kemenkeu.go.id/api/download/d057ff82-50e7-4127-b66b-f704a36f071d/2026pp020.pdf#page=8).
- **Other transitions.** Record any remaining former term for an existing ordinary PT, CV, firma or village-owned or jointly village-owned enterprise. Check the old criteria for that remaining term. Separately, for individuals or single-founder companies already within final tax, test the conditional relief through 2026 for the founder-service or combined-turnover exclusions in Article 57(2)(b) or (e). Check the actual certificate, expiry and any bar on re-entry before using the UMKM workflow. [PP 20/2026, Article II(1)(e)–(f)](https://jdih.kemenkeu.go.id/api/download/d057ff82-50e7-4127-b66b-f704a36f071d/2026pp020.pdf#page=8).
- **Final tax and taxpayer type.** Under Article 60 of PP 55/2022, the qualifying UMKM calculation uses 0.5% of the relevant monthly turnover in 2026. Only qualifying individuals use the first IDR 500 million of cumulative eligible turnover outside the charge. Check final withholding and payment evidence and use the separate transition and next-year tests. [PP 55/2022, Articles 56 and 60–61](https://jdih.kemenkeu.go.id/api/download/cab6ec99-3dbc-47c6-adbf-ea5f0f7117d6/55TAHUN2022PP.pdf#page=57) · [PP 20/2026](https://pajak.go.id/id/peraturan/2v3qBj01rD-20-tahun-2026).
- **Ordinary books or NPPN.** For tax year 2026 an eligible individual with business or professional turnover strictly below IDR 4.8 billion may notify the tax authority to use the net income norms. Record the activity, region, applicable coefficient, gross receipts and supporting records. Check other income, books and retention separately. [Income Tax Law, Article 14](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PER-17/PJ/2015](https://pajak.go.id/id/peraturan/6GlV8o41oV-per-17-pj-2015) · [PMK 81/2024, Article 450](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf#page=306).
- **NPPN notice.** Notify within the first 3 months of the tax year. For an existing calendar-year taxpayer the 2026 deadline was 31 March 2026. For a taxpayer first registered during the year, use the earlier of 3 months from registration and that tax year’s end. A new calendar-year registration on 1 November 2026 therefore has until 31 December 2026. Keep the Coretax receipt. Missing the applicable deadline means the taxpayer is treated as choosing bookkeeping. [PMK 81/2024, Article 450(2)–(4)](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf#page=306) · [DJP notice PENG-15/PJ.09/2026, points 2–4](https://www.pajak.go.id/id/pengumuman/penyampaian-pemberitahuan-nppn-melalui-coretax-djp-tahun-pajak-2026).

## Tax registration and transaction checks

- **PKP registration.** In the ordinary 2026 case covered by PMK 164/2023 Articles 17–19, an entrepreneur exceeding IDR 4.8 billion of relevant gross turnover or receipts in a book year applies for PKP status by the end of that year. The ordinary start is the first tax period of the next book year. Check eligible voluntary or late registration and actual VAT classification separately from the UMKM income tax tests. [PMK 164/2023, Articles 17–19](https://jdih.kemenkeu.go.id/api/download/a99b8e80-9694-46ab-8de1-63c2484aa636/2023pmkeuangan164.pdf#page=16) · [DJP current PKP guide](https://pajak.go.id/id/wajib-pajak/badan/pendaftaran/pengukuhan-pkp).
- **VAT computation.** For supplies and imports within the ordinary PMK 131/2024 route from 1 January 2025, the standard 12% rate on the 11/12 base gives an effective 11%. Confirm whether the actual goods, imports, services or deemed base use a separate rule and check the PKP date, invoice, source and tax period. Use `indonesia-vat` and the applicable Coretax invoice workflow. [PMK 131/2024, Articles 2–4](https://www.jdih.kemenkeu.go.id/api/download/ad276b82-94bd-4197-b409-af33e2842cd6/2024pmkeuangan131.pdf#page=3).
- **Payroll and third-party payments.** In 2026, determine the actual payer, recipient and payment category before applying Article 21, 23, 26 or 4(2) withholding and distinguish wages, professional remuneration, services, rent and cross-border payments. Covered employment uses the applicable PPh 21 procedure under PP 58/2023 and PMK 168/2023 from 1 January 2024. Verify BPJS programme, worker classification and their own evidence separately. [Income Tax Law](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PP 58/2023](https://jdih.kemenkeu.go.id/dok/pp-58-tahun-2023) · [PMK 168/2023](https://jdih.kemenkeu.go.id/dok/pmk-168-tahun-2023).

## Filing preparation and workflow

- **Annual returns.** Use the applicable 2025 or later Coretax individual or company annual route and confirm applicable correction rules from 1 October 2026. The ordinary calendar tax year 2026 deadlines are 31 March 2027 for an individual and 30 April 2027 for a company. Confirm actual tax year, filing status, valid authorisation, supported extensions, balances and electronic receipts. [PER-11/PJ/2025](https://www.pajak.go.id/id/peraturan/v10R4cRjbl) · [PER-12/PJ/2026](https://www.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026) · [DJP Coretax deadlines](https://www.pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran).
- **Before handing over a 2026 return.** For an individual, confirm marital status and eligible dependants for the personal allowance (PTKP). Record the basis for the allowance. Confirm who can file and whether that person has Coretax access and can sign. Record readiness only. Refer unresolved questions to the reviewer and hold filing until they are settled. [PMK 101/PMK.010/2016, articles 1 and 3](https://pajak.go.id/id/peraturan/QZdnJbPdY4-101-pmk-010-2016) · [DJP Coretax signing guidance](https://www.pajak.go.id/id/coretaxpedia/bagaimana-mendapat-kode-otorisasi).

| Record | Working summary |
| --- | --- |
| Taxpayer and period | Entity type, residence facts, KPP and activity code, tax year and previous regime. Use a de-identified taxpayer reference in the handoff. |
| Income and expenses | Monthly and annual gross receipts by activity, foreign and final-income slices, costs and document references. Reconcile cash, sales, withholding and accepted filings. |
| Elections and thresholds | Eligible regime, verified PP 20/2026 transition, linked turnover, NPPN notice, books and separate PKP facts. Record unresolved classification and regime options. |
| Workforce and outbound payments | Employees or contractors, payroll and insurance records, covered withholding and foreign recipient facts. Route `id-payroll-pph21` and `id-withholding` where applicable. |
| Working papers | Use `id-bookkeeping` when relevant, `id-pph-final-umkm` for qualifying final tax, `id-income-tax` or `id-corporate-tax` for the ordinary return and `id-tax-optimization` for a supported comparison. |

Use the minimum redacted records, summaries or document references needed for calculations. Keep access credentials, complete identity numbers and bank details in the authorised filing environment. Record `tax_year`, taxpayer and legal type, revenue by route, reconciliation, notices, source references, downstream skills, open issues and reasons for inapplicable branches. Give the assembled evidence to the qualified reviewer. The taxpayer or duly authorised person handles any submission.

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
