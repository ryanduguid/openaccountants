---
name: id-payroll-pph21
description: Use this skill whenever asked to calculate, review, or advise on Indonesian payroll — PPh 21 (income tax withholding), BPJS Kesehatan (health insurance), BPJS Ketenagakerjaan (JHT, JP, JKK, JKM employment social security), biaya jabatan, or PTKP thresholds. Trigger on phrases like "PPh 21", "PPh Pasal 21", "pajak penghasilan", "BPJS", "gaji Indonesia", "payroll Indonesia", "potong pajak karyawan", "TER PPh 21", "PTKP", or any Indonesia employment income tax / social security request. ALWAYS read this skill before touching any Indonesia payroll or PPh 21 work.
version: 1.2
jurisdiction: ID
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: RILIA PUTRI
review_status: pending_review
depends_on:
  - payroll-workflow-base
category: payroll
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Indonesia payroll withholding and contributions

Use this guide to prepare ordinary 2026 PPh 21 withholding for a resident permanent employee. Obtain employment classification, payroll dates, the DJP-accepted taxpayer identifier and documented family status. Match each social contribution to the applicable employee class and BPJS bill.

**RILIA PUTRI** reviewed the earlier rates and thresholds on 2026-06-03. Changes since that review and the application to a particular payroll await practitioner review.

| Field | Value |
| --- | --- |
| Contributor | Open Accountants Community |
| Validated by | Pending — requires sign-off by a qualified Indonesian tax consultant |

## Calculate ordinary withholding

For tax periods from 1 January 2024, calculate PPh 21 for a permanent employee using the monthly effective rate (TER) and that period's taxable gross income in each period before the last tax period. The last tax period is December or the relevant earlier final period under PMK 168. Apply the annual or part-year article 17 calculation in that last period and subtract PPh 21 already withheld in the preceding periods. Check the specific rule when employment ends or Indonesian tax residence begins or ends during the year. [PP 58/2023 arts 2–4](https://jdih.kemenkeu.go.id/download/e47c3fc4-a912-4bf1-bcad-335fee3f71f8/2023pp058.pdf) · [PMK 168/2023 arts 1 and 13–15](https://pajak.go.id/id/peraturan/petunjuk-pelaksanaan-pemotongan-pajak-atas-penghasilan-sehubungan-dengan-pekerjaan-jasa-1)

Select the ordinary TER category from the applicable PTKP status at the beginning of the tax year. A applies to TK/0, TK/1 and K/0. B applies to TK/2, TK/3, K/1 and K/2. C applies to K/3. Use the rate for the employee's taxable gross income from the corresponding annex table. For example, Category A is 2% for gross income above IDR 9,650,000 and up to IDR 10,050,000. [PP 58/2023 art 2 and Annex A](https://jdih.kemenkeu.go.id/download/e47c3fc4-a912-4bf1-bcad-335fee3f71f8/2023pp058.pdf#page=4)

