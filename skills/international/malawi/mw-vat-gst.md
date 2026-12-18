---
name: mw-vat-gst
description: "Malawi Value Added Tax (VAT) in 2026 covering the 17.5% standard rate (effective 30 December 2025), MWK 50 million registration threshold, non-resident digital services, reverse charge, zero-rated/exempt lists, 25th monthly returns and EIS invoicing. Pending local accountant review."
jurisdiction: MW
category: international
tax_year: 2026
tax_year_notes: "Reflects the 17.5% rate effective 30 December 2025 (import VAT 10 January 2026), mandatory EIS migration by 31 January 2026, and digital-services / schedule amendments effective 14 April 2026."
version: 1.3
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malawi VAT / GST

The Malawi Revenue Authority administers value added tax under the *Value Added Tax Act* (Cap. 42:02) and *Tax Administration Act, 2021*. Amounts below are in Malawi kwacha (MWK). [VAT Act][vat-act] · [MRA VAT Guide Sep 2026][vat-guide]

## Rates and supply classification

- **Standard VAT rate** — **17.5%**, raised from 16.5% by the *Value Added Tax (Amendment) (No. 2) Act, 2025* (Act No. 37 of 2025, s 2, published **30 December 2025**). MRA's initial 30 December and 31 December notices cite 30 December and 31 December 2025 respectively; MRA's March 2026 notice states `30th December 2025`, whereas the September 2026 VAT and Registration Guides state `17.5%` without printing that effective date. Import VAT under the customs order took effect on **10 January 2026**. [Act No. 37 of 2025, s 2][act37] · [MRA 30 December notice][mra30] · [MRA 31 December notice][mra31] · [MRA March 2026 notice][mra-mar26] · [MRA customs measures][customs]
- **Zero-rated supplies** — **0%** (input tax recoverable; Second Schedule). Includes exports of goods and services, salt, exercise books, specified pharmaceuticals, gas cylinders, and—added by *Act No. 5 of 2026* effective **14 April 2026**—buses seating 45 or more (`8702.10.30` / `8702.90.30`), specified tourism-industry building materials, and laundry soap (`3401.19.90`), plus transfer of a business as a going concern. [VAT Act, Second Schedule][vat-act] · [Act No. 5 of 2026, s 10][act5] · [MRA VAT Guide Sep 2026][vat-guide]
- **Exempt supplies** — Not subject to VAT and no input tax credit (First Schedule). Includes tap/well water, raw vegetables, specified fish (`0302.71.00`, `0305`, etc.), dairy produce, natural honey and infant milk, wheat flour (`1101.00.10`), ordinary bread (`1905.90.20`), specified cooking oil, fuel, sanitary towels and tampons, specified medical equipment and medical services, educational services, licensed banking services and life insurance, and residential property rental and sale. Mixed-supply input tax is apportioned under section 32(2) and the Fourth Schedule using `A x B/C` (if `B/C` exceeds `0.95`, all input tax is deductible). [VAT Act, s 32(2) and First Schedule][vat-act] · [Act No. 15 of 2025, s 2][act15-25] · [Act No. 5 of 2026, s 9][act5] · [MRA VAT Guide Sep 2026][vat-guide]

## Registration and non-resident digital services

- **Ordinary mandatory registration** — Under section 11(1)(a) as substituted by *Act No. 5 of 2026* (and MRA September 2026 guides), a person making taxable supplies or conducting a mining project must register if annual business turnover of taxable supplies is, exceeds or is expected to exceed **MWK 50,000,000 per annum**. [Act No. 5 of 2026, s 4][act5] · [MRA Registration Guide Sep 2026][reg-guide]
- **Non-resident digital services (from 14 April 2026)** — *Act No. 5 of 2026* brought digital services (streaming, cloud computing, software downloads/subscriptions, online advertising, digital marketplace facilitation, e-books, mobile apps) within VAT based on the consumer's usual residence (`s 26(3)`). Non-resident digital service suppliers, intermediaries and electronic marketplace operators must register **regardless of the MWK 50,000,000 threshold** (`s 11(1)(b)`) and may not deduct input tax (`s 30(3)(b)`). [Act No. 5 of 2026, ss 2–8][act5] · [MRA Registration Guide Sep 2026][reg-guide]
- **Voluntary registration and deadline** — Businesses below MWK 50,000,000 may apply for voluntary registration under section 11(11) if they have a fixed place of abode/business, keep proper accounting records, submit regular returns, are fit and proper and are making taxable supplies (Commissioner General decides within 30 days). Mandatory registrants must apply online via Msonkho Online **within 30 days** of meeting or expecting to meet the threshold; registration takes effect on the 1st day of the following month. [VAT Act, s 11(11)][vat-act] · [MRA Registration Guide Sep 2026][reg-guide]

