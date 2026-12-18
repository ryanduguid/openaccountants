---
name: mozambique-social-contributions
description: Use this skill whenever asked about Mozambique social security contributions (INSS), payroll, or personal income tax (IRPS) for employees, employers, or self-employed individuals in 2026. Trigger on phrases like "how much INSS do I pay", "Mozambique social security", "INSS employer rate", "INSS employee 3%", "Segurança Social", "Instituto Nacional de Segurança Social", "Mozambique payroll tax", "IRPS calculation", "Mozambique income tax brackets", "PAYE Mozambique", "salário mínimo", "Mozambican minimum wage", or any question about Mozambique payroll or social-contribution obligations. Also trigger when classifying bank statement transactions that relate to INSS debits, IRPS/PAYE remittances, or salary payments from Mozambican banks (BCI, Millennium BIM, Standard Bank Moçambique, Absa Moçambique). This skill covers Decree 51/2017 INSS rates (4% employer / 3% employee), contribution base, registration, payment window (20th–10th), statutory penalties (Arts. 90, 94, 98), IRPS resident brackets with the Art. 56 MZN 225,000 minimum, Art. 29 no-INSS-deduction rule, and 2026 sectoral minimum wages. ALWAYS read this skill before touching any Mozambique payroll or social-contribution work.
version: 0.5
jurisdiction: MZ
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - social-contributions-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mozambique Social Security (INSS) & Payroll Tax

