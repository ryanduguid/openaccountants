---
name: id-withholding
description: "Use this skill whenever asked to compute, classify, or review Indonesian withholding tax obligations payable by a business on its outgoing payments to suppliers, landlords, contractors, lenders, shareholders, or non-resident recipients. Trigger on phrases like \"Indonesia withholding tax\", \"PPh 23\", \"PPh 26\", \"PPh 4(2) Final\", \"PPh Final\", \"Bukti Potong\", \"Bupot\", \"e-Bupot Unifikasi\", \"SPT Masa Unifikasi\", \"potong pajak supplier Indonesia\", \"withhold tax on supplier Indonesia\", \"rental withholding Indonesia\", \"construction services withholding\", \"royalty withholding Indonesia\", \"interest withholding Indonesia\", \"DGT Form\", \"P3B\", \"tax treaty Indonesia\", \"Coretax withholding\". This skill covers the three main withholding regimes that businesses operate when paying their counterparties — PPh 23 (services and passive income to Indonesian residents), PPh 26 (payments to non-residents), and PPh 4(2) Final (rental of land/building, construction services, bank interest, lottery prizes, IDX share sales, government bonds, etc.). Out of scope: PPh 21 employee/personnel withholding (covered separately in id-payroll-pph21), PPh 22 import/luxury goods withholding, PPh 15 special sectors (shipping/airlines), and the transfer of land/building (PPh 4(2) on disposal — mention only). ALWAYS read this skill before withholding tax on any Indonesian supplier payment."
jurisdiction: ID
category: international
version: "1.1"
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: RILIA PUTRI
review_status: pending_review
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Indonesia withholding tax

Use this guide for ordinary supplier, rental and cross-border payments. Start with the contract, recipient, payer, dates, gross amount and any exemption or treaty records. Use `id-payroll-pph21` for employee and qualifying individual service withholding. Check the separate rules for PPh 22 collections, PPh 15 sectors and land transfers.

> **Prior accountant review.** RILIA PUTRI reviewed rates and thresholds on 2026-06-03. The name and prior review date remain recorded. The revisions below await current practitioner review.

| Field | Status |
| --- | --- |
| Validated by | Pending — requires sign-off by a qualified Indonesian tax consultant (Konsultan Pajak bersertifikat) |

## Resident payments and permanent establishments

