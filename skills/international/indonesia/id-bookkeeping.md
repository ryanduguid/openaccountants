---
name: id-bookkeeping
description: "Classify Indonesian bookkeeping and tax transactions for pembukuan, pencatatan and NPPN. Covers the tax records obligation, the documented NPPN choice, the KLU coefficient and location, cash and accrual, record retention, transaction classification, current Coretax annual return attachments and the Article 9 expense treatment. Use the individual income tax, corporate income tax, VAT and payroll guides for their separate calculations. Forms 1770 and 1771 are legacy references for older periods."
jurisdiction: ID
category: bookkeeping
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: RILIA PUTRI
review_status: pending_review
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# ID Bookkeeping

## Indonesia Bookkeeping (Pembukuan & NPPN) Skill v1.0

Pembukuan means full books. Pencatatan means the simpler records applicable to eligible taxpayers. NPPN estimates net income from qualifying gross turnover using the applicable percentage.

Use this guide to classify money movements before the separate tax calculation. Use id-income-tax for individual income, id-corporate-tax for corporate income and indonesia-vat for VAT. The December 2026 amendments await practitioner review.

> **Accountant-reviewed.** Rates and thresholds reviewed against the cited authorities by **RILIA PUTRI** on 2026-06-03; the sign-off is recorded in the frontmatter (`reviewed_by`) and on the roster in `PARTNERS.md`. The verified figures are stated in the sections below with their sources (the separate "Verified rates & thresholds" list that carried them was folded into the body on 2026-09-29). Items the review flagged for clarification are excluded from that sign-off and remain marked in the text.

## Section 1 -- Quick Reference

**Quick Reference**

| Field | Value |
| --- | --- |
| Country | Republic of Indonesia |
| Currency | IDR. Obtain the applicable permission and scope before relying on a different bookkeeping language or currency. |
| Tax year | Confirm the accounting year actually used and any approved change. Calendar-year examples use 1 January to 31 December. |
| Tax authority | Direktorat Jenderal Pajak (DJP), Ministry of Finance |
| Filing portal | Coretax DJP (rolled out under PMK 81/PMK.03/2024). Replaces legacy e-Filing / e-SPT / DJP Online for SPT submission from 2025 onwards. |
| Forms (individuals) | Use the Coretax annual individual return for the applicable period. See Section 7 for the relevant domestic business or professional income attachment. |
| Forms (companies) | Use the Coretax annual PPh Badan return and the financial statement reconciliation attachment for the selected sector. |
| Pembukuan obligation | Check Article 28 and the applicable record-keeping exception. NPPN for ordinary business or professional turnover is an eligible individual option. |
| Pencatatan + NPPN option | Qualifying ordinary gross turnover is below IDR 4.8 billion in the tax year. Verify the notice period and evidence. |
| Record retention | Retain books, records and supporting material for 10 years in Indonesia. |
| Cash vs accrual | Confirm the applicable accounting method or notification and its consistent use. Verify DGT approval of a change where required. |
| Bahasa and format | Use the statutory local language, units and format, subject to an applicable approval. |

### Primary legislation cited throughout

Use Article 28 of the General Tax Provisions and Procedures Law (KUP), Articles 6, 9, 10, 11 and 14 of the Income Tax Law, the relevant Coretax regulation and the effective tax period.

## Section 2 -- Who Must Do What

### Decision tree -- which regime applies

