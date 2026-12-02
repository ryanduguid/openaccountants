---
name: id-income-tax
description: "Indonesia resident individual income tax (PPh Orang Pribadi). Covers Article 17 rates and rounding, PTKP and family status, records and ordinary books, NPPN, the UMKM boundary, verified credits and instalments and Coretax annual returns."
version: "0.3"
jurisdiction: ID
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: RILIA PUTRI
review_status: pending_review
category: international
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Indonesia individual income tax (PPh Orang Pribadi)

> **Accountant-reviewed.** Rates and thresholds reviewed against the cited authorities by **RILIA PUTRI** on 2026-06-03; the sign-off is recorded in the frontmatter (`reviewed_by`) and on the roster in `PARTNERS.md`. The verified figures are stated in the sections below with their sources (the separate "Verified rates & thresholds" list that carried them was folded into the body on 2026-09-29). Items the review flagged for clarification are excluded from that sign-off and remain marked in the text.

| Attribution | Record |
| --- | --- |
| Validated by | Pending — requires sign-off by a registered Indonesian Konsultan Pajak |
| Validation date | Verified by RILIA PUTRI (11.D43411) on 2026-06-03 |

Use this guide for the ordinary resident individual return for tax year 2026. Establish residence, family status, income sources, regime, identifiers and filing history. These amendments await current practitioner review.

## Residence, household and progressive tax