- **PPh 23 scope and timing.** Article 23, as amended from 1 January 2009, covers specified payments by the listed payers to Indonesian residents or Indonesian permanent establishments. Identify when the payment is made, made available or due under the governing rule. Confirm the payer's role, including the appointment rules for resident individuals, and the recipient's status. [Income Tax Law, arts 23 and II of Law 36/2008](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PER-11/PJ/2025, art 16](https://stats.pajak.go.id/en/regulations/G61yQy51RD-per-11-pj-2025)
- **2% rate.** For 2026, the ordinary PPh 23 rate is 2% of gross for covered use of assets, including ordinary movable-property rent, and listed technical, management, consulting and other services. Check PMK 141/2015 for its list, VAT exclusion and conditions for excluding documented third-party and other qualifying amounts from the gross base. Check employment or final-tax treatment before applying Article 23. [Income Tax Law, art 23(1)(c)](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PMK 141/2015, art 1](https://jdih.kemenkeu.go.id/dok/141-pmk-03-2015)
- **15% rate and exceptions.** For 2026, the ordinary PPh 23 rate is 15% of gross for covered dividends, interest, royalties and prizes or awards outside Article 21 treatment. Check the dividend exemption and independent final-tax categories first. Article 23 also excludes specified amounts paid to banks and finance leases with a purchase option. Qualifying domestic dividends paid to a resident corporate recipient are exempt under the current Article 4(3)(f) regardless of the percentage held. [Income Tax Law, art 23(1)(a) and (4)](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PP 55/2022, art 9(2)](https://stats.pajak.go.id/id/peraturan/XD3LYwn1km-55-tahun-2022)
- **PPh 23 identification and credit.** Article 23(1a) doubles the applicable withholding if the recipient has no NPWP. Verify the recipient's registered identifier, including the applicable NIK route, before applying 4% or 30%. Retain the valid slip and reconcile ordinary creditable Article 23 withholding to the recipient's annual return. [Income Tax Law, arts 23(1a) and 28](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PER-11/PJ/2025, art 21](https://stats.pajak.go.id/en/regulations/G61yQy51RD-per-11-pj-2025)
- **Technical services example.** Assume an eligible resident supplier, IDR 220,000,000 including VAT charged at an effective 11% and no further base adjustment. The VAT is IDR 21,801,802 and the gross fee is IDR 198,198,198 at whole-rupiah precision. At 2%, the withholding is IDR 3,963,964 and payment to the supplier is IDR 216,036,036. At 4% the withholding would be IDR 7,927,928 if Article 23(1a) applies. Use the invoice's actual VAT and base. [Income Tax Law, art 23](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PMK 141/2015, art 1](https://jdih.kemenkeu.go.id/dok/141-pmk-03-2015)

## Nonresident payments and treaty evidence

- **PPh 26 domestic rule.** For 2026, Article 26(1) generally requires 20% of gross for listed income paid, made available or due to a foreign taxpayer outside an Indonesian permanent establishment. The list includes covered dividends, interest, royalties, rents, services and prizes. Check the separate estimated-net base for designated asset transfers and foreign insurance payments, finality exceptions and any operative treaty or special rate. [Income Tax Law, art 26](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm) · [PP 9/2021, art 3](https://peraturan.bpk.go.id/Details/161839/pp-no-9-tahun-2021)
- **Permanent establishment.** Check the source, attribution and treaty before applying Article 23 or Article 26 to a branch case. Article 26(4) generally sets a 20% domestic charge on the permanent establishment's taxable income after income tax. Check qualifying reinvestment or treaty relief and the actual after-tax base. [Income Tax Law, arts 5 and 26(4)–(5)](https://jdih.kemenkeu.go.id/api/download/fulltext/2008/36tahun2008uu.htm)
- **Treaty entitlement.** PMK 112/2025 took effect on 31 December 2025. Check the treaty articles, residence, anti-abuse conditions and actual payment classification. Use the new Form DGT for the covered period of up to 12 months. Obtain the competent authority certification or check the permitted residence certificate alternative. [PMK 112/2025, arts 2, 8–9, 18 and 29](https://pajak.go.id/id/peraturan/PJd4ZDg3M8-112-tahun-2025) · [Ministry register](https://jdih.kemenkeu.go.id/dok/pmk-112-tahun-2025)
- **Covering a payment in Coretax.** Check the form and supporting records, upload through Coretax and retain the receipt. A previously recorded receipt can cover subsequent payments within its stated period after the prescribed checks. DJP's 10 January 2026 notice preserves the validity period of an old-format form issued before promulgation. Use the domestic rule where the treaty conditions or evidence fail. For a treaty-nil payment subject to reporting, make the slip and file the return. Check the separate refund process for overwithholding. [PMK 112/2025, arts 10–11 and 14–16](https://pajak.go.id/id/peraturan/PJd4ZDg3M8-112-tahun-2025) · [DJP implementation notice](https://www.pajak.go.id/id/pengumuman/pelaksanaan-peraturan-menteri-keuangan-nomor-112-tahun-2025-tentang-tata-cara-penerapan)
- **Singapore royalty example.** For covered amounts paid or credited from 1 January 2022, Article 12 of the updated treaty caps source tax at 10% for paragraph 3(a) rights and 8% for paragraph 3(b) equipment or know-how where the conditions apply. For a confirmed paragraph 3(a) royalty of IDR 800,000,000, the covered 10% withholding is IDR 80,000,000 and the net is IDR 720,000,000. At the ordinary domestic 20% rate the corresponding amounts are IDR 160,000,000 and IDR 640,000,000. Determine the rights actually granted before classifying software, subscription or mixed payments. [Indonesia–Singapore agreement, arts 12 and 29](https://stats.pajak.go.id/sites/default/files/2025-05/Tax%20Treaty%20Singapura%20%28Modified%20by%20MLI%29%20-%20EN_0.pdf) · [IRAS entry into force](https://www.iras.gov.sg/news-events/newsroom/updated-singapore-indonesia-agreement-for-the-elimination-of-double-taxation-enters-into-force)

## Specified final income tax

- **Land or building rental.** From 2 January 2018, ordinary covered rent is taxed at a final 10% of the gross rental value, including connected management, service, maintenance and security charges. A tenant acting as withholding agent withholds. Otherwise the landlord pays. Check the lodging exception, mixed arrangement and dedicated transfer rules separately. [PP 34/2017, arts 2–5 and 7](https://pajak.go.id/id/peraturan/09lJ2gzlqL-34-tahun-2017)
- **Construction execution.** From 21 February 2022, check the class and valid evidence under amended Article 3. The final rate is 1.75% for certified small firms or appropriately certified individual businesses, 2.65% for other covered qualified construction execution and 4% for uncertified execution. Verify the tax point and any transition for earlier contracts. [PP 9/2022, arts I and II](https://peraturan.bpk.go.id/Details/199710/pp-no-9-tahun-2022) · [Signed PP 9/2022](https://peraturan.bpk.go.id/Download/193622/PP%20Nomor%209%20Tahun%202022.pdf)
- **Integrated work and construction consultancy.** From 21 February 2022, integrated work is generally 2.65% with the required business certificate and 4% without it. Construction consultancy is generally 3.5% with the applicable business or individual competence certificate and 6% without it. Check the contract and qualifying payment base excluding VAT, and which party must withhold or self-pay. [PP 9/2022, amended art 3](https://peraturan.bpk.go.id/Details/199710/pp-no-9-tahun-2022) · [PP 51/2008, arts 4–5](https://pajak.go.id/id/peraturan/We1ozeM3rQ-51-tahun-2008)
- **Ordinary deposits and bond interest.** Check covered ordinary deposits, savings and Bank Indonesia certificate discounts under PP 131/2000 as amended. The ordinary final rate is 20% of gross, subject to the statutory exceptions and treaty treatment. Check separate extractive export-proceeds rules from 2024. Covered resident and Indonesian permanent establishment bond interest generally attracts 10% final tax from 30 August 2021 with specified exclusions and bases. Apply the separate PP 9/2021 rule and treaty check to an eligible foreign holder. [PP 131/2000, arts 1–3](https://jdih.kemenkeu.go.id/api/download/fullText/2000/131TAHUN2000PP.pdf) · [PP 22/2024](https://peraturan.bpk.go.id/Details/286310/pp-no-22-tahun-2024) · [PP 91/2021, arts 2–3](https://peraturan.bpk.go.id/Details/176181/pp-no-91-tahun-2021) · [PP 9/2021, art 3](https://peraturan.bpk.go.id/Details/161839/pp-no-9-tahun-2021)
- **Lottery prizes.** From 1 January 2001, the organiser withholds final tax of 25% on the gross value of a covered lottery prize. Check the nature of the award and the valuation for in-kind prizes. [PP 132/2000, arts 1–3 and 6](https://pajak.go.id/id/peraturan/j2lWaRo1am-132-tahun-2000)
- **Stock exchange sales.** The rules applying from 1 January 2025 retain 0.1% final tax on the gross value of a covered exchange sale and the separate 0.5% levy on the statutory value of founders' shares. Check the exchange, founder status and applicable closing or IPO value. Review off-exchange transactions under their own rules. [PP 14/1997, art I](https://peraturan.bpk.go.id/Details/56237/pp-no-14-tahun-1997?a=kodeagen) · [PMK 81/2024, arts 244–247](https://jdih.kemenkeu.go.id/api/download/637047be-3dba-4347-aba1-98fa7fd5ab3f/2024pmkeuangan081.pdf#page=187)
- **Office rent example.** Assume IDR 100,000,000 of covered office rent and IDR 20,000,000 of connected service charges, with a tenant who must withhold. The gross base is IDR 120,000,000, final withholding is IDR 12,000,000 and the net rent and service charges are IDR 108,000,000 before any separately invoiced VAT. [PP 34/2017, arts 3–4](https://pajak.go.id/id/peraturan/09lJ2gzlqL-34-tahun-2017)

## Payment, returns and evidence

- **Monthly deadlines.** For ordinary covered periods from January 2025, deposit withholding by the 15th of the following month and file by the 20th day after the withholding period ends. Check any public-holiday extension, exception, special return or waiver for the actual period. [PMK 81/2024, arts 94 and 171](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024) · [DJP Coretax filing and payment deadlines](https://www.pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran)
- **Unified return and slip.** Use the applicable Coretax eBupot slip or permitted equivalent, provide it to the recipient and reconcile it to the payment and accepted SPT Masa PPh Unifikasi. PER-11/PJ/2025 covers Articles 4(2), 23 and nonemployment Article 26 in this guide. It assigns Article 21 and employment, services or activities of individuals under Article 26 to the separate route. It also identifies cases where a nil slip remains necessary. [PER-11/PJ/2025, arts 14–21](https://stats.pajak.go.id/en/regulations/G61yQy51RD-per-11-pj-2025) · [Coretax DJP](https://coretaxdjp.pajak.go.id)
- **October 2026 amendment.** From 1 October 2026, PER-12/PJ/2026 modifies the current eBupot, equivalent-document and correction rules, including covered earlier periods for corrections submitted after commencement. Check the actual slip and any open examination, correction or compensation before acting. [PER-12/PJ/2026, art I points 8–10 and art II](https://stats.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

## Evidence still required

Obtain the actual payer and payee classifications and identifiers, invoices, tax points, gross bases and reimbursements, applicable VAT or currency conversion and evidence of exemptions, contractor qualifications or treaty eligibility. Confirm source, permanent establishment and beneficial ownership, actual Coretax slips, receipts, returns and payments. Keep specialist property disposals, offshore and software characterisation, cross-border insurance and asset transfers, unusual deposit or securities cases and current practitioner review open.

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