- **Ordinary books.** Article 28 generally requires books for corporate taxpayers in Indonesia and individuals conducting a business or independent profession. Check the statutory exceptions for individuals allowed to keep records. Establish the actual taxpayer, period and activity before choosing a method. [KUP Law, article 28](https://pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf) · [Coretax regulation, PMK 81/2024](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024).
- **Records and NPPN.** An eligible individual business or independent professional can use NPPN for ordinary gross turnover below IDR 4.8 billion in one tax year and must keep records and notify DJP. Check the precise tax year, aggregated activities and notice evidence. [Income Tax Law, article 14](https://www.pajak.go.id/sites/default/files/2023-05/SDSN%202023%207.1_0.pdf#page=205) · [DJP 2026 NPPN notice](https://pajak.go.id/id/pengumuman/penyampaian-pemberitahuan-nppn-melalui-coretax-djp-tahun-pajak-2026).
- **Separate final tax.** The 0.5% final regime has its own activity, entity, inclusive turnover and transition tests. PP 20/2026 amended PP 55/2022 from 22 April 2026. Verify eligibility separately before classifying receipts for it. [PP 20/2026, articles I–III](https://jdih.kemenkeu.go.id/api/download/d057ff82-50e7-4127-b66b-f704a36f071d/2026pp020.pdf).

### Switching regimes

Check the relevant year, the existing method and the accepted notice or approval. Confirm the transition before switching between full books, NPPN and a separate final regime.

## Section 3 -- Required Inputs (Intake Checklist)

**Required Inputs (Intake Checklist)**

| # | Input | Why |
| --- | --- | --- |
| 1 | Taxpayer identity appropriate to the return | Match the registered entity and period. |
| 2 | Applicable registered activity and each operating location | Check the NPPN coefficient and the applicable Coretax sector. |
| 3 | Gross turnover and supporting records for the relevant year | Apply the correct threshold, aggregation and transition. |
| 4 | NPPN notice and receipt, if used | Confirm the deadline and accepted notice. |
| 5 | Cash or accrual basis declaration | Must match prior years. |
| 6 | Bank statements (all business accounts, full year) | Classification source. |
| 7 | Cash book / petty cash log | Off-bank revenue. |
| 8 | E-faktur PPN data (if PKP) | Cross-check sales and input VAT. |
| 9 | Withholding and collection evidence | Check the taxpayer, tax type and whether an amount is a credit or final tax. |
| 10 | Asset register + depreciation method (Pasal 11 UU PPh) | Capital allowances. |
| 11 | Loan agreements, leases and related-party contracts | Confirm actual terms and applicable classification, deduction and documentation rules. |
| 12 | Inventory count + valuation method (FIFO or WAvg; LIFO prohibited) | COGS. |

### Refusal catalogue -- DO NOT proceed; escalate to reviewer

**Refusal catalogue**

| Code | Trigger | Why refused |
| --- | --- | --- |
| R-ID-1 | Taxpayer is a PE of a foreign entity (BUT) | Specific Pasal 5 rules + PER on BUT — out of scope. |
| R-ID-2 | Mining, oil & gas, or shariah banking | Sector-specific PSAK and PMK regimes — out of scope. |
| R-ID-3 | Foreign-language or currency books | Verify the statutory permission and covered period. |
| R-ID-4 | Controlled transactions or cross-border financing | Establish the relevant documentation and deduction rules under [PMK 172/2023](https://jdih.kemenkeu.go.id/dok/pmk-172-tahun-2023). |
| R-ID-5 | The separate 0.5% final regime might apply | Verify the period and eligibility in the individual or corporate income tax guide. |
| R-ID-6 | Yayasan / koperasi / educational entity with concessional treatment | Specific Pasal 4 ayat 3 exclusions need separate review. |
| R-ID-7 | Applicable NPPN activity, location or coefficient is unconfirmed | Obtain the current schedule and taxpayer evidence before applying the coefficient. |
| R-ID-8 | Crypto, derivatives or capital-market income | Determine the actual tax treatment in the applicable specialist guide. |
| R-ID-9 | An applicable NPPN notice is missing or late | Check the return basis and actual evidence before computing. |
| R-ID-10 | Mixed regime: pembukuan for part of the year, NPPN for part | Not allowed -- pick one regime per tax year. |

### What pembukuan means

- **Bookkeeping evidence.** Keep good-faith records of the business and preserve the links amongst ledgers, stock and asset records, statements and underlying transactions. Confirm the applicable bookkeeping language and currency and any approval for a different arrangement. [KUP Law, article 28(3), (4), (7) and (8)](https://pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf).
- **Accounting method.** Apply the actual permitted method consistently. Check the Article 28(6) approval requirement for a change in bookkeeping method or year and the separate eligibility and notice for Coretax cash-basis bookkeeping. [KUP Law, article 28(5)–(6)](https://pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf) · [PMK 81/2024, articles 448–457 as amended](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024).
- **Record retention.** Keep books, records and their supporting documents, including electronic data, for 10 years in Indonesia. Establish the applicable storage location for the taxpayer. [KUP Law, article 28(11)](https://pajak.go.id/sites/default/files/2022-04/Compilation%20Into%20Single%20Document%20Of%20Taxation%20Laws.pdf) · [PMK 81/2024](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024).

### NPPN notice and records

- **Notice.** The ordinary NPPN notice is due within the first 3 months of the tax year. For the January to December 2026 tax year the DGT states 31 March 2026. Check the separate notice rule when first registered during the year. A taxpayer who misses the applicable notice is treated as having chosen books. [PER-17/PJ/2015, article 2](https://pajak.go.id/id/peraturan/6GlV8o41oV-per-17-pj-2015) · [DJP 2026 NPPN notice](https://pajak.go.id/id/pengumuman/penyampaian-pemberitahuan-nppn-melalui-coretax-djp-tahun-pajak-2026) · [PMK 81/2024, article 455 as amended](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024).
- **Record-keeping failure.** During an examination the authority can estimate net income with the applicable schedule if required books, records or supporting material are missing or withheld. Check the separate assessment and sanction provisions for the actual failure. [Income Tax Law, article 14](https://www.pajak.go.id/sites/default/files/2023-05/SDSN%202023%207.1_0.pdf#page=205) · [PER-17/PJ/2015, article 3](https://pajak.go.id/id/peraturan/6GlV8o41oV-per-17-pj-2015).

## Section 6 -- NPPN coefficients

- **Coefficient selection.** PER-17/PJ/2015 applies from tax year 2016 and displaced KEP-536/PJ./2000. Select the applicable schedule using the taxpayer's verified activity and region. For multiple activities, compute each qualifying amount by applying that activity's percentage to its gross turnover and add the results. The percentage gives deemed net income. Keep transactions and underlying evidence by activity and check separately how any final or excluded income is classified. [PER-17/PJ/2015, articles 4–9 and Annex I](https://pajak.go.id/id/peraturan/6GlV8o41oV-per-17-pj-2015) · [PMK 81/2024, articles 448–455 as amended](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024).

Hold the calculation if the applicable classification or coefficient remains uncertain. Record the evidence or decision needed. Refer VAT questions to the separate VAT guide.

## Section 7 -- Transaction Classification

### How to map a transaction to the annual return

Identify the underlying transaction from its invoice, receipt and companion records. First classify its substance. Then reconcile the applicable source, period, tax payment or credit and reporting attachment. Match recorded withholding to the payer's evidence and reconcile gross income to the settlement.

- **Individual annual return.** For tax year 2025 onwards, match the Coretax parent form and the generated attachments to the taxpayer's facts. Domestic income from a business or independent profession using pencatatan ordinarily appears in Lampiran 3A-4. Determine the applicable attachment for books, final tax, foreign income and actual credits separately. Check the correction transition where applicable. [PER-11/PJ/2025, individual annual attachments](https://www.pajak.go.id/sites/default/files/lampiran/PER-11_PJ_2025_0.pdf#page=70) · [PER-12/PJ/2026](https://www.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026).
- **Corporate annual return.** For current Coretax PPh Badan, select the applicable activity sector in the parent form and complete its Lampiran 1 financial statement reconciliation. Keep commercial amounts, fiscal adjustments, final or excluded items and credits identifiable. Confirm the exact return fields and accepted filing for the actual period. [DJP corporate Coretax workflow](https://www.pajak.go.id/id/coretaxpedia/lapor-spt-tahunan-badan).

Forms 1770 and 1771 in older records refer to the legacy annual forms. Check the actual historical return and authority for those periods.

| Working paper bucket | Evidence and treatment |
| --- | --- |
| Sales and professional receipts | Match invoices, cash and settlements. Use qualifying gross receipts for NPPN and reconcile documented returns and withholding. |
| Cost of goods sold and business expenses | Under full books, reconcile the classified commercial cost to its applicable fiscal treatment. NPPN uses the deemed net calculation. |
| Final-tax and excluded income | Identify the applicable authority and reconcile separately from ordinary income. |
| Capital assets and funding | Distinguish an asset purchase, equity, loan principal and the related costs or interest. |
| Owner drawings and private expenses | Record owner movements separately and apply the applicable fiscal adjustment. |
| Withholding and instalments | Match the tax type, actual receipt and return to establish the eligible credit. |

## Section 8 -- Pasal 9 UU PPh: Non-Deductible Expenses

Apply Articles 6 and 9 to determine the fiscal adjustment for each amount in the books. Where an item has a statutory exception, verify the facts and the operative implementing rules.

**Pasal 9(1) Non-Deductible Expenses**  _(Pasal 9(1) UU PPh)_

| Pasal 9(1) | Item | Notes |
| --- | --- | --- |
| a | Profit distributions | Classify the distribution separately from operating expenses. |
| b | Personal-benefit expenses of shareholders/partners | Private vehicle, family travel, personal insurance. |
| c | Reserves and provisions | Check the statutory and current implementing exceptions for the actual activity. |
| d | Self-paid health/life/accident/endowment premiums (individual) | Employer-paid for employees may be deductible as compensation. |
| Benefits in kind | Apply the current compensation and deduction rules | Check Article 6 and [PMK 66/2023](https://jdih.kemenkeu.go.id/dok/pmk-66-tahun-2023). |
| f | Excessive related-party compensation | Only arm's-length portion deductible. |
| g | Gifts, aid, donations | Exception: approved zakat / disaster relief. |
| h | PPh on taxpayer's own income | Never deductible. Third-party withholdings are credits, not expenses. |
| i | Personal living expenses | Private rent, groceries, school fees. |
| j | "Salary" to members of firma/CV (capital not in shares) | Treated as profit distribution. |
| k | Administrative tax penalties (UU KUP sanksi) | Always added back. |

Separate private and business use using the payer's actual evidence and a documented allocation. Hold the deduction if the necessary facts remain unavailable.

## Section 9 -- Worked Example

### Scenario

In this fictional 2025 case, Andi is an Indonesian resident independent designer. Assume his total qualifying gross turnover for 2025 is below IDR 4.8 billion, he has a timely acknowledged NPPN notice and the correct coefficient is 50%. The coefficient is an input to this case.

### Bank statement extract (BCA business account, Jan-Dec 2025)

**Bank statement extract (BCA business account, Jan-Dec 2025)**

| Date | Description | Amount IDR | Classification | Notes |
| --- | --- | --- | --- | --- |
| 12 Jan | Invoice 001 | +18,500,000 | Peredaran bruto | The example assumes an IDR 18,870,000 invoice and IDR 370,000 shown on a separate withholding receipt. Obtain the actual tax type and credit evidence. |
| 25 Jan | Sewa kantor co-working | -2,500,000 | Beban usaha (rent) | NPPN: NOT separately deductible. |
| 03 Feb | Cash -- penjualan tunai project A | +6,000,000 | Peredaran bruto | Add to gross. |
| 18 Feb | Adobe Creative Cloud | -812,000 | Beban usaha (software) | NPPN: ignored. Flag for PPN-PMSE. |
| 06 Mar | Penarikan biaya rumah tangga | -5,000,000 | Prive | Pasal 9(1)(b) -- never deductible. |
| 15 May | Invoice from a domestic customer | +24,500,000 | Peredaran bruto | The example assumes IDR 25,000,000 gross and IDR 500,000 supported by a withholding receipt. |
| 30 Jun | Recorded PPh 25 instalments | -1,200,000 | Prepaid income tax | Match the actual instalment receipts and periods. |
| 08 Aug | Refund to client (project cancelled) | -3,000,000 | Reduction of peredaran bruto | Retur penjualan. |
| 12 Sep | Bank interest | +84,000 | Separate bank interest | The example assumes final treatment supported by the bank receipt. Verify the actual classification. |
| 30 Nov | Settlement from a foreign customer | +19,200,000 | Business gross receipt | The example assumes this IDR amount. Verify the underlying source, conversion and withholding treatment for an actual return. |

### NPPN computation at the assumed 50%

**NPPN computation at the assumed 50%**

| Item | IDR |
| --- | --- |
| Peredaran bruto (domestic clients) | 18,870,000 + 6,000,000 + 25,000,000 - 3,000,000 = 46,870,000 |
| Peredaran bruto (foreign clients) | 19,200,000 |
| Total peredaran bruto | 66,070,000 |
| NPPN% (50%) × peredaran bruto | 33,035,000 |
| Penghasilan neto dari pekerjaan bebas | 33,035,000 |
| Plus: bank interest -- FINAL TAX, not added to ordinary base | (excluded) |
| Less: PTKP (TK/0 hypothetically -- IDR 54,000,000) | (54,000,000) |
| Penghasilan Kena Pajak | Nil under these case assumptions. |
| Payments and withholding to reconcile | IDR 370,000 + IDR 500,000 in assumed withholding and IDR 1,200,000 in stated instalments total IDR 2,070,000. Establish the actual credits and any balance or refund separately. |

- **Worked 2025 NPPN calculation.** The fictional receipts total IDR 66,070,000 after the refund. At the assumed 50% coefficient, deemed net income is IDR 33,035,000. Assuming TK/0 status and the IDR 54,000,000 personal allowance, ordinary taxable income is nil. The IDR 2,070,000 of stated withholding and instalments requires separate reconciliation. Check the actual activity, location, notice, coefficient, allowance and accepted credits before establishing any refund. [PER-17/PJ/2015, articles 4–9](https://pajak.go.id/id/peraturan/6GlV8o41oV-per-17-pj-2015) and [DJP individual income calculation and PTKP](https://www.pajak.go.id/id/mekanisme-penghitungan-pajak-penghasilan-orang-pribadi).

## Section 10 -- Evidence to confirm

Confirm the actual turnover, accounting method, notice, activity code and schedule before applying a method or coefficient. Establish the applicable foreign-currency conversion, income category, inventory method, capital treatment and eligibility for withholding credits from the actual facts. Mark unresolved items in the working paper with the evidence needed.

## Section 11 -- Sources

Use the linked accounting, notice and Coretax instruments for the relevant year and keep the accepted data and returns in the engagement file.

- **Fiscal expense adjustments.** Apply Articles 6 and 9 to the actual expense and any statutory exception. For compensation in kind, check the deduction conditions and the applicable rules on benefits and reimbursements. [Income Tax Law as amended by Law 7/2021](https://jdih.kemenkeu.go.id/api/download/a9faab97-aca7-4f87-9fdc-faa8123d1454/7TAHUN2021UU.pdf) · [PMK 66/2023](https://jdih.kemenkeu.go.id/dok/pmk-66-tahun-2023).

## Section 12 -- Output Contract

When this skill is invoked to classify a transaction set, produce:

1. **Working paper (CSV or table)** with the date, counterparty, IDR amount, classification, applicable return attachment, withholding and VAT flags, evidence and any open case item.
2. **Regime summary** naming the method, year, notice and, for NPPN, the activity, location, supported percentage and authority.
3. **Reviewer brief** listing the unresolved inputs and their effect on the calculation or reporting.
4. **Sources block** -- every cited Pasal / PMK / KEP that materially drove a classification.
5. **Sign-off checklist** -- pre-populated for the credentialed reviewer (Konsultan Pajak Bersertifikat / Akuntan Publik / Kuasa Hukum Pajak per UU Konsultan Pajak draft & PMK 111/PMK.03/2014).

No SPT figure leaves this skill without a numbered citation. No NPPN coefficient leaves this skill without a "TBC verified against current KEP/PER on [date]" note.

## End of skill.

*End of skill.*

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