- **Income base.** Under Income Tax Law articles 2 and 4, an ordinary resident generally accounts for Indonesian and foreign income. Separate receipts subject to final tax, excluded income and any special residence or treaty treatment before combining ordinary net income. Reconcile employment and business income, eligible deductions, supporting records and evidenced prior losses. [Income Tax Law, articles 2, 4 and 6](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) and [DJP Coretax income classifications](https://www.pajak.go.id/id/coretaxpedia/penghasilan-dalam-pelaporan-spt-tahunan-pph).
- **Article 17 rates and rounding.** From tax year 2022, round taxable income down to the nearest IDR 1,000. Apply 5% to the first IDR 60 million, 15% to the next slice through IDR 250 million, 25% through IDR 500 million, 30% through IDR 5 billion and 35% to the excess. [Law 7/2021, article 3 amending Income Tax Law article 17](https://jdih.kemenkeu.go.id/api/download/a9faab97-aca7-4f87-9fdc-faa8123d1454/7TAHUN2021UU.pdf) and [DJP individual tax computation](https://stats.pajak.go.id/index.php/id/mekanisme-penghitungan-pajak-penghasilan-orang-pribadi).

| Annual taxable income slice | Rate | Cumulative tax at top of slice |
| --- | --- | --- |
| First IDR 60,000,000 | 5% | IDR 3,000,000 |
| Over IDR 60,000,000 through IDR 250,000,000 | 15% | IDR 31,500,000 |
| Over IDR 250,000,000 through IDR 500,000,000 | 25% | IDR 94,000,000 |
| Over IDR 500,000,000 through IDR 5,000,000,000 | 30% | IDR 1,444,000,000 |
| Over IDR 5,000,000,000 | 35% | — |

- **Personal allowance (PTKP).** From tax year 2016, the base is IDR 54,000,000, with IDR 4,500,000 for marriage and IDR 4,500,000 for each of up to 3 eligible dependants. Combined spousal income can add a further IDR 54,000,000 under the statutory conditions. Apply the family facts at the start of the tax year or applicable part-year and verify full support and eligible relationships. Lineal relatives by blood or marriage and adopted children can qualify. [PMK 101/PMK.010/2016, articles 1 and 3](https://pajak.go.id/id/peraturan/QZdnJbPdY4-101-pmk-010-2016) and [DJP household guide, PTKP table](https://www.pajak.go.id/media/panduan-duk-wanita-kawin-versi-20260721-f7d998ee#page=10).

| Eligible dependants | Single (TK) | Married (K) | Married with combined spousal income (K/I) |
| ---: | ---: | ---: | ---: |
| 0 | IDR 54,000,000 | IDR 58,500,000 | IDR 112,500,000 |
| 1 | IDR 58,500,000 | IDR 63,000,000 | IDR 117,000,000 |
| 2 | IDR 63,000,000 | IDR 67,500,000 | IDR 121,500,000 |
| 3 | IDR 67,500,000 | IDR 72,000,000 | IDR 126,000,000 |

- **Spousal income.** Apply article 8 to the family and verify the one-employer employment exception and whether the income relates to a business or independent work of the spouse or family. For qualifying separation-of-property or elected-separate cases, combine net income to compute the tax, then allocate the tax proportionately between the spouses' separate returns. Check legal separation independently. [Income Tax Law, article 8](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) and [DJP separate spouse returns guidance](https://pajak.go.id/id/coretaxpedia/pelaporan-spt-suami-istri-pisah-npwp).

## Choose the business-income basis

- **Ordinary books.** Calculate net income from documented books with allowable costs and statutory adjustments. Article 6(2) generally permits a verified fiscal loss to be offset from the following tax year for up to 5 consecutive years. Track each loss, assessment and year of use separately. Verify a deduction's scope, including any mixed private use, before applying it. [Income Tax Law, articles 6 and 9](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) and [Law 7/2021, article 3](https://jdih.kemenkeu.go.id/api/download/a9faab97-aca7-4f87-9fdc-faa8123d1454/7TAHUN2021UU.pdf).
- **Norma Penghitungan Penghasilan Neto (NPPN).** For 2026, check the gross turnover test of strictly below IDR 4.8 billion for qualifying business or independent work, the records requirement and timely notification through Coretax. The ordinary notification window is the first 3 months of the tax year. DJP describes a separate deadline for newly registered taxpayers. Apply the supported percentage for each activity and location to its gross income. Without a timely valid notification use the applicable ordinary-books rule, subject to any separate final regime. [DJP 2026 NPPN notice](https://www.pajak.go.id/id/pengumuman/penyampaian-pemberitahuan-nppn-melalui-coretax-djp-tahun-pajak-2026), [PER-17/PJ/2015, articles 2 and 4](https://www.pajak.go.id/sites/default/files/2019-03/PER%20-%2017.PJ_.2015.pdf) and [DJP registration guidance for professions](https://pajak.go.id/id/wajib-pajak/pribadi/profesi/pendaftaran/gambaran-umum-pendaftaran).
- **Small-business final tax.** Where the facts may support the separate 0.5% UMKM regime, apply the amended eligibility, income type, annual turnover, family and related-entity tests and transition from 22 April 2026. The special regime has a different turnover basis from the progressive income and allowance calculation. Use the dedicated id-pph-final-umkm guide. [PP 20/2026 amending PP 55/2022, articles I and II](https://pajak.go.id/id/peraturan/2v3qBj01rD-20-tahun-2026).

## Reconcile tax and file

- **Foreign income and credit.** From tax year 2018, determine the allowable article 24 credit under PMK 192/2018 by income type and country or jurisdiction. Check the treaty, actual foreign tax and Indonesian limitation, retaining acceptable evidence and verifying the reporting year and currency. Do not assume a credit for losses or an amount levied contrary to the applicable treaty. [PMK 192/PMK.03/2018, articles 2–7 and 9–10](https://www.pajak.go.id/sites/default/files/2025-05/Regulation%20of%20MoF%20192%202018%20-%20Treaty.pdf) and [Ministry of Finance register](https://jdih.kemenkeu.go.id/dok/192-pmk-03-2018).
- **Instalments and settlement.** Under article 25 the ordinary monthly base is prior-year tax after qualifying articles 21, 22, 23 and 24 credits, divided by 12 or by the applicable number of months in a part-year. Verify special cases and keep the payment evidence. For the current annual balance, reconcile allowable withholding, foreign credits and article 25 payments to determine an article 29 amount payable or an article 28A overpayment. Settle article 29 before filing. The now-ordinary article 25 payment deadline is the following month's 15th, subject to the applicable rules. [Income Tax Law, articles 25, 28A and 29](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) and [DJP Coretax payment calendar](https://www.pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran).
- **Coretax return.** Use the main annual individual return and relevant attachments for tax year 2025 onward. Confirm the applicable NIK or assigned NPWP, signature authority, slips, business records, assets and liabilities, family information and net income disclosure. Reconcile any pre-filled amounts and retain the electronic receipt. The ordinary annual filing period is 3 months from year end. Corrections submitted from 1 October 2026 for tax year 2025 onward may require the revised Annex G and article 80A procedure. [PER-11/PJ/2025, article 83 and Annex G](https://www.pajak.go.id/id/peraturan/v10R4cRjbl), [DJP annual filing deadlines](https://www.pajak.go.id/id/batas-waktu-lapor), [PER-12/PJ/2026](https://pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026) and [DJP November 2026 registration FAQs](https://stats.pajak.go.id/id/kenali-coretax/daftar/faq).
- **Worked NPPN example.** Assume a resident freelancer in 2026 with timely NPPN notification, IDR 600,000,000 gross fees, a case-specific verified 50% coefficient, a single status with no dependants, IDR 12,500,000 allowable withholding and IDR 8,000,000 documented instalments. Net income is IDR 300,000,000 and taxable income after IDR 54,000,000 PTKP is IDR 246,000,000. Tax is IDR 3,000,000 plus IDR 27,900,000, or IDR 30,900,000. Settlement is IDR 10,400,000. With ordinary books and independently verified expenses of IDR 350,000,000, the alternative net income is IDR 250,000,000, taxable income is IDR 196,000,000 and gross tax is IDR 23,400,000. Treat the 50% as an example input and verify the rate for the actual activity. [Law 7/2021, article 3](https://jdih.kemenkeu.go.id/api/download/a9faab97-aca7-4f87-9fdc-faa8123d1454/7TAHUN2021UU.pdf), [PMK 101/2016](https://pajak.go.id/id/peraturan/QZdnJbPdY4-101-pmk-010-2016) and [DJP 2026 NPPN notice](https://www.pajak.go.id/id/pengumuman/penyampaian-pemberitahuan-nppn-melalui-coretax-djp-tahun-pajak-2026).

## Evidence still required

Confirm residence and treaty treatment, household status, qualifying expenses and losses, NPPN coefficient and notice, final-tax classification, actual credits and payments, past and current filing codes and receipts, and the applicable deadline or correction. Hold unresolved withholding identity, sanctions, case-specific foreign income and current practitioner review.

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