Build taxable gross from the applicable cash and benefits. PMK 168 includes bonuses, holiday allowance and qualifying employer-paid work accident, death and health contributions. It excludes qualifying employer-paid pension and old-age contributions under article 7. Reconcile benefits against approved amounts and confirm the tax treatment of any disputed JKK allocation before relying on the gross base. [PMK 168/2023 arts 5 and 7](https://jdih.kemenkeu.go.id/api/download/e60a82e0-b218-40f5-9d18-b924aa1e11ce/2023pmkeuangan168.pdf#page=9)

In the final-period calculation, the permanent employee position deduction is 5% of gross subject to IDR 500,000 a month and IDR 6,000,000 a year. Deduct eligible employee pension or old-age contributions paid through the employer and any other qualifying deduction under article 10. Subtract the applicable PTKP and round taxable income down to a whole IDR 1,000 for the progressive calculation. [PMK 168/2023 arts 8, 10 and 13](https://jdih.kemenkeu.go.id/api/download/e60a82e0-b218-40f5-9d18-b924aa1e11ce/2023pmkeuangan168.pdf#page=10)

PTKP under the 2016 adjustment is IDR 54,000,000 for the taxpayer, with IDR 4,500,000 for marriage and IDR 4,500,000 per eligible dependent up to 3. Check separately the conditions for combining spouses' income and the additional IDR 54,000,000 allowance. [PMK 101/PMK.010/2016 arts 1 and 3](https://www.jdih.kemenkeu.go.id/api/download/fulltext/2016/101~PMK.010~2016Per.pdf#page=2)

Apply the progressive rates to successive slices of taxable income. These individual rates apply from the 2022 tax year. [Law 7/2021 art 3, amending Income Tax Law art 17](https://pajak.go.id/index.php/id/peraturan/harmonisasi-peraturan-perpajakan)

| Taxable income slice (IDR) | Rate |
| --- | ---: |
| Up to 60,000,000 | 5% |
| Above 60,000,000 up to 250,000,000 | 15% |
| Above 250,000,000 up to 500,000,000 | 25% |
| Above 500,000,000 up to 5,000,000,000 | 30% |
| Above 5,000,000,000 | 35% |

If ordinary earlier withholding exceeds the employee's calculated PPh 21, article 21 requires the employer to return the excess with the withholding evidence by the end of the month following the final tax period. Government-borne withholding has separate rules. [PMK 168/2023 art 21](https://www.jdih.kemenkeu.go.id/api/download/e60a82e0-b218-40f5-9d18-b924aa1e11ce/2023pmkeuangan168.pdf#page=21)

Non-permanent employment has separate rules. For a covered daily or average-daily gross amount, use 0% up to IDR 450,000 and 0.5% above IDR 450,000 through IDR 2,500,000. For a covered daily amount above IDR 2,500,000, apply the article 17 rates to 50% of gross. For monthly-paid non-permanent employment, check the applicable monthly TER rule. Confirm contractor, nonresident and irregular arrangements separately. [PP 58/2023 Annex D](https://jdih.kemenkeu.go.id/download/e47c3fc4-a912-4bf1-bcad-335fee3f71f8/2023pp058.pdf#page=25) · [PMK 168/2023 arts 12 and 16](https://pajak.go.id/id/peraturan/petunjuk-pelaksanaan-pemotongan-pajak-atas-penghasilan-sehubungan-dengan-pekerjaan-jasa-1)

### Worked example

An ordinary resident permanent employee is TK/0 for all of 2026. Assume verified taxable gross of IDR 10,000,000 in each of 12 months, eligible employee pension and old-age deductions of IDR 3,600,000 for the year, and no other adjustments or incentive. Use the relevant provisions for each input. [PP 58/2023 Annex A](https://jdih.kemenkeu.go.id/download/e47c3fc4-a912-4bf1-bcad-335fee3f71f8/2023pp058.pdf) · [PMK 168/2023 annex](https://jdih.kemenkeu.go.id/api/download/e60a82e0-b218-40f5-9d18-b924aa1e11ce/2023pmkeuangan168.pdf)

| Calculation | IDR |
| --- | ---: |
| Monthly PPh 21 before the last period at 2% | 200,000 |
| Gross for 12 months | 120,000,000 |
| Position deduction | (6,000,000) |
| Eligible employee contributions | (3,600,000) |
| TK/0 PTKP | (54,000,000) |
| Taxable income | 56,400,000 |
| Annual tax at 5% | 2,820,000 |
| Withheld in 11 earlier months | (2,200,000) |
| Final-period withholding | 620,000 |

## Check BPJS contributions

For ordinary wage-earning participants, Presidential Regulation 64/2020 sets BPJS Kesehatan at 4% employer and 1% employee on the prescribed basis, with an IDR 12,000,000 monthly upper wage basis. Presidential Regulation 59/2024 provides for a review and later determination of contributions. Confirm the rate applied for the wage month, wage floor, permitted components and family enrolment using the current BPJS bill and applicable instrument. [Presidential Regulation 64/2020, amended arts 30 and 32](https://jdih.bpkp.go.id/dokumen/data_dokumen/Perpres%20Nomor%2064%20Tahun%202020.pdf#page=3) · [Presidential Regulation 59/2024, inserted art 103B](https://peraturan.bpk.go.id/Download/344279/Perpres%20Nomor%2059%20Tahun%202024.pdf#page=32)

For covered wage earners, the JHT old-age savings rate is 3.7% employer and 2% employee. The JP pension rate is 2% employer and 1% employee on the applicable pension wage basis. Confirm the annual ceiling for the wage month using the current BPJS notice and bill. Confirm bases for each programme separately. [PP 46/2015 art 16](https://peraturan.bpk.go.id/Download/28934/PP%20Nomor%2046%20Tahun%202015.pdf) · [PP 45/2015 arts 28–29](https://peraturan.bpk.go.id/Download/28931/PP%20Nomor%2045%20Tahun%202015.pdf) · [BPJS ordinary wage-earner contribution schedule](https://www.bpjsketenagakerjaan.go.id/artikel/18913/artikel-berapa-besaran-iuran-jht%2C-jkk%2C-jkm%2C-jp-dan-jkp)

For JKK work accident insurance, confirm the employer's assigned risk tier and contributions on its bill. The ordinary employer cost schedule uses 0.24%, 0.54%, 0.89%, 1.27% or 1.74% before any eligible relief. The BPJS allocation after reallocation to JKP is a separate figure. The cited temporary adjustment for eligible labour-intensive businesses was extended through the January 2026 dues. Check any later period relief and the employer's actual eligibility. [PP 7/2025 arts 4, 6 and 9](https://jdih.kemenkeu.go.id/api/download/cdb7e0ef-fa1a-43f4-953e-792cecb57321/2025PP007.pdf) · [PP 36/2025 art I](https://peraturan.go.id/files/pp-no-36-tahun-2025.pdf)

From 7 February 2025, the amended JKP job loss contribution is 0.36% of the applicable monthly wage, capped at an IDR 5,000,000 wage base. It is funded by 0.22% from the central government and 0.14% reallocated from JKK. Reconcile the split to the BPJS information without charging an additional JKP employee deduction. [PP 6/2025 art I, amending PP 37/2021 art 11](https://jdih.kemenkeu.go.id/api/download/909a0028-c6d2-476b-8692-97a800fafe56/2025PP006.pdf)

Obtain the actual JKM death insurance charge, any JKK reallocation and the JP pension ceiling from the employer's current BPJS documents. Confirm the authority for the billing treatment before using these inputs in the employer cost, take-home or taxable gross calculation.

## Keep records and file through Coretax

Use the PPh 21/26 reporting route in Coretax and reconcile the ordinary payment by the 15th and monthly return by the 20th of the following month. Check adjustments for non-business days and special periods. Keep the calculation, payment, withholding slips and accepted return receipts. [DJP Coretax payment and filing deadlines](https://pajak.go.id/id/coretaxpedia/batas-waktu-pelaporan-pembayaran) · [PMK 81/2024 as amended](https://jdih.kemenkeu.go.id/dok/pmk-81-tahun-2024/files)

Use BPMP for covered permanent employees in periods before the last period and BPA1 for the last period. Provide the BPA1 by one month after the final period ends. Use the applicable form for other recipient classes, and confirm the person's registered identifier and the actual accepted slip. [DJP PPh 21 annual slip instructions](https://pajak.go.id/sites/default/files/2025-12/Pembuatan%20Bukti%20Pemotongan%20PPh%20Pasal%2021-Tahunan%20A1%20%20%281%29.pdf#page=6) · [PER-11/PJ/2025 as amended by PER-12/PJ/2026](https://stats.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

For corrections submitted from 1 October 2026 for periods from January 2025, apply the amended reporting and correction rules. Verify the authorised signatory, the applicable Annex A, the full corrected return and the treatment of earlier payments, refund decisions and any overpayment carried forward. [PER-12/PJ/2026 arts I–II](https://stats.pajak.go.id/id/peraturan/yNdK4DJlB8-per-12-pj-2026)

For an ordinary calendar-year individual who must file, the annual return is due within 3 months after year end. For tax years from 2025, confirm the Coretax individual return and relevant schedules and reconcile the actual employment slips. Check any extension, special period or separate taxable income. [DJP filing deadlines](https://www.pajak.go.id/index.php/id/batas-waktu-lapor) · [PER-11/PJ/2025, individual annual return](https://www.pajak.go.id/id/peraturan/ketentuan-pelaporan-pajak-penghasilan-pajak-pertambahan-nilai-pajak-penjualan-atas-0)

## Check the 2026 government-borne withholding incentive

PMK 105/2025 covers eligible January to December 2026 pay. Check the employer's main business code against Annex A and the employee's qualifying identifier, gross pay and absence of another qualifying government-borne PPh 21 incentive. For covered permanent employees the limit is IDR 10,000,000 regular gross in January or the first month of employment in 2026. For covered non-permanent employees the limit is IDR 500,000 daily or average daily, or IDR 10,000,000 if monthly-paid, under the stated criteria. [PMK 105/2025 arts 2–4 and Annex A](https://jdih.kemenkeu.go.id/api/download/cb203b0c-bdc8-409d-bf9c-a71264d96f60/2025pmkeuangan105.pdf)

Apply the ordinary computation to eligible pay, pay the qualifying government-borne amount in cash to the employee with the wages, and issue the withholding evidence. Use the separate rules for incentive excesses and reconcile the eligible amount to the filed return. Claim the incentive through the actual monthly PPh 21/26 reporting, including any correction by 31 January 2027 under article 6. Check the conditions and retain accepted evidence before treating any withheld tax as government-borne. [PMK 105/2025 arts 5–6](https://jdih.kemenkeu.go.id/api/download/cb203b0c-bdc8-409d-bf9c-a71264d96f60/2025pmkeuangan105.pdf#page=6)

## Evidence still required

Confirm the employee classification, residence, identifier and family status, taxable pay and benefits, actual BPJS classifications and charges, authorised filer, current form and accepted filings. Cases with unidentified recipients, more than one employer, part-year residence, special tax allowances, corrections, nonresident withholding, incentive eligibility or disputed BPJS treatment require separate evidence. Retain local-accountant review before relying on the updated preparation.

## OpenAccountants footer

OpenAccountants — open-source accounting skills for AI
This is not tax advice. All outputs must be reviewed by a qualified professional before filing.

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