> **Tier 2 (primary-source verified) — pending local Mozambican practitioner sign-off.** Verified against [Decree 51/2017 (INSS Mandatory Social Security Regulation)](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf), [Wayback INSS Taxa Contributiva](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/taxa-contributiva-contribuinte/), [Wayback INSS Dúvidas](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/), [Wayback INSS Salários Mínimos](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/salarios-minimos-em-vigor/), [Law 19/2017 (CIRPS)](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf), [BR I Série n.º 248, Supl. n.º 1 (Laws 9–12/2025)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf), [AT CIRPS 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf), [Decree 73/2026 (RCIRPS)](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf), [RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf) and [Decree 63/2009 (Municipal Tax Code)](https://fracessoriasa.co.mz/wp-content/uploads/2021/03/19-Decreto-63-2009-Codigo-Tributario-Autartico.pdf).

Mozambique **does** levy a personal income tax (IRPS) alongside mandatory social security (INSS). Under `CIRPS Art. 29`, employee 3% INSS is **not deductible** from 1st-category employment income for IRPS.

## Section 1 -- Quick reference

**Quick reference field table**

| Field | Value |
| --- | --- |
| Country | Mozambique (Republic of Mozambique) |
| Currency | Mozambican Metical (MZN / MT) — this skill uses MZN only |
| Tax year | Calendar year (1 Jan – 31 Dec) |
| Social security authority | Instituto Nacional de Segurança Social (INSS) — [Wayback INSS](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/) |
| Tax authority | Autoridade Tributária de Moçambique (AT) — [at.gov.mz](https://www.at.gov.mz/) |
| INSS employer rate | **4%** of monthly contribution base (`Decree 51/2017`; INSS *Taxa Contributiva*) |
| INSS employee rate | **3%** of monthly contribution base (`Decree 51/2017`; INSS *Taxa Contributiva*) |
| INSS total rate | **7%** combined (`Decree 51/2017`; INSS *Taxa Contributiva*) |
| INSS contribution floor / ceiling | No statutory salary cap or floor in `Decree 51/2017` (subject to sectoral minimum-wage law) |
| INSS payment window | **20th of reference month to 10th of following month** via SISSMO (`Decree 51/2017 Arts. 12(2), 14(3)`) |
| IRPS resident regime | Progressive 10%–32% on annual taxable income above `MZN 225,000.00` (`CIRPS Arts. 54, 56`) |
| IRPS PAYE remittance | By the **20th** of the following month (`Decree 73/2026 Art. 25(3)`) |
| Non-resident IRPS | Flat **20%** definitive withholding on Mozambique-source income (`CIRPS Art. 57(2)`) |
| Validated by | Pending — requires sign-off by a Mozambican licensed tax professional |

**INSS contribution overview**  _([Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf); [Wayback INSS Taxa](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/taxa-contributiva-contribuinte/))_

| Party | Rate | Mechanism |
| --- | --- | --- |
| Employee | 3% | Withheld by employer from remuneration (`Decree 51/2017`); NOT IRPS-deductible (`CIRPS Art. 29`) |
| Employer | 4% | Paid by employer on top of remuneration |
| **Total remitted** | **7%** | Employer remits combined 3% + 4% via SISSMO (20th–10th window) |

*Arithmetic check: 3% (employee) + 4% (employer) = 7% (total).*

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown whether worker is employee vs self-employed | Assume employee (*trabalhador por conta de outrem*); INSS 7% (4% + 3%) applies (`Decree 51/2017 Art. 3`) |
| Unknown which pay items are in contribution base | Include basic wage + regular items (`Art. 11(1)`); exclude meal subsidy & irregular reimbursements |
| Unknown residency for IRPS | Ask — confirm under `Law 11/2025 Art. 21` before computing |
| Unknown whether foreign worker has home-country scheme | Apply INSS unless consular/certified proof under `Decree 51/2017 Art. 4` is approved |
| Unknown sector for minimum-wage check | STOP — minimum wage is sector-specific (`Diplomas 34–41/2026`) |

## Section 2 -- Required inputs and refusal catalogue

### Required inputs

**Minimum viable** — monthly gross remuneration and a breakdown of pay components (to isolate the `Art. 11(1)` contribution base), plus worker status (employee vs self-employed).

**Recommended** — residency status under `Law 11/2025 Art. 21`, sector (for minimum-wage validation), number of dependents (`0–4+`), and whether the worker is a foreign employee with consular-certified home-country coverage.

**Ideal** — INSS registration confirmation, prior SISSMO declarations, and employer NUIT.

### Refusal catalogue

- **R-MZ-INSS-1 -- Contribution base unclear** — *"Under Decree 51/2017 Art. 11(1), the INSS base includes salary, seniority bonuses, management bonuses, regular productivity/attendance premiums, substitution pay, night-work pay and regular commissions/allowances, and excludes meal subsidies and irregular reimbursements. Provide an itemised pay breakdown."*
- **R-MZ-INSS-2 -- INSS arrears / penalties** — *"Late INSS contributions accrue 2% per month or fraction thereof (`Decree 51/2017 Art. 98(1)`), plus administrative fines of 1–5 / 1–3 / 1–2 sector minimum salaries per affected worker (`Art. 94`), and retaining employee 3% INSS is punishable as criminal abuso de confiança (`Art. 90`). Escalate with the SISSMO statement before settling arrears."*
- **R-MZ-INSS-3 -- Foreign-employee exemption** — *"Foreign employees are exempt only with consular-authenticated or official home-country social-security proof (`Decree 51/2017 Art. 4`). Apply INSS until approved."*
- **R-MZ-IRPS-1 -- Law 11/2025 residency, digital WHT & capital gains** — *"Law 11/2025 (effective 1 Jan 2026) replaced the 180-day residency test (`Art. 21`), added 10% final WHT on digital goods/services and e-money commissions (`Art. 57(3)(e)–(f)`), and created autonomous capital gains (`Art. 54-A`). Escalate complex cases to a Mozambican practitioner."*
- **R-MZ-IRPS-2 -- Tax penalty quantification** — *"Under `RGIT Decree 46/2002`, late/missing returns carry MZN 3,000–65,000 (`Art. 25`, doubled for companies under `Art. 13(4)`), unremitted withholding carries 1×–2× unpaid tax (`Art. 24`), and compensatory interest shifts from `12-month MAIBOR + 2 p.p.` to `taxa de juro directora + 2 p.p.` under `Decree 73/2026 Art. 20(6)`. Confirm post-2006 RGIT consolidation before quantifying formal assessments."*

## Section 3 -- Payment pattern library

### 3.1 INSS social-security debits

| Pattern | Treatment | Notes |
| --- | --- | --- |
| INSS, I.N.S.S. | EXCLUDE — INSS contribution | Monthly 7% (4% employer + 3% employee) remittance |
| SEGURANCA SOCIAL, SEGURANÇA SOCIAL | EXCLUDE — INSS contribution | Portuguese-language reference |
| INST NACIONAL SEGURANCA SOCIAL | EXCLUDE — INSS contribution | Full authority name |
| CONTRIBUICAO INSS, CONTRIBUIÇÃO INSS | EXCLUDE — INSS contribution | Explicit contribution reference |

### 3.2 IRPS / PAYE tax remittances (NOT INSS)

| Pattern | Treatment | Notes |
| --- | --- | --- |
| IRPS | EXCLUDE — income tax (PAYE), not INSS | Remitted to AT by 20th (`Modelo 19`) |
| AUTORIDADE TRIBUTARIA, AT MOCAMBIQUE | EXCLUDE — tax payment | AT remittance |
| EDECLARACAO, eDeclaração | EXCLUDE — tax filing/payment | AT portal |
| IRPC, IVA, ISPC | EXCLUDE — corporate/VAT/ISPC tax | Not INSS |

### 3.3 Salary and payroll (exclude from INSS classification)

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALARIO, SALÁRIO, ORDENADO (outgoing) | EXCLUDE — payroll expense | Net wage payment |
| VENCIMENTO, PAGAMENTO SALARIAL (outgoing) | EXCLUDE — payroll expense | Same |
| SALARIO, ORDENADO (incoming) | EXCLUDE — employment income received | Not an INSS payment |

### 3.4 Mozambican banks -- typical debit descriptions

| Bank | Typical description | Treatment |
| --- | --- | --- |
| BCI | "INSS" or "SEGURANCA SOCIAL" | EXCLUDE — INSS |
| Millennium BIM | "INSS CONTRIB" or "SEGURANÇA SOCIAL" | EXCLUDE — INSS |
| Standard Bank Moçambique | "INSS" or "INST NAC SEG SOCIAL" | EXCLUDE — INSS |
| Absa Moçambique | "INSS" or "CONTRIBUICAO SOCIAL" | EXCLUDE — INSS |

## Section 4 -- Worked examples

### Example 1 -- Standard monthly INSS remittance (Millennium BIM)

**Input line:** `10.02.2026 ; INSS CONTRIB ; DEBITO ; REF JANEIRO 2026 ; -2,100.00 ; MZN`

**Reasoning:** Contribution base `30,000.00 MZN`. Total INSS = `7% × 30,000.00 = 2,100.00 MZN` (employer `4% = 1,200.00` + employee `3% = 900.00`). Paid within the 20th-to-10th window (`Decree 51/2017 Arts. 12(2), 14(3)`).

### Example 2 -- INSS with excluded meal subsidy (BCI)

**Input line:** `08.03.2026 ; SEGURANCA SOCIAL ; DEBITO ; FEV 2026 ; -1,400.00 ; MZN`

**Reasoning:** Gross pay `25,000.00 MZN` includes `5,000.00 MZN` meal subsidy (excluded from INSS base). Contribution base = `25,000.00 − 5,000.00 = 20,000.00 MZN`. Total INSS = `7% × 20,000.00 = 1,400.00 MZN` (employer `800.00`; employee `600.00`).

### Example 3 -- IRPS/PAYE remittance (NOT INSS)

**Input line:** `18.02.2026 ; AUTORIDADE TRIBUTARIA ; DEBITO ; IRPS JANEIRO ; -3,200.00 ; MZN`

**Reasoning:** Withheld employee IRPS (`Modelo 19`, due 20th), NOT INSS.

### Example 4 -- Salary outgoing (payroll, not INSS)

**Input line:** `25.02.2026 ; SALARIO JOAO MUCAVELE ; DEBITO ; VENCIMENTO FEV ; -28,100.00 ; MZN`

**Reasoning:** Net salary disbursement, not INSS remittance.

### Example 5 -- Combined IRPS and INSS for a mid-income employee (`300,000.00 MZN/year`)

**Input data:** Resident employee, 0 dependents, gross salary `25,000.00 MZN/month` (`300,000.00 MZN/year`), full `25,000.00` in INSS base.

**Reasoning:**
- **INSS:** Employee `3% × 25,000.00 = 750.00/month` (`9,000.00/year`); employer `4% × 25,000.00 = 1,000.00/month` (`12,000.00/year`). Combined `7% = 1,750.00/month`. Employee INSS is **NOT deductible** from IRPS (`CIRPS Art. 29`).
- **Annual IRPS (`Arts. 54, 56, 60`):** Subtract `225,000.00` (`Art. 56(1)`): excess = `300,000.00 − 225,000.00 = 75,000.00 MZN` (`42,000–168,000` 15% bracket, parcela `2,100.00`). `Colecta` = `75,000.00 × 15% − 2,100.00 = 9,150.00 MZN`. Less `Art. 60(1)(a)` personal deduction `1,800.00` → **`7,350.00 MZN/year`**.
- **Monthly PAYE (`Art. 65-A`):** `200.00 + 0.15 × (25,000.00 − 22,250.00) = 612.50 MZN/month` (`612.50 × 12 = 7,350.00 MZN/year`).

### Example 6 -- Non-resident flat withholding

**Input data:** Non-resident contractor, Mozambique-source fee `100,000.00 MZN`.

**Reasoning:** Flat **20%** definitive withholding (`CIRPS Art. 57(2)`) = `100,000.00 × 20% = 20,000.00 MZN`.

### Example 7 -- Minimum-wage validation (sector check)

**Input data:** Construction-sector employee, basic wage `8,000.00 MZN/month` in May 2026.

**Reasoning:** Construction minimum wage from 1 April 2026 (`Diploma Ministerial 2026`) = **8,652.00 MZN/month** (was `8,400.00` under `Diploma 92/2025` to 31 March 2026). `8,000.00 < 8,652.00` → non-compliant; raise wage before computing INSS.

## Section 5 -- Tier 1 rules

### Rule 1 -- INSS formula (`Decree 51/2017`; INSS *Taxa Contributiva*)

- **INSS formula** — `INSS_employee = contribution_base × 3%`; `INSS_employer = contribution_base × 4%`; `INSS_total = contribution_base × 7%` (employer withholds 3% and remits 7%).

### Rule 2 -- Contribution base (`Decree 51/2017 Art. 11(1)`)

- **Contribution base composition** — Include: basic salary, seniority bonuses, management bonus (*gratificação de gerência*), regular productivity/attendance premiums, substitution pay, night-work pay, and regular commissions/allowances. Exclude: meal subsidies and irregular one-off reimbursements. **13th-month discrepancy:** INSS [Dúvidas Q7](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/) includes the 13th month in the month received, whereas `RSM 2025` cites INSS Note `246/INSS/GAB-DG/432/2024` as excluding holiday pay and irregular payments (confirm Note `246/2024` locally).

### Rule 3 -- No statutory floor/ceiling (`Decree 51/2017`)

- **No statutory floor/ceiling** — `Decree 51/2017` establishes no contribution cap or floor (subject to sectoral minimum wages).

### Rule 4 -- Employee 3% INSS is NOT IRPS-deductible (`CIRPS Art. 29`)

- **No INSS deduction from IRPS** — Under `CIRPS Art. 29` ([Law 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf)), no deductions are made from 1st-category employment income; `Art. 65-A` applies directly to gross monthly salary.

### Rule 5 -- IRPS resident progressive schedule (`CIRPS Arts. 54, 56, 60`)

Subtract `MZN 225,000.00` (`Art. 56(1)`) before applying `Art. 54` brackets, then subtract `Art. 60(1)` (`1,800.00` personal + `600 / 900 / 1,200 / 1,800` dependent):

**IRPS resident progressive schedule (excess above MZN 225,000.00)**  _([Law 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf); [AT 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf))_

| Excess taxable income above MZN 225,000 (MZN) | Rate | Parcela a abater (MZN) |
| --- | --- | ---: |
| 0 – 42,000 | 10% | 0 |
| 42,000 – 168,000 | 15% | 2,100 |
| 168,000 – 504,000 | 20% | 10,500 |
| 504,000 – 1,512,000 | 25% | 35,700 |
| Over 1,512,000 | 32% | 141,540 |

### Rule 6 -- Non-resident flat withholding (`CIRPS Art. 57(2)`)

- **Non-resident flat withholding** — Flat **20%** definitive withholding on Mozambique-source income (`10%` on digital goods/services and e-money commissions under `Law 11/2025 Art. 57(3)(e)–(f)`).

### Rule 7 -- Foreign-employee INSS exemption (`Decree 51/2017 Art. 4`)

- **Foreign-employee exemption** — Only with consular-authenticated or competent-authority proof of coverage under a foreign social security system (`Art. 4(1)–(2)`).

### Rule 8 -- INSS payment window (`Decree 51/2017 Arts. 12(2)–(3), 14(3)`)

> A declaração de remunerações referida no número anterior deve ser entregue do dia 20 do mês de referência, até ao dia 10 do mês seguinte. (`Decree 51/2017 Art. 12(2)`, [Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf))

Extended to next business day if the 10th falls on a weekend/holiday (`Art. 12(3)`).

### Rule 9 -- IRPS / PAYE remittance and filing (`Decree 51/2018` & `Decree 73/2026`)

- **IRPS/PAYE remittance and filing** — Employer PAYE (`M/19`) and general WHT due by the **20th** of the following month (`Decree 73/2026 Arts. 25(3), 28(6)`); digital WHT due by the **10th** (`Art. 28-A`). Annual Modelo 10 for 2025 (`Decree 51/2018`): employment-only exempt (`former Art. 52(2)(b)`), others **30 April** (`Art. 10`); payment **31 May** (`a`), **30 June** (`b`), **31 August** (`c`). For 2026+ (`Law 11/2025` & `Decree 73/2026` eff. 11 Jan 2027): **June** (1st-cat only, **deferred until form approved** per `Art. 4(1)`), **May** (incl. 2nd-cat), **April** (others), with `Art. 24(1)` setting **May** payment for both `(a)` and `(b)`.

### Rule 10 -- Registration deadlines (`Decree 51/2017 Arts. 7, 9, 10`)

- **INSS registration deadlines** — Employers register within **15 days** of starting operations (`Art. 7(1)`); employees within **30 days** of contract start (`Art. 9(2)`); changes/terminations notified within **30 days** (`Art. 10(1)`).

### Rule 11 -- Municipal personal tax (`Decree 63/2009 Arts. 8, 14`)

- **Municipal personal tax (*Imposto Pessoal Autárquico*)** — Annual flat municipal tax withheld from 1st-category pay (`Art. 14(2)`), fixed at **1%–4%** (`Level A = 4%`) of the highest sectoral minimum wage in force on **30 June of the prior year** (`Art. 8`: `4% × 19,043.61 = 761.74 MZN` for 2026 Level A; confirm current municipal notice locally).

## Section 6 -- Tier 2 catalogue

- **T2-1 -- Pay-component classification ambiguity** — Confirm whether variable commissions/bonuses are regular (`Art. 11(1)`) and reconcile 13th-month INSS (`Dúvidas Q7` vs Note `246/2024`).
- **T2-2 -- Foreign employee home-country scheme** — Obtain consular/certified proof under `Decree 51/2017 Art. 4(2)` before omitting INSS.
- **T2-3 -- Law 11/2025 residency reclassification** — Apply `Art. 21` criteria (180-day test repealed 1 Jan 2026).
- **T2-4 -- Digital / e-money 10% WHT** — `Law 11/2025 Art. 57(3)(e)–(f)` (10th-day remittance for `Art. 28-A` digital WHT).
- **T2-5 -- Capital gains (`Art. 54-A`)** — Autonomous 10%–32% regime, 30-day filing and payment (`Decree 73/2026 Arts. 10(1)(c), 24(3)`).
- **T2-6 -- INSS & RGIT penalties** — Quantify arrears only with official SISSMO / AT notices (`Decree 51/2017 Arts. 90, 94, 98`; `RGIT Decree 46/2002`).
- **T2-7 -- Minimum-wage breach** — Validate wage against 2026 sectoral minimums (`Diplomas 34–41/2026`, eff. 1 Apr 2026).

## Section 7 -- Excel working paper template

```
MOZAMBIQUE PAYROLL / INSS COMPUTATION -- WORKING PAPER
Client: [name]               NUIT: [____]
Tax Year: 2026               Prepared: [date]

INPUT DATA
  Worker status:                 [Employee / Self-employed]
  Residency (IRPS, Law 11/2025): [Resident / Non-resident]
  Sector (minimum-wage check):   [____]
  Gross monthly remuneration:    MZN [____]
  Meal subsidy (EXCLUDED INSS):  MZN [____]
  INSS contribution base:        MZN [____]

INSS COMPUTATION (monthly, window 20th-10th)
  Employee 3%:                   MZN [____]
  Employer 4%:                   MZN [____]
  Total 7% remitted:             MZN [____]

IRPS COMPUTATION (annual reconciliation, NO INSS deduction per Art. 29)
  Annual gross taxable income:   MZN [____]
  Less Art. 56 minimum (225,000):MZN 225,000.00
  Excess taxable income:         MZN [____]
  Colecta (excess x rate - parc):MZN [____]
  Less Art. 60 deductions:       MZN [____]
  Annual IRPS payable:           MZN [____]
  (Or monthly PAYE Art. 65-A / Non-resident 20% flat)
```

## Section 8 -- Bank statement reading guide

- **BCI / Millennium BIM / Standard Bank / Absa** — INSS debits appear as `"INSS"`, `"SEGURANCA SOCIAL"`, `"INSS CONTRIB"`, or `"INST NAC SEG SOCIAL"` (monthly, 20th–10th window, `7%` of contribution base). Do NOT confuse with AT/IRPS (`20th`), IRPC, or IVA.

## Section 9 -- Onboarding fallback

1. Scan for INSS debits (`7%` of contribution base).
2. Reverse-engineer base (`INSS / 0.07`).
3. Separate AT/IRPS, IRPC, and IVA debits.
4. Flag unverified contribution base, residency (`Art. 21`), and sector minimum wage (`Diplomas 34–41/2026`).

## Section 10 -- Reference material

### INSS quick computation (`Decree 51/2017`; INSS *Taxa Contributiva*)

| Contribution base (MZN/mo) | Employee 3% | Employer 4% | Total 7% |
| --- | ---: | ---: | ---: |
| 10,000.00 | 300.00 | 400.00 | 700.00 |
| 20,000.00 | 600.00 | 800.00 | 1,400.00 |
| 30,000.00 | 900.00 | 1,200.00 | 2,100.00 |
| 50,000.00 | 1,500.00 | 2,000.00 | 3,500.00 |

### IRPS worked tax (`CIRPS Arts. 54, 56, 60`, 0 dependents)

| Annual income (MZN) | Excess over 225,000 | Colecta (`Art. 54`) | Annual IRPS (0 dep, less 1,800) |
| --- | ---: | ---: | ---: |
| 168,000.00 | 0.00 | 0.00 | 0.00 |
| 267,000.00 | 42,000.00 | `42,000 × 10% = 4,200.00` | 2,400.00 |
| 300,000.00 | 75,000.00 | `75,000 × 15% − 2,100 = 9,150.00` | 7,350.00 |
| 600,000.00 | 375,000.00 | `375,000 × 20% − 10,500 = 64,500.00` | 62,700.00 |
| 900,000.00 | 675,000.00 | `675,000 × 25% − 35,700 = 133,050.00` | 131,250.00 |
| 2,000,000.00 | 1,775,000.00 | `1,775,000 × 32% − 141,540 = 426,460.00` | 424,660.00 |

### Minimum wages by sector (2025 from 1 July 2025; 2026 from 1 April 2026)

| Sector | 2025 (MZN/month) | 2026 (MZN/month, from 1 Apr 2026) | 2025 / 2026 diploma |
| --- | ---: | ---: | --- |
| Agriculture, Livestock, Hunting & Forestry | 6,688.00 | 7,072.00 | `87/2025` / `2026 MW` |
| Industrial/Semi-industrial Fishing | 6,726.88 | 7,063.22 | `88/2025` / `2026 MW` |
| Kapenta Fishing | 4,991.09 | 4,991.09 | `88/2025` (unchanged) |
| Mining Extraction (Large) | 15,176.66 | 16,239.06 | `89/2025` / `2026 MW` |
| Quarries/Sand (Medium) | 8,008.00 | 8,488.48 | `89/2025` / `2026 MW` |
| Salt Mining (Micro/Small) | 6,538.44 | 6,824.17 | `89/2025` / `2026 MW` |
| Manufacturing (excl. Bakery/Cashew) | 10,147.50 | 10,622.50 | `90/2025` / `2026 MW` |
| Bakery | 7,200.00 | 7,500.00 | `90/2025` / `2026 MW` |
| Cashew | 6,653.21 | 7,000.00 | `90/2025` / `2026 MW` |
| Electricity/Gas/Water (Large) | 12,275.00 | 12,775.00 | `91/2025` / `2026 MW` |
| Electricity/Gas/Water (SME) | 9,960.62 | 10,366.00 | `91/2025` / `2026 MW` |
| Construction | 8,400.00 | 8,652.00 | `92/2025` / `2026 MW` |
| Non-financial Services | 10,310.00 | 10,845.00 | `93/2025` / `2026 MW` |
| Hotel/Tourism | 9,700.00 | 10,600.00 | `93/2025` / `2026 MW` |
| Private Security | 8,465.00 | 8,690.00 | `93/2025` / `40/2026` |
| Fuel Retail | 9,739.00 | 10,079.00 | `93/2025` / `39/2026` |
| Banks/Insurance | 19,043.61 | 20,361.43 | `94/2025` / `41/2026` |
| Microfinance/Microinsurance | 16,764.47 | 17,924.17 | `94/2025` / `41/2026` |

### Corporate & other taxes (2026 context)

| Tax | Rate / Rule |
| --- | --- |
| IRPC (corporate income tax) | 32% standard (`CIRPC Art. 61`); 90-day construction/service PE (`Law 12/2025 Art. 3`) |
| ISPC (`Law 9/2025`, eff. 1 Jan 2026) | Optional up to MZN 4,000,000/yr: 3%/4%/5% goods, 12% general services, 15% liberal professions (5-yr limit), 20% excess |
| Non-resident WHT (no PE) | 20% generally; 10% digital goods/services (`Law 11/2025` / `Law 12/2025`) |
| VAT (IVA) | 16% standard; 5% reduced (`Art. 17-A`, input VAT non-deductible `Art. 19(2)`); monthly filing (`Law 10/2025`) |

### Penalties (`Decree 51/2017 Arts. 90, 94, 98` & `RGIT Decree 46/2002`)

| Item | Position | Source |
| --- | --- | --- |
| INSS late-payment interest | **2% per month or fraction thereof** | `Decree 51/2017 Art. 98(1)` |
| INSS fines | **1–5** / **1–3** / **1–2** sector minimum salaries × affected workers | `Decree 51/2017 Art. 94` |
| INSS employee deduction retention | Criminal *abuso de confiança* | `Decree 51/2017 Art. 90` |
| IRPS late/missing return | **MZN 3,000.00 – MZN 65,000.00** (doubled for legal persons `Art. 13(4)`) | `RGIT Decree 46/2002 Art. 25` |
| IRPS unremitted withholding | **1× to 2×** unpaid tax; compensatory interest `taxa de juro directora + 2 p.p.` (`Decree 73/2026 Art. 20(6)`) | `RGIT Art. 24`; `Decree 73/2026` |

### Test suite

- **Test 1:** Contribution base `30,000.00 MZN` → Employee `900.00`, Employer `1,200.00`, Total `2,100.00`.
- **Test 2:** Gross `25,000.00` incl. `5,000.00` meal subsidy → Base `20,000.00`; Total INSS `1,400.00`.
- **Test 3:** Resident annual employment income `300,000.00`, 0 dep → Excess `75,000.00` → Colecta `9,150.00` − `1,800.00` = **`7,350.00`** (`612.50/mo` PAYE).
- **Test 4:** Resident annual `504,000.00`, 0 dep → Excess `279,000.00` → Colecta `45,300.00` − `1,800.00` = **`43,500.00`**.
- **Test 5:** Resident annual `2,000,000.00`, 0 dep → Excess `1,775,000.00` → Colecta `426,460.00` − `1,800.00` = **`424,660.00`**.
- **Test 6:** Non-resident Mozambique-source fee `100,000.00` → 20% flat = `20,000.00`.
- **Test 7:** Construction basic wage `8,000.00` in May 2026 → Below `8,652.00` minimum. STOP — minimum-wage breach.
- **Test 8:** Foreign employee claims exemption, no consular/certified proof → Apply INSS 7% (`Decree 51/2017 Art. 4`).

```oa-check
name: MZ INSS contribution split with meal subsidy exclusion
inputs:
  gross_pay: 25000
  meal_subsidy: 5000
  ee_rate: 3
  er_rate: 4
steps:
  - inss_base: gross_pay - meal_subsidy
  - inss_ee: pct(inss_base, ee_rate)
  - inss_er: pct(inss_base, er_rate)
  - inss_total: inss_ee + inss_er
expected:
  inss_base: 20000
  inss_ee: 600
  inss_er: 800
  inss_total: 1400
```

```oa-check
name: MZ annual IRPS with Art 56 floor at 300,000 and 504,000 MZN (0 dependents)
inputs:
  inc_300: 300000
  inc_504: 504000
  art56_min: 225000
  rate_15: 15
  parc_15: 2100
  rate_20: 20
  parc_20: 10500
  personal_ded: 1800
steps:
  - exc_300: inc_300 - art56_min
  - col_300: pct(exc_300, rate_15) - parc_15
  - irps_300: col_300 - personal_ded
  - exc_504: inc_504 - art56_min
  - col_504: pct(exc_504, rate_20) - parc_20
  - irps_504: col_504 - personal_ded
expected:
  exc_300: 75000
  col_300: 9150
  irps_300: 7350
  exc_504: 279000
  col_504: 45300
  irps_504: 43500
```

### Prohibitions

- NEVER compute INSS without an itemised pay breakdown — exclude meal subsidies and irregular reimbursements (`Decree 51/2017 Art. 11`).
- NEVER deduct employee 3% INSS from 1st-category employment income for IRPS (`CIRPS Art. 29`).
- NEVER omit the `CIRPS Art. 56(1)` **MZN 225,000.00** floor in annual IRPS calculations.
- NEVER treat an AT/IRPS debit (`20th`) as INSS (`20th–10th`), or vice versa.
- NEVER apply progressive IRPS brackets to a non-resident (`Art. 57(2)` 20% flat).
- NEVER exclude INSS for a foreign employee without consular/certified proof (`Decree 51/2017 Art. 4`).
- NEVER compute payroll on a wage below the 2026 sector minimum (`Diplomas 34–41/2026`).
- NEVER present figures as definitive pending local Mozambican practitioner review.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

The most up-to-date, verified version of this skill is maintained at [openaccountants.com](https://openaccountants.com). Log in to access the latest version, request a professional review from a licensed accountant, and track updates as tax law changes.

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
