---
name: sz-vat-gst
description: "Value Added Tax for Eswatini (2026) — 15% standard rate, SZL 900,000 registration threshold, 20-day filing/payment deadline, 30-day reverse charge, LN 130 of 2025 exemptions/zero-ratings and LN 111 of 2026 electronic fiscalisation. Pending local-accountant review."
jurisdiction: SZ
category: international
tax_year: 2026
last_updated: 2026-12-15
version: 1.4
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Eswatini VAT

Eswatini levies Value Added Tax (VAT) under the Value Added Tax Act, 2011 (Act No. 12 of 2011), administered by the ERS. Amounts below are in emalangeni (`SZL`).

## Rates, zero-rated and exempt supplies

- **Standard VAT rate (`15%`):** **15%** on taxable supplies of goods and services and on taxable imports, effective 1 August 2018 under the Value Added Tax (Rates) (Amendment) Regulations, 2018 (Legal Notice No. 112 of 2018, reg 2, made under `s 84(2)` amending Legal Notice No. 52 of 2012 reg 3(1)). [VAT Rates Regulations 2018 (LN 112 of 2018)][ln-112-2018] · [ERS Eswatini VAT][vat]
- **Zero-rated supplies (`0%`, Second Schedule):** Exports of goods and services, international transport, agricultural inputs, prescribed staple foodstuffs (brown bread, maize, maize meal, samp, dried beans, dairy products, rice, fresh vegetables/fruit, cooking oil, fresh eggs), petrol/diesel/LPG/paraffin, approved textbooks and prescribed medicines. **Legal Notice No. 130 of 2025** (17 December 2025) added zero-rating for **sanitary pads, sanitary towels or tampons**, **reusable nappies**, **fresh mealies (`lifutfo`)** and expanded medical/surgical supplies. [VAT Act 2011, s 24(4) & Second Sch][vat-act] · [LN 130 of 2025][ln-130-2025] · [ERS Zero-Rated Supplies][zero-rated]
- **Exempt supplies (First Schedule):** Financial services, insurance services, residential land and letting (excluding commercial premises, hotel/holiday accommodation or residential stays <= 45 days), passenger transport (except registered tour operators), education, medical/dental/nursing services, social welfare and domestic electricity. **Legal Notice No. 130 of 2025** exempted **tap water and wastewater services for domestic consumption**, **investment-grade gold (99.5%) and silver (99.9%)** supplied to licensed financial institutions with Central Bank approval, and accompanied traveller imports up to **SZL 10,000** per traveller (`SZL 1,000` for hawkers). [LN 130 of 2025][ln-130-2025] · [ERS Exempt Supplies][exempt] · [2026-27 Budget Speech, para 162][budget-2026]

## Registration thresholds

- **Compulsory registration (`SZL 900,000`):** Businesses whose annual taxable turnover exceeds **SZL 900,000** (or are reasonably expected to reach `SZL 900,000`) must register. The threshold increased from `SZL 500,000` effective **1 July 2024** (`2024 Budget Speech para 143` and ERS Registration guidance; note the Gazette Legal Notice under `s 6(2)` enacting `SZL 900,000` is not hosted online on `ers.org.sz`). Under `s 6(1)`, a person must apply **within 20 days** of the end of any three-calendar-month period in which taxable supplies exceed one-quarter of the annual threshold (`SZL 225,000`), or at the start of any three-month period expected to exceed it. National, regional and local public authorities making taxable supplies must register from commencement regardless of turnover (`s 6(5)`). [VAT Act 2011, s 6(1)–(2), (5)][vat-act] · [2024 Budget Speech, para 143][budget-2024] · [ERS VAT Registration][vat-reg]
- **Voluntary registration:** Businesses below `SZL 900,000` may apply voluntarily (`s 6(4)`), subject to fixed place of business, record-keeping and compliance checks. [VAT Act 2011, s 6(4)][vat-act] · [ERS VAT Registration][vat-reg]

## Filing, imports, reverse charge and fiscalisation

- **Monthly tax period and 20-day due date:** The standard tax period is **one calendar month** (`s 31(1)`). Every taxable person must file a VAT return and pay tax due **within 20 days after the end of the tax period** (`ss 32(1), 39(1)(a)`). Late returns and late payments attract **2% per month or part thereof** (`s 72(2)–(3)`), or **SZL 250 per month** where no tax is payable (`s 72(4)`, inserted by VAT (Amendment) Act, 2022 s 16(c)). [VAT Act 2011, ss 31(1), 32(1), 39(1)(a), 72][vat-act] · [VAT Amendment Act 2022, s 16(c)][vat-amend-2022]
- **Reverse charge on imported services (`s 4(c)`, `reg 18`):** **15%** VAT applies to imported taxable services received by persons without a full right to input tax deduction; the declaration and payment are due **within 30 days of the invoice date**. Private individuals are subject to reverse charge only where imported services exceed **SZL 5,000 per month** (`VAT Regulations, reg 18(2)`). [VAT Act 2011, s 4(c)][vat-act] · [VAT Regulations, reg 18][vat-regs] · [ERS Reverse Charge][reverse-charge]
- **VAT on imported goods (`s 4(b)`):** **15%** import VAT is charged on the customs value of imported goods plus customs duty at entry (`ers_vat_eswatini.html`). [VAT Act 2011, s 4(b)][vat-act] · [ERS Eswatini VAT][vat]
- **Electronic fiscalisation (`Legal Notice No. 111 of 2026`):** Published 20 July 2026 under `s 85`, inserting paragraph `1bis` in the Third Schedule to authorise electronic tax invoices, fiscal receipts, credit notes and debit notes issued via Commissioner-authorised electronic fiscal devices (EFDs) or electronic systems. [LN 111 of 2026 (Fiscalisation)][ln-111-2026]

**Example (imported service by a non-registered / exempt business):** On a `SZL 100,000` foreign service invoice, reverse-charge VAT is `100,000 * 15% = 15,000` (`SZL 15,000`), payable to ERS within 30 days of invoice date alongside any applicable 15% non-resident withholding tax (`100,000 * 15% = 15,000`, leaving `85,000` net paid to the supplier, total cost `100,000 + 15,000 = 115,000`).

[vat-act]: https://www.ers.org.sz/documents/ValueAddedTaxAct2011.pdf
[vat-amend-2022]: https://www.ers.org.sz/documents/TheValueAddedTaxAmendmentAct2022.pdf
[vat-regs]: https://www.ers.org.sz/documents/TheVATRegulations.pdf
[ln-112-2018]: https://www.ers.org.sz/documents/VATRateAmendmentRegulation2018.pdf
[ln-130-2025]: https://www.ers.org.sz/documents/THE_VALUE_ADDED_TAX_ACT_LEGAL_NOTICE_30_OF_2025.pdf
[ln-111-2026]: https://ers.org.sz/whatsnew-file/1784553812821-VAT_Act_Amendment_of_Third_Schedule_2026__Fiscalisation_.pdf
[budget-2024]: http://parliament.gov.sz/media/speeches/budget/2024.pdf
[budget-2026]: https://ers.org.sz/whatsnew-file/1772201986460-2026_27_FY_Budget_Speech_2026.pdf
[vat]: https://www.ers.org.sz/VAT/Eswatini
[vat-reg]: https://www.ers.org.sz/Registration
[zero-rated]: https://www.ers.org.sz/VAT/ZeroRated
[exempt]: https://www.ers.org.sz/ExemptSupplies
[reverse-charge]: https://www.ers.org.sz/ReverseCharge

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