## Returns, reverse charge and Electronic Invoicing System (EIS)

- **Monthly VAT return and payment** — Under section 34, taxable persons account monthly and file (`VAT3` online via Msonkho Online) and pay **on or before the 25th day** of the month following the tax period (nil returns are mandatory). Failure to register or file triggers entity penalties of 500 currency points for the first month and 50 currency points per subsequent month (`TAA ss 88 and 92`, where 1 currency point = MWK 1,000), plus 20% late-payment penalty and interest (`ss 85 and 87`). [VAT Act, s 34][vat-act] · [MRA Completing the VAT Return Sep 2026][vat-return] · [MRA VAT Penalties Sep 2026][vat-penalties]
- **Reverse charge on imported services** — Under sections 7(1)(c) and 8(c) (and MRA VAT Guide Ch. 11), the recipient of imported taxable services accounts for VAT via reverse charge. Registered persons making 100% taxable supplies offset output and input VAT (net MWK 0); mixed-supply businesses apportion input VAT under section 32(2); unregistered or exempt importers remit full VAT. [VAT Act, ss 7(1)(c) and 8(c)][vat-act] · [MRA VAT Guide Sep 2026][vat-guide]
- **Electronic Invoicing System (EIS)** — Following *Act No. 14 of 2024* (s 11D) and the *VAT (Electronic Invoicing System) Regulations, 2025* (published 9 January 2026), EIS replaced Electronic Fiscal Devices (EFDs). The transition ended on **31 January 2026**; invoices issued from legacy EFDs after 31 January 2026 are not acceptable for claiming input tax. [Act No. 14 of 2024, s 7][act14-24] · [MRA EIS notice][eis-notice]

**Example (VAT pricing and mixed-supply apportionment).** A wholesaler sells standard-rated goods for MWK 7,500 (exclusive of VAT) after purchasing them for MWK 6,000 (exclusive of VAT). Input VAT is `6,000 x 17.5% = 1,050` (MWK 1,050) and output VAT is `7,500 x 17.5% = 1,312.50` (MWK 1,312.50), giving net VAT payable of **MWK 262.50** (`1,312.50 - 1,050 = 262.50`). Separately, a mixed-supply store with MWK 300,000 taxable sales out of MWK 900,000 total sales (`300,000 / 900,000 = 0.3333`) and MWK 10,000 common electricity input VAT claims **MWK 3,333.33** (`10,000 x 300,000 / 900,000 = 3,333.33`).

[vat-act]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/90e7cd40-7761-46f6-9b5a-a0e072208879/content
[act37]: https://www.mra.mw/admin/storage/download_files/1767960417_Value%20Adde%20Tax%20%28Amendment%29%20%28NO.%202%29%20ACT.pdf
[act14-24]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/f90f7edf-5012-4ad7-a6f7-bc9866c31195/content
[act15-25]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/d650225f-a811-49bf-aa40-f4757d8c7225/content
[act5]: https://elibrary.rat.gov.mw/server/api/core/bitstreams/21540b28-6bfd-45b5-a910-b80f13db59b4/content
[mra30]: https://www.mra.mw/admin/storage/download_files/1767182853_NEW%20TAX%20MEASURES.pdf
[mra31]: https://www.mra.mw/admin/storage/download_files/1767952247_NEW%20TAX%20MEASURES...pdf
[mra-mar26]: https://www.mra.mw/admin/storage/download_files/1774423425_NEW%20TAX%20MEASURES%20UNDER%20AMENDED%20TAXATION%20AND%20VALUE%20ADDED%20TAX%20LAWS%20%20March%202026.pdf
[customs]: https://www.mra.mw/admin/storage/download_files/1768232611_NEW%20CUSTOMS%20AND%20EXCISE%20MEASURES.pdf
[eis-notice]: https://www.mra.mw/admin/storage/download_files/1769007736_003%20TRANSITION%20FROM%20ELECTRONIC%20FISCAL%20DEVICES%20TO%20THE%20ELECTRONIC%20INVOICING%20SYSTEM.pdf
[vat-guide]: https://www.mra.mw/admin/storage/download_files/1793197797_1.%20VAT%20Guide%20(003)%20reviewed%2029092026.docx
[reg-guide]: https://www.mra.mw/admin/storage/download_files/1793197694_3.%20Registration%20Guide%20reviewed%2030-9-2026.docx
[vat-return]: https://www.mra.mw/admin/storage/download_files/1793197588_5.%20Completing%20the%20VAT%20Return%20(002)%20reviewed%2030-9-2026.docx
[vat-penalties]: https://www.mra.mw/admin/storage/download_files/1793197215_13.%20Penalties%20and%20Fines-%2030-9-2026.docx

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
