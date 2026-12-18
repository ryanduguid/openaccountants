---
name: mozambique-income-tax
description: Use this skill whenever asked about Mozambique personal income tax (IRPS) for employees, self-employed individuals, and small businesses in 2026. Trigger on phrases like "how much IRPS do I pay", "Modelo 10", "income tax return Mozambique", "IRPS rates", "PAYE Mozambique", "INSS contributions", "ISPC simplified regime", "first category income", "second category income", "imposto sobre o rendimento", "rendimento colectável", "self-employed tax Mozambique", "pagamentos por conta", or any question about filing or computing IRPS for a resident or non-resident individual. Also trigger when preparing or reviewing a Modelo 10 return, computing INSS payroll deductions, applying the progressive IRPS scale with the MZN 225,000 minimum non-taxable floor, or advising on the 2026 Law 11/2025 and Law 9/2025 reforms. Pending local practitioner review.
version: 0.6
jurisdiction: MZ
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mozambique Personal Income Tax (IRPS)

> **Tier 2 (primary-source verified) — pending local Mozambican practitioner sign-off.** Verified against [Law 19/2017 (CIRPS republication)](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf), [BR I Série n.º 248, Supl. n.º 1 (Laws 9–12/2025)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf), [AT CIRPS 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf), [OCAM IRPS Manual](https://ocam.org.mz/wp-content/uploads/2024/06/4_Edio_de_Formao_Continua_IRPS_.pdf), [Decree 73/2026 (RCIRPS)](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf), [Decree 51/2018 (prior RCIRPS)](https://web.archive.org/web/2/https://archive.gazettes.africa/archive/mz/2018/mz-government-gazette-series-i-dated-2018-08-31-no-172.pdf), [AT Comunicado N.º 9/2026](https://www.at.gov.mz/api/webdav?path=%2FINFORMA%C3%87%C3%95ES%2FCOMUNICADO%20DE%20IMPRENSA%2FCUMPRIMENTO%20DAS%20OBRIGA%C3%87%C3%95ES%20DECLARATIVAS%20E%20DE%20PAGAMENTO%20DO%20ISPC.pdf), [RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf) and [Decree 51/2017 (INSS)](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf).

## Section 1 -- Quick Reference

**Section 1 -- Quick Reference**

| Field | Value |
| --- | --- |
| Country | Mozambique (República de Moçambique) |
| Tax | IRPS — *Imposto sobre o Rendimento das Pessoas Singulares* (personal income tax) |
| Currency | Metical (MZN / MT) only |
| Tax year | Calendar year (1 January – 31 December) (`Decree 51/2018 Art. 53`; `Decree 73/2026 Art. 53`) |
| Primary legislation | `CIRPS` (`Law 33/2007`, repub. `Law 19/2017`), amended by `Law 11/2025` (eff. 1 Jan 2026); `RCIRPS` (`Decree 51/2018`; replaced 11 Jan 2027 by `Decree 73/2026`); `ISPC` (`Law 9/2025`) |
| Tax authority | Autoridade Tributária de Moçambique (AT) — [at.gov.mz](https://www.at.gov.mz/) |
| Social security | Instituto Nacional de Segurança Social (INSS) — [Wayback INSS](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/) |
| Annual return form | **Modelo 10** (*declaração anual de rendimentos*) |
| Filing portals | [eDeclaração](https://edeclaracao.at.gov.mz/) (IRPS/income tax) and [Portal do Contribuinte](https://portaldocontribuinte.at.gov.mz/) |
| Filing deadlines | Check income year and category (`Decree 51/2018 Art. 10` for 2025; `Decree 73/2026 Arts. 4(1), 10` for 2026+ — see Section 10 and Section 11) |
| Validated by | Pending — requires sign-off by a Mozambican tax professional |

**Effective periods.** `Law 11/2025` and `Law 9/2025` took effect on **1 January 2026**. `Decree 73/2026` (promulgated in BR I Série n.º 216 of 12 November 2026) enters into force 60 days after publication (**11 January 2027**). See Section 11 for the 2026–27 filing and `Art. 4(1)` form-approval transition. [BR I Série n.º 248, Supl. n.º 1](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf) · [Decree 73/2026, arts 4 and 6](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf)

### IRPS Rate Brackets (Resident — CIRPS Arts. 54, 56 and 60)

> 1. Não é tributado o rendimento colectável anual inferior ou igual a 225.000,00MT, ficando o excedente sujeito a imposto. (`CIRPS Art. 56(1)`, [Law 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf))

**Annual calculation order (`CIRPS Arts. 29, 54, 56, 60`):**
1. For **1st-category employment income**, gross taxable remuneration equals taxable income — **no employee 3% INSS deduction applies** (`CIRPS Art. 29`: *"não sendo efectuada quaisquer deduções"*). For 2nd-category business income, deduct allowable business expenses under organised accounting (`Arts. 34, 72`).
2. Subtract the **MZN 225,000.00** statutory minimum non-taxable amount (`mínimo não tributável`, `Art. 56(1)`). If annual taxable income is `≤ 225,000.00 MZN`, IRPS = **0.00**.
3. Apply the **`Art. 54` progressive scale** and *parcela a abater* to the **excess above MZN 225,000.00**: `colecta = excess × bracket_rate − parcela_a_abater`.
4. Subtract **`Art. 60(1)` collection deductions** (`1,800.00 MZN` per taxpayer + `600 / 900 / 1,200 / 1,800 MZN` for `1 / 2 / 3 / 4+` dependents), floored at `0.00`.

**IRPS Annual Scale (`CIRPS Art. 54`, applied to excess over MZN 225,000.00)**  _([Law 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf); [AT CIRPS 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf); [OCAM IRPS Manual](https://ocam.org.mz/wp-content/uploads/2024/06/4_Edio_de_Formao_Continua_IRPS_.pdf))_

| Excess taxable income above MZN 225,000 (MZN) | Rate | Parcela a abater (MZN) | Cumulative tax at bracket top (MZN) |
| --- | --- | --- | --- |
| 0 – 42,000 | 10% | 0 | 4,200 |
| 42,000 – 168,000 | 15% | 2,100 | 23,100 |
| 168,000 – 504,000 | 20% | 10,500 | 90,300 |
| 504,000 – 1,512,000 | 25% | 35,700 | 342,300 |
| Over 1,512,000 | 32% | 141,540 | -- |

*Continuity check:* At `42,000`, `42,000 × 10% = 4,200` and `42,000 × 15% − 2,100 = 4,200`. At `168,000`, `168,000 × 15% − 2,100 = 23,100` and `168,000 × 20% − 10,500 = 23,100`. At `504,000`, `504,000 × 20% − 10,500 = 90,300` and `504,000 × 25% − 35,700 = 90,300`. At `1,512,000`, `1,512,000 × 25% − 35,700 = 342,300` and `1,512,000 × 32% − 141,540 = 342,300`. All five bands are strictly continuous with `parcela = 35,700` (`OCAM IRPS Manual`, p. 372–391; `AT 100 Questões`, Tables 2–16).

- **Non-residents withholding rate** — **20%** flat final withholding on Mozambique-source income (`CIRPS Art. 57(2)`), except **10%** final withholding on digital goods/services and e-money agent commissions (`Art. 57(3)(e)–(f)`, `Law 11/2025`).

### Monthly Payroll PAYE Table (`CIRPS Art. 65-A`, `Law 11/2025`)

Formula: `IRPS_mensal = Valor_tabela(salário bruto, dependentes) + Coeficiente × (salário bruto − limite inferior)` (`Law 11/2025 Art. 65-A`, [BR I Série n.º 248](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf)). `Art. 65-A` reconciles to the centavo with `Arts. 54, 56, 60`: at `MZN 20,250.00/month` (`243,000.00/year`, 0 dependents), `(243,000 − 225,000) × 10% − 1,800 = 0.00`.

| Gross monthly salary (MZN) | 0 dep | 1 dep | 2 dep | 3 dep | 4+ dep | Coefficient |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Up to 20,249.99 | — | — | — | — | — | — |
| 20,250.00 – 20,749.99 | 0.00 | — | — | — | — | 0.10 |
| 20,750.00 – 20,999.99 | 50.00 | 0.00 | — | — | — | 0.10 |
| 21,000.00 – 21,249.99 | 75.00 | 25.00 | 0.00 | — | — | 0.10 |
| 21,250.00 – 21,749.99 | 100.00 | 50.00 | 25.00 | 0.00 | — | 0.10 |
| 21,750.00 – 22,249.99 | 150.00 | 100.00 | 75.00 | 50.00 | 0.00 | 0.10 |
| 22,250.00 – 32,749.99 | 200.00 | 150.00 | 125.00 | 100.00 | 50.00 | 0.15 |
| 32,750.00 – 60,749.99 | 1,775.00 | 1,725.00 | 1,700.00 | 1,675.00 | 1,625.00 | 0.20 |
| 60,750.00 – 144,749.99 | 7,375.00 | 7,325.00 | 7,300.00 | 7,275.00 | 7,225.00 | 0.25 |
| 144,750.00 and above | 28,375.00 | 28,325.00 | 28,300.00 | 28,275.00 | 28,225.00 | 0.32 |

### INSS Social Security Contributions

**INSS Social Security Contributions**  _([Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf); [Wayback INSS Taxa](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/taxa-contributiva-contribuinte/))_

| Party | Rate of monthly salary |
| --- | --- |
| Employee | 3% |
| Employer | 4% |
| **Total** | **7%** |

- **INSS base** — `Decree 51/2017 Art. 11(1)`: basic salary, seniority bonuses, management bonuses, regular productivity/attendance premiums, substitution pay, night-work pay, and regular allowances/commissions. Meal subsidy is excluded. No statutory floor or ceiling exists in `Decree 51/2017`. Employer withholds the 3% employee share and remits the combined 7% between the **20th of the reference month and the 10th of the following month** (`Arts. 12(2), 14(3)`). **Note on 13th month:** INSS `Dúvidas` Q7 includes the 13th month in the month received, whereas `RSM 2025` cites INSS Note `246/INSS/GAB-DG/432/2024` as excluding holiday pay and irregular payments (confirm text of Note `246/2024` before advising on 13th-month INSS).

Arithmetic check: employee 3% + employer 4% = total 7%. ✓

### Conservative Defaults

**Conservative Defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown residency | STOP — residency determines whole-scale vs 20% flat; do not compute (`Law 11/2025 Art. 21`) |
| Unknown income category (1st vs 2nd) | STOP — ask before classifying |
| Unknown whether item is regular remuneration for INSS | Treat as INSIDE the INSS base (except confirmed meal subsidy) |
| Unknown number of dependents | 0 dependents (MZN 1,800.00 personal deduction only under `Art. 60(1)(a)`) |
| Unknown ISPC vs organised accounting | Confirm ISPC eligibility under `Law 9/2025` (MZN 4,000,000 ceiling) before selecting a regime |
| Unknown expense business-use % (2nd category) | 0% deduction |
| INSS payment deadline | 20th of reference month to **10th of following month** (`Decree 51/2017 Arts. 12(2), 14(3)`) |

## Section 2 -- Required Inputs and Refusal Catalogue

### Required Inputs

Minimum viable — residency status (resident / non-resident), income category (1st = employment, 2nd = business/self-employment), and either a payroll summary (employment) or full-year bank statement (self-employment), plus number of dependents.

Recommended — monthly PAYE (`M/19`) withholding records, INSS contribution records, all invoices/receipts (2nd category), prior-year Modelo 10 or assessment.

Ideal — complete income and expenditure account with organised accounting (`CIRPS Art. 72`), advance-payment (*pagamentos por conta*) confirmations, double-taxation relief documentation.

Refusal if minimum is missing — SOFT WARN. No income evidence at all = hard stop. Bank statement without invoices (2nd category) = proceed with reviewer warning: "This computation was produced from bank statement alone. The reviewer must verify that all deductions are supported by organised-accounting records."

### Refusal Catalogue

- **R-MZ-1 -- Residency unknown** — Residency determines whether the progressive 10%–32% scale or flat 20% non-resident rate applies, and `Law 11/2025` redefined residency from 1 January 2026 (removing the 180-day rule). Confirm before proceeding.
- **R-MZ-2 -- Companies / IRPC** — This skill covers individuals (IRPS / ISPC) only. Corporate income tax (IRPC, 32%) is a separate regime. Escalate to a Mozambican tax professional.
- **R-MZ-3 -- Non-resident complex source rules** — Non-resident source-of-income and treaty questions require specialised analysis. Escalate to a Mozambican tax professional.
- **R-MZ-4 -- Capital gains** — Capital gains under `Law 11/2025 Art. 54-A` (autonomous 10%–32% scale, 30-day payment under `Decree 73/2026 Art. 24(3)`) require specialised analysis. Escalate to a Mozambican tax professional.
- **R-MZ-5 -- Arrears / enforcement** — Client has outstanding tax arrears or is subject to AT enforcement. Compensatory/default interest and `RGIT Decree 46/2002` fines apply. Escalate immediately.
- **R-MZ-6 -- VAT (IVA) requested** — This skill covers IRPS and ISPC context only. See the Mozambique VAT guide for IVA rules.
- **R-MZ-7 -- 2026 employee-only annual filing transition** — `Decree 73/2026 Art. 4(1)` defers first-category-only annual filing until the revised form is approved, and `Art. 24(1)` retains May payment while `Art. 10(1)(a)` sets June filing. Confirm operational transition with AT before advising on a 2026 employee-only return.

## Section 3 -- Transaction Pattern Library

Deterministic pre-classifier. Match by case-insensitive substring on the counterparty/description as it appears on the bank statement (Portuguese terms common in MZ). Most specific match wins.

### 3.1 Income Patterns (Credits)

**3.1 Income Patterns (Credits)**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| SALÁRIO, ORDENADO, VENCIMENTO, REMUNERAÇÃO | 1st category (employment) | PAYE income (`Art. 65-A`) | Gross salary is IRPS taxable base (`Art. 29`); no 3% INSS deduction |
| SUBSÍDIO (regular) | 1st category | Employment income | Regular subsidies in IRPS base; meal subsidy excluded from INSS base |
| HONORÁRIOS, PRESTAÇÃO DE SERVIÇOS, FACTURA, RECIBO | 2nd category (business/professional) | Self-employment income | Organised accounting mandatory (`Art. 72`) unless under ISPC (`Law 9/2025`) |
| COMISSÃO, COMISSÕES | 2nd category | Commission income | E-money agent commissions: 10% final WHT from 2026 (`Art. 57(3)(e)`) |
| RENDA RECEBIDA, ARRENDAMENTO | 4th category (rental) | Englobamento / WHT | Maintenance deduction capped at 30% + eligible home-loan interest (`Art. 48(1)`) |
| JUROS RECEBIDOS, JUROS | 3rd category (capital) | Capital income | Check `Art. 57` final WHT vs englobamento |
| DIVIDENDOS | 3rd category (capital) | Capital income | Check `Art. 57` final WHT |
| REEMBOLSO IMPOSTO, RESTITUIÇÃO AT | EXCLUDE | Not income | Tax refund from prior year |

### 3.2 Expense Patterns (Debits) -- 2nd Category, Fully Deductible

**3.2 Expense Patterns (Debits) -- 2nd Category, Fully Deductible**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| RENDA ESCRITÓRIO, ARRENDAMENTO COMERCIAL | Office rent | Deductible | Dedicated business premises |
| CONTABILISTA, CONTABILIDADE, TOC | Accountancy fees | Deductible | Organised accounting mandatory (`Art. 72`; *técnico de contas* deferred to May 2027 per `Decree 73/2026 Art. 4(3)`) |
| ADVOGADO, JURÍDICO, NOTÁRIO (business) | Legal fees | Deductible | Must be business-related |
| MATERIAL ESCRITÓRIO, PAPELARIA | Office supplies | Deductible |  |
| PUBLICIDADE, MARKETING, GOOGLE ADS, META | Marketing/advertising | Deductible | Check 16% digital reverse charge (`CIVA Art. 26(4)`) |
| COMISSÃO BANCÁRIA, ENCARGOS, MANUTENÇÃO CONTA | Bank charges | Deductible | Business account only |
| FORMAÇÃO, CURSO, SEMINÁRIO | Training | Deductible | Must relate to current activity |
| SOFTWARE, ASSINATURA, MICROSOFT, GOOGLE WORKSPACE | Software subscription | Deductible | Recurring operating expense |

### 3.3 Expense Patterns (Debits) -- Mixed Use (Apportion, Tier 2)

**3.3 Expense Patterns (Debits) -- Mixed Use (Apportion, Tier 2)**

| Pattern | Category | Tier | Notes |
| --- | --- | --- | --- |
| EDM, ELECTRICIDADE DE MOÇAMBIQUE | Electricity | T2 if home office | 100% if dedicated office; proportional if home |
| ÁGUA, FIPAG | Water | T2 if home office | Apportion |
| TMCEL, VODACOM, MOVITEL | Phone/telecoms | T2 | Business-use portion only; default 0% if mixed |
| COMBUSTÍVEL, GASOLINA, GASÓLEO, GALP, PUMA, TOTAL | Vehicle fuel | T2 | Business % only; requires mileage log |

### 3.4 Expense Patterns (Debits) -- NOT Deductible

**3.4 Expense Patterns (Debits) -- NOT Deductible**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| RESTAURANTE, ALMOÇO, JANTAR, ENTRETENIMENTO | Entertainment | NOT deductible | Personal/entertainment |
| SUPERMERCADO, SHOPRITE, GROCERIES, PESSOAL | Personal expenses | NOT deductible | Private living costs |
| MULTA, COIMA, PENALIDADE | Fines/penalties | NOT deductible | Public policy |
| IRPS, PAGAMENTO IMPOSTO, AT PAGAMENTO | Tax payments | NOT deductible | Income tax cannot reduce income |
| LEVANTAMENTO, ATM (personal), RETIRADA | Drawings | NOT deductible | Not an expense |

### 3.5 Statutory Items (Special Boxes, Not Box 2)

**3.5 Statutory Items (Special Boxes, Not Box 2)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| INSS, SEGURANÇA SOCIAL | INSS contribution | Employer remits 7% (3% employee + 4% employer); 3% NOT deductible from 1st-cat IRPS (`Art. 29`) |
| PAGAMENTO POR CONTA, PPC | Advance payment | Credit against final IRPS, not an expense (`Decree 73/2026 Art. 29`) |
| TRANSFERÊNCIA INTERNA, CONTA PRÓPRIA | EXCLUDE | Own-account transfer |
| EMPRÉSTIMO, REEMBOLSO EMPRÉSTIMO | EXCLUDE | Loan principal movement |

### 3.6 Mozambican Banks -- Statement Format Reference

**3.6 Mozambican Banks -- Statement Format Reference**

| Bank | Common Patterns | Notes |
| --- | --- | --- |
| BCI (Banco Comercial e de Investimentos) | TRANSFERÊNCIA, DÉBITO DIRECTO, LEVANTAMENTO | PDF/CSV; date DD/MM/YYYY |
| Millennium BIM | TRF, DD, PAGAMENTO, COMPRA POS | PDF/CSV; merchant in description |
| Standard Bank Moçambique | TRANSFER, DEBIT ORDER, POS | PDF; English/Portuguese mix |
| Absa Bank Moçambique | TRANSFER, DEBIT ORDER, FEE | PDF/CSV |
| Banco Único / Nedbank | TRANSFERÊNCIA, ENCARGOS | PDF |

## Section 4 -- Worked Examples

All amounts in MZN. Resident annual IRPS: subtract `MZN 225,000.00` (`Art. 56(1)`), compute `(excess × bracket rate) − parcela a abater` (`Art. 54`), then subtract `Art. 60(1)` collection deductions (`1,800.00` personal + `600 / 900 / 1,200 / 1,800` dependent). Employment income receives **no** INSS deduction (`Art. 29`).

### Example 1 -- Resident employee, mid-range salary (AT Table 7–8 reconciliation)

Input line:
`25/03/2026 ; BCI TRANSFERÊNCIA ; EMPRESA XYZ LDA ; SALÁRIO MARÇO ; +50,000.00 ; MZN`

Reasoning:
Monthly gross salary MZN 50,000.00 → annualised `50,000 × 12 = 600,000.00 MZN` (1st category; no INSS deduction under `Art. 29`).
1. Subtract `Art. 56(1)` minimum non-taxable: `600,000.00 − 225,000.00 = 375,000.00 MZN` (falls in `168,000–504,000` 20% bracket, parcela `10,500.00`).
2. `Colecta` (`Art. 54`) = `375,000.00 × 20% − 10,500.00 = 75,000.00 − 10,500.00 = 64,500.00 MZN`.
3. Less `Art. 60(1)(a)` personal deduction `1,800.00 MZN` → `64,500.00 − 1,800.00 = 62,700.00 MZN` annual IRPS.
4. Monthly PAYE cross-check (`Art. 65-A`, `32,750–60,749.99`, 0 dep): `1,775.00 + 0.20 × (50,000.00 − 32,750.00) = 1,775.00 + 3,450.00 = 5,225.00 MZN/month` (`5,225.00 × 12 = 62,700.00`, zero year-end variance).
5. INSS employee contribution = `3% × 50,000.00 = 1,500.00 MZN/month` (not deducted from IRPS).

Classification: 1st category. Annual IRPS `MZN 62,700.00` (`MZN 5,225.00/month` PAYE). INSS employee `MZN 1,500.00/month`. Net pay `50,000.00 − 5,225.00 − 1,500.00 = 43,275.00 MZN/month`.

### Example 2 -- Resident employee below MZN 225,000.00 annual threshold

Input line:
`25/03/2026 ; MILLENNIUM BIM ; ORGANIZAÇÃO ABC ; ORDENADO ; +14,000.00 ; MZN`

Reasoning:
Gross salary `14,000.00 MZN/month` → annual `14,000 × 12 = 168,000.00 MZN` (1st category, 2 dependents).
Since `168,000.00 ≤ 225,000.00` (`CIRPS Art. 56(1)`), taxable excess = `0.00 MZN` → **annual IRPS = 0.00 MZN** (and monthly PAYE = `0.00`, below `20,250.00` floor).
INSS employee = `3% × 14,000.00 = 420.00 MZN/month`.

Classification: 1st category. Annual IRPS `MZN 0.00` (`Art. 56(1)`). INSS employee `MZN 420.00/month`.

### Example 3 -- Non-resident consultant

Input line:
`10/04/2026 ; STANDARD BANK ; CLIENTE INTERNACIONAL ; HONORÁRIOS ; +200,000.00 ; MZN`

Reasoning:
Payment to a non-resident for Mozambique-source services (`CIRPS Art. 57(2)`). Non-residents are taxed at a flat 20% final withholding on MZ-source income; progressive brackets and `Arts. 56 / 60` do NOT apply.
IRPS withheld = `200,000.00 × 20% = 40,000.00 MZN`.

Classification: Non-resident, flat 20%. IRPS `MZN 40,000.00`.

### Example 4 -- Self-employed (2nd category), deductible expense

Input line:
`05/05/2026 ; BCI DÉBITO ; CONTABILISTA LDA ; HONORÁRIOS CONTABILIDADE ; -8,000.00 ; MZN`

Reasoning:
Accountancy fee for a 2nd-category taxpayer under mandatory organised accounting (`CIRPS Art. 72`, `Law 11/2025`). Fully deductible against business income.

Classification: 2nd category deductible expense `MZN 8,000.00`.

### Example 5 -- INSS contribution remittance

Input line:
`08/04/2026 ; MILLENNIUM BIM ; INSS ; CONTRIBUIÇÃO MARÇO ; -3,500.00 ; MZN`

Reasoning:
For a `50,000.00 MZN` monthly payroll: total INSS = `7% × 50,000.00 = 3,500.00 MZN` (employee 3% = `1,500.00` + employer 4% = `2,000.00`). Remitted between the 20th of the reference month and the 10th of the following month (`Decree 51/2017 Arts. 12(2), 14(3)`).

Classification: INSS remittance `MZN 3,500.00`. Statutory payroll remittance, not a Box-2 expense.

### Example 6 -- Internal transfer (exclude)

Input line:
`15/05/2026 ; BCI TRANSFERÊNCIA ; CONTA PRÓPRIA - POUPANÇA ; ; -20,000.00 ; MZN`

Reasoning:
Transfer between the client's own accounts. Neither income nor expense. Exclude entirely.

Classification: EXCLUDE.

## Section 5 -- Tier 1 Rules (When Data Is Clear)

### 5.1 Residency Determines the Regime

- **Residence and source (`CIRPS Arts. 20–22, 57`, `Law 11/2025`)** — Effective 1 January 2026, the former 180-day test is replaced: residents include anyone with primary residence in Mozambique, professional activity in Mozambique (unless shown to be secondary), centre of economic interests in Mozambique, or crew of Mozambican-resident ships/aircraft (`Art. 21(1)`), plus household members and nationals on foreign postings not taxed on worldwide income abroad (`Art. 21(2)–(3)`). Non-residents pay flat 20% final withholding (`Art. 57(2)`) or 10% on digital supplies/e-money commissions (`Art. 57(3)`).

### 5.2 The Progressive Scale and Minimum Non-Taxable (Resident)

- **No deduction on 1st-category income (`CIRPS Art. 29`)** — *"Os rendimentos de trabalho dependente sujeitos a imposto são colocados à disposição do seu titular, não sendo efectuada quaisquer deduções."* Employee 3% INSS does NOT reduce IRPS.
- **Minimum non-taxable (`CIRPS Art. 56(1)`)** — Subtract **MZN 225,000.00** from annual taxable income before applying `Art. 54` brackets and *parcelas* (`0 / 2,100 / 10,500 / 35,700 / 141,540`).
- **Monthly payroll withholding (`CIRPS Art. 65-A`)** — Apply the 10-band × 5-dependent table in Section 1 to gross monthly salary (`salário bruto mensal`). `Art. 65-A(5)` taxes 13th/14th-month and holiday subsidies autonomously under the same table.

### 5.3 Income Categories (`CIRPS Arts. 1–17`, `Decree 73/2026 Art. 1`)

**5.3 Income Categories**

| Category | Scope | Notes |
| --- | --- | --- |
| 1st (Primeira) | Dependent / employment income | No INSS deduction (`Art. 29`); monthly PAYE `Art. 65-A` |
| 2nd (Segunda) | Business and professional / self-employed income | Organised accounting mandatory (`Art. 72`, `Law 11/2025`), unless opted into ISPC (`Law 9/2025`) |
| 3rd (Terceira) | Capital income and capital gains | Autonomous capital gains 10%–32% (`Art. 54-A`, `Law 11/2025`) |
| 4th (Quarta) | Rental income (*rendimentos prediais*) | Up to 30% documented maintenance + own-housing loan interest (`Art. 48(1)`) |
| 5th (Quinta) | Other income | No deductions (`Decree 73/2026 Art. 8`) |

### 5.4 Personal / Dependent Collection Deductions (`CIRPS Art. 60(1)`)

`Law 11/2025` neither amended nor repealed `Art. 60(1)`, and re-enacted the `Art. 65-A` monthly table incorporating these exact credits (`1,800 + 600/900/1,200/1,800`):

**5.4 Personal / Dependent Collection Deductions (`CIRPS Art. 60(1)`)**

| Item | Annual deduction from *colecta* (MZN) |
| --- | ---: |
| Each taxpayer (married or single) | 1,800.00 |
| 1 dependent | 600.00 |
| 2 dependents | 900.00 |
| 3 dependents | 1,200.00 |
| 4 or more dependents | 1,800.00 |

- **Double-taxation relief credit** — Foreign tax credit available under `CIRPS Art. 61` / applicable double tax treaties.

### 5.5 The Wholly-and-Exclusively Test (2nd category)

- **Organised accounting (`CIRPS Arts. 34, 72`)** — Effective 1 January 2026, `Law 11/2025` repealed the IRPS simplified bookkeeping and simplified determination regimes (`Arts. 30(1)(b)–(c), 33, 73, 74`); 2nd-category IRPS taxpayers determine taxable profit under `CIRPC` rules (`Art. 34`).

### 5.6 Non-Deductible Items

**5.6 Non-Deductible Items**

| Item | Reason |
| --- | --- |
| Entertainment / personal meals | Private (`CIRPC Art. 36`) |
| Personal living expenses | Not business-related |
| Fines and penalties | Public policy (`CIRPC Art. 36`) |
| IRPS itself | Tax on income |
| Drawings / personal withdrawals | Not an expense |
| Undocumented / confidential expenses | 35% autonomous tax (`Art. 54-A(2)`, `Law 11/2025`) |

### 5.7 INSS (Social Security)

- **INSS rules (`Decree 51/2017`)** — Employee **3%** + employer **4%** = **7%** of monthly regular remuneration (`Art. 11(1)`). Meal subsidy excluded; no statutory ceiling. Employer registers within 15 days (`Art. 7`); workers within 30 days (`Art. 9(2)`); changes within 30 days (`Art. 10`). Payment window: **20th of reference month to 10th of following month** (`Arts. 12(2), 14(3)`). Foreign workers exempt only with consular/certified proof of comparable home-country coverage (`Art. 4`).

## Section 6 -- Tier 2 Catalogue (Reviewer Judgement Required)

### 6.1 Home Office Apportionment (2nd category)

- **Home office apportionment** — Apportion electricity (EDM), water (FIPAG), internet by business-use proportion of the home. Conservative default: 0% until reviewer confirms arrangement.

### 6.2 Vehicle Business Use (2nd category)

- **Vehicle business use** — Business-use percentage of fuel and running costs only; mileage log required. Conservative default: 0%.

### 6.3 Phone / Internet Mixed Use

- **Phone/internet mixed use** — Business portion only (TMCEL / Vodacom / Movitel). Conservative default: 0%.

### 6.4 ISPC Continuation and Reform from 2026 (`Law 9/2025`)

- **ISPC was NOT abolished in 2026.** `Law 9/2025` (effective 1 January 2026; [AT Comunicado N.º 9/2026](https://www.at.gov.mz/api/webdav?path=%2FINFORMA%C3%87%C3%95ES%2FCOMUNICADO%20DE%20IMPRENSA%2FCUMPRIMENTO%20DAS%20OBRIGA%C3%87%C3%95ES%20DECLARATIVAS%20E%20DE%20PAGAMENTO%20DO%20ISPC.pdf)) raises the annual turnover ceiling to **MZN 4,000,000.00**, repeals the `Art. 7` exemption, and sets: **3% / 4% / 5%** progressive rates on goods/agriculture/industry/commerce (`≤ 1M` / `1M–2.5M` / `2.5M–4M`), **12%** on general services, **15%** on liberal professions (maximum 5 years under `Art. 9-A`), and **20%** on turnover above MZN 4,000,000.00. Quarterly payments are due in **January, April, July, October** (waived if `< MZN 500.00`, though return required, `Art. 10-A(2)`) via **Modelo B – Geral**.

### 6.5 Residency Reclassification (2026)

- **Residency reclassification** — `Law 11/2025 Art. 21` removed the 180-day test. Confirm residency under the new criteria for any 2026 computation.

### 6.6 2026 Employee-Only Filing Transition (`Decree 73/2026`)

- `Law 11/2025 Art. 3` repealed the employment-only annual filing exemption (`Art. 52(2)(b)`). `Decree 73/2026 Art. 4(1)` defers submission of the 1st-category-only annual return (`Art. 10(1)(a)`) until AT approves the new form, while `Art. 24(1)` sets May payment against `Art. 10(1)(a)` June filing and `Art. 26(6)` retains legacy final-withholding wording. Confirm AT operational guidance before advising on a 2026 employee-only return.

## Section 7 -- Excel Working Paper Template

```
MOZAMBIQUE IRPS -- WORKING PAPER (MZN)
Tax Year: 2026
Client: ___________________________
Residency: Resident / Non-resident
Income category: 1st (employment) / 2nd (business) / Other
Number of dependents: ____

A. INCOME
  A1. Employment income (1st cat., gross; NO INSS deduction per Art. 29)  ___________
  A2. Business/professional net income (2nd cat., Art. 72)                 ___________
  A3. Rental net income (4th cat., Art. 48)                                ___________
  A4. Other / investment income (if englobado)                             ___________
  A5. TOTAL annual taxable income                                          ___________

B. MINIMUM NON-TAXABLE (Resident only, Art. 56(1))
  B1. Less statutory minimum non-taxable (MZN 225,000.00)                  ___________
  B2. Excess taxable income = MAX(0, A5 - 225,000.00)                      ___________

C. IRPS COMPUTATION (pass to deterministic engine)
  Resident: colecta = (B2 × bracket rate) − parcela a abater (Art. 54)
  Non-resident: tax = A5 × 20% (Art. 57(2))
  C1. Gross IRPS (colecta)                                                 ___________

D. COLLECTION DEDUCTIONS (Resident only, Art. 60(1))
  D1. Personal deduction (MZN 1,800.00)                                    ___________
  D2. Dependent deduction (600 / 900 / 1,200 / 1,800)                      ___________
  D3. Double-taxation relief credit (Art. 61)                              ___________
  D4. TOTAL collection deductions                                          ___________

E. IRPS PAYABLE = MAX(0, C1 - D4)                                          ___________
  E1. Less: PAYE withheld / pagamentos por conta                           ___________
  E2. IRPS due / refund                                                    ___________

F. INSS (employment, separate from IRPS base)
  F1. Employee 3% of monthly regular salary                                ___________
  F2. Employer 4% of monthly regular salary                                ___________
  F3. Total 7% remitted by employer (window: 20th to 10th)                 ___________

REVIEWER FLAGS:
  [ ] Residency confirmed under Law 11/2025 Art. 21?
  [ ] ISPC eligibility under Law 9/2025 checked (if small business)?
  [ ] Art. 56 MZN 225,000 minimum applied before Art. 54 scale?
  [ ] 3% employee INSS NOT deducted from 1st-category IRPS (Art. 29)?
  [ ] Decree 73/2026 Art. 4(1) form approval checked for 1st-cat-only filing?
  [ ] Meal subsidy excluded from INSS base (and 13th month Note 246/2024 checked)?
```

## Section 8 -- Bank Statement Reading Guide

### Mozambican Bank Statement Formats

**Mozambican Bank Statement Formats**

| Bank | Format | Key Fields | Notes |
| --- | --- | --- | --- |
| BCI | PDF, CSV | Data, Descrição, Débito, Crédito, Saldo | Most common; Portuguese descriptions |
| Millennium BIM | PDF, CSV | Data Valor, Descrição, Montante, Saldo | POS shows merchant |
| Standard Bank Moçambique | PDF | Date, Description, Amount, Balance | English/Portuguese mix |
| Absa Bank Moçambique | PDF, CSV | Date, Narrative, Amount, Balance |  |
| Banco Único / Nedbank | PDF | Data, Movimento, Valor, Saldo |  |

### Key Mozambican / Portuguese Banking Terms

**Key Mozambican / Portuguese Banking Terms**

| Term | English | Classification Hint |
| --- | --- | --- |
| TRANSFERÊNCIA / TRF | Transfer | Check direction for income/expense |
| DÉBITO DIRECTO / DD | Direct debit | Regular expense (utility, subscription) |
| SALÁRIO / ORDENADO / VENCIMENTO | Salary | 1st category employment income |
| HONORÁRIOS | Professional fees | 2nd category income |
| LEVANTAMENTO | Cash withdrawal | Ask what cash was spent on |
| ENCARGOS / COMISSÃO BANCÁRIA | Bank charges | Deductible (2nd category) |
| JUROS | Interest | Interest income or bank charge |
| COMPRA POS | Card purchase | Expense — check merchant |
| INSS / SEGURANÇA SOCIAL | Social security | Statutory contribution (not IRPS-deductible) |
| SUBSÍDIO REFEIÇÃO | Meal subsidy | Excluded from INSS base |

## Section 9 -- Onboarding Fallback

If the client provides a bank statement but cannot answer onboarding questions immediately:

1. Classify all transactions using the pattern library (Section 3).
2. Mark all Tier 2 items as "PENDING — reviewer must confirm".
3. Apply conservative defaults (Section 1).
4. Generate the working paper (Section 7) with clear flags.
5. Present the following questions:

```
ONBOARDING QUESTIONS -- MOZAMBIQUE IRPS
1. Residency: do you meet the Law 11/2025 Art. 21 criteria for Mozambique residence?
2. Income category: employment (1st), business/self-employed (2nd), or other?
3. Number of dependents (0–4+)?
4. For self-employed: do you keep organised accounting (Art. 72) or qualify for ISPC (Law 9/2025)?
5. Home office: dedicated space? If yes, what % of the home?
6. Vehicle: used for business? What % is business use? Mileage log?
7. Phone/internet: what % is business use?
8. INSS: are you registered? Are contributions up to date (10th deadline)?
9. Any foreign income / double-taxation relief to claim?
10. Any advance payments (pagamentos por conta) or PAYE already withheld?
```

## Section 10 -- Reference Material

### Key References

**Key References**

| Topic | Reference |
| --- | --- |
| CIRPS (`Law 19/2017`) | [Lei n.º 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf) |
| 2026 Amendments (`Laws 9–12/2025`) | [BR I Série n.º 248, Supl. n.º 1 (AT WebDAV)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf) · [Miramar mirror (Wayback)](https://web.archive.org/web/2/https://miramar.co.mz/wp-content/uploads/2026/01/Tax_Update_Key_Amendments_to_Mozambican_Tax_Legislation_1767376440.pdf) |
| RCIRPS (`Decree 73/2026` & `Decree 51/2018`) | [Decree 73/2026 (Moore)](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf) · [Decree 51/2018 (Wayback)](https://web.archive.org/web/2/https://archive.gazettes.africa/archive/mz/2018/mz-government-gazette-series-i-dated-2018-08-31-no-172.pdf) |
| AT CIRPS Guidance & Worked Tables | [AT 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf) · [OCAM IRPS Manual](https://ocam.org.mz/wp-content/uploads/2024/06/4_Edio_de_Formao_Continua_IRPS_.pdf) |
| ISPC (`Law 9/2025` & AT `Comunicado N.º 9/2026`) | [AT Comunicado N.º 9/2026](https://www.at.gov.mz/api/webdav?path=%2FINFORMA%C3%87%C3%95ES%2FCOMUNICADO%20DE%20IMPRENSA%2FCUMPRIMENTO%20DAS%20OBRIGA%C3%87%C3%95ES%20DECLARATIVAS%20E%20DE%20PAGAMENTO%20DO%20ISPC.pdf) |
| INSS Regulation & Guidance | [Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf) · [Wayback INSS Dúvidas](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/) |
| RGIT Penalties & Policy Rate | [Decree 46/2002 (AT WebDAV)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf) · [Banco de Moçambique MIMO](https://www.bancomoc.mz/pt/media/noticias/taxa-mimo-mantida-em-9-25-30-novembro-2026/) |

### Filing -- Forms & Deadlines (`Decree 51/2018` for 2025 vs `Decree 73/2026` eff. 11 Jan 2027)

**Filing -- Forms & Deadlines**

| Item | 2025 tax year (`Decree 51/2018`) | 2026+ (`Law 11/2025` & `Decree 73/2026`, eff. 11 Jan 2027) | Source |
| --- | --- | --- | --- |
| Annual return | **Modelo 10** | **Modelo 10** (online via [eDeclaração](https://edeclaracao.at.gov.mz/)) | AT / `Decree 73/2026 Art. 11` |
| 1st-category employment only | **Exempt** (`former Art. 52(2)(b)`) | Waiver repealed; **June** filing (`Art. 10(1)(a)`), **deferred until form approved** (`Art. 4(1)`) | `Law 11/2025 Art. 3`; `Decree 73/2026 Arts. 4(1), 10(1)(a)` |
| 2nd-category (with or without others) | **30 April** (`Art. 10(1)`) | **May** (`Art. 10(1)(b)`) | `Decree 51/2018 Art. 10`; `Decree 73/2026 Art. 10(1)(b)` |
| Other ordinary categories | **30 April** (`Art. 10(1)`) | **April** (`Art. 10(1)(d)`) | `Decree 51/2018 Art. 10`; `Decree 73/2026 Art. 10(1)(d)` |
| Capital gains (`Art. 54-A`) | Included in annual return | **30 days** from disposal (return & payment) | `Decree 73/2026 Arts. 10(1)(c), 24(3)` |
| Final IRPS payment | **31 May** (`a`) / **30 June** (`b`) / **31 Aug** (`c`) | **May** (`a` & `b`) / **August** (`c`) | `Decree 51/2018 Art. 24(1)`; `Decree 73/2026 Art. 24(1)` |
| Advance payments (*pagamentos por conta*) | **20 June, 20 September, 20 November** | **20 June, 20 September, 20 November** (80% of prior-yr 2nd-cat IRPS) | `Decree 51/2018 Art. 29`; `Decree 73/2026 Art. 29` |
| Employer PAYE (`M/19`) & WHT | **20th** of following month | **20th** of following month (**10th** for digital WHT `Art. 28-A`) | `Decree 73/2026 Arts. 25(3), 28(6), 28-A` |

*Note:* AT's legacy web calendar still displays `31 March` for employee-only Modelo 10, whereas `Decree 51/2018 Art. 10` exempted employment-only earners and set `30 April` for other categories.

### Penalties & Interest (IRPS — `RGIT Decree 46/2002` & `Decree 73/2026`)

**Penalties & Interest (IRPS)**  _([RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf); [Decree 73/2026](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf))_

| Item | Statutory Rule | Source |
| --- | --- | --- |
| Missing / late tax return | **MZN 3,000.00 – MZN 65,000.00** (doubled for legal persons under `Art. 13(4)`) | `RGIT Decree 46/2002 Art. 25` |
| Unpaid / unremitted withheld tax or missed *pagamentos por conta* | **1× to 2×** the unpaid tax (up to statutory cap) | `RGIT Decree 46/2002 Art. 24(1), (4)(f)` |
| Voluntary disclosure before audit/notice | **50% of minimum** within 30 days (**5%** individuals / **10%** companies if proportional); **100% of minimum** after 30 days | `RGIT Decree 46/2002 Arts. 16–18` |
| Compensatory / indemnity interest | `12-month MAIBOR + 2 p.p.` (2018–2026 baseline) → **national policy rate (*taxa de juro directora*, `taxa MIMO` 9.25% at 30 Nov 2026) + 2 p.p.** (from 11 Jan 2027) | `Decree 51/2018 Art. 20(6)`; `Decree 73/2026 Arts. 20(6), 23` |

*(Pre-2006 MT figures in `Decree 46/2002` are converted at ÷1,000 to MZN; confirm post-2006 RGIT consolidation locally.)*

### INSS Penalties (`Decree 51/2017 Arts. 90, 94, 98`)

**INSS Penalties**  _([Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf); [Wayback INSS Dúvidas](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/))_

| Item | Detail | Source |
| --- | --- | --- |
| Late-payment interest (*juros de mora*) | **2% per month or fraction thereof** (reducible up to 50% or waivable for proven force majeure / production drop) | `Decree 51/2017 Art. 98` |
| Non-registration / missing docs / false declarations | **1 to 5** sector minimum salaries × affected workers | `Decree 51/2017 Art. 94(1)(a), (2)–(3)` |
| Missing remuneration declaration | **1 to 3** sector minimum salaries × affected workers | `Decree 51/2017 Art. 94(1)(b), (2)–(3)` |
| Late docs / late declaration / omitted worker | **1 to 2** sector minimum salaries × affected workers | `Decree 51/2017 Art. 94(1)(c), (2)–(3)` |
| Retaining deducted 3% employee INSS | Punishable as *abuso de confiança* under the Penal Code | `Decree 51/2017 Art. 90` |

### Sector Minimum Wages (2025 from 1 July 2025; 2026 from 1 April 2026)

2025 values set by `Diplomas Ministeriais 87–94/2025` (published on [Wayback INSS Salários Mínimos](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/salarios-minimos-em-vigor/) and [DLA Piper](https://www.dlapiperafrica.com/pt/mozambique/insights/2025/Approval-of-New-Minimum-Wages-2025)). 2026 values set by `Diplomas Ministeriais 34–41/2026` (BR I Série n.º 94 of 20 May 2026, retroactive to **1 April 2026**; public administration and kapenta fishing unchanged).

| Sector | 2025 monthly minimum (MZN) | 2026 monthly minimum (MZN, from 1 Apr 2026) |
| --- | ---: | ---: |
| Agriculture, livestock, hunting, forestry | 6,688.00 | 7,072.00 |
| Maritime/industrial/semi-industrial fishing | 6,726.88 | 7,063.22 |
| Kapenta fishing | 4,991.09 | 4,991.09 |
| Mineral extraction — large companies | 15,176.66 | 16,239.06 |
| Mineral extraction — medium enterprises | 8,008.00 | 8,488.48 |
| Mineral extraction — micro/small (incl. salt) | 6,538.44 | 6,824.17 |
| Manufacturing (excl. bread & cashew) | 10,147.50 | 10,622.50 |
| Bread manufacturing | 7,200.00 | 7,500.00 |
| Cashew industry | 6,653.21 | 7,000.00 |
| Electricity/gas/water — large companies | 12,275.00 | 12,775.00 |
| Electricity/gas/water — small/medium | 9,960.62 | 10,366.00 |
| Construction | 8,400.00 | 8,652.00 |
| Non-financial services | 10,310.00 | 10,845.00 |
| Hotels/tourism | 9,700.00 | 10,600.00 |
| Private security (`Diploma 40/2026`) | 8,465.00 | 8,690.00 |
| Fuel retail (`Diploma 39/2026`) | 9,739.00 | 10,079.00 |
| Banking & insurance (`Diploma 41/2026`) | 19,043.61 | 20,361.43 |
| Microfinance & micro-insurance (`Diploma 41/2026`) | 16,764.47 | 17,924.17 |

### Municipal Personal Tax (*Imposto Pessoal Autárquico*, `Decree 63/2009 Art. 8`)

Annual municipal tax withheld from 1st-category employees' pay (`Decree 63/2009 Art. 14(2)`), set at **1% to 4%** (`Level A = 4%`, `Level D = 1%`) of the highest sectoral minimum wage in force on **30 June of the prior year** ([Decree 63/2009](https://fracessoriasa.co.mz/wp-content/uploads/2021/03/19-Decreto-63-2009-Codigo-Tributario-Autartico.pdf)). For 2026 Level A (e.g., Maputo), `4% × 19,043.61 = 761.74 MZN` — confirm current municipal notice locally.

### Test Suite

Input: Resident, annual employment income 600,000.00, single (0 dependents).
Expected: Excess above 225,000.00 = `375,000.00` (20% band) → `375,000 × 20% − 10,500 = 64,500.00` colecta; less 1,800.00 personal deduction = **62,700.00** (equals `5,225.00/mo × 12` under `Art. 65-A`).

Input: Resident, annual 168,000.00, 2 dependents.
Expected: Below MZN 225,000.00 `Art. 56(1)` floor → **0.00** IRPS.

Input: Resident, annual 42,000.00, single.
Expected: Below MZN 225,000.00 `Art. 56(1)` floor → **0.00** IRPS.

Input: Resident, annual 2,000,000.00, single (0 dependents).
Expected: Excess above 225,000.00 = `1,775,000.00` (32% band) → `1,775,000 × 32% − 141,540 = 426,460.00` colecta; less 1,800.00 personal deduction = **424,660.00**.

Input: Non-resident, 200,000.00.
Expected: `200,000 × 20% = 40,000.00`. No personal deductions (`Art. 57(2)`).

Input: Monthly salary 50,000.00.
Expected: Employee 3% = `1,500.00`; employer 4% = `2,000.00`; total 7% = `3,500.00` remitted by employer (`1,500 + 2,000 = 3,500`).

Input: Salary 30,000.00 + meal subsidy 4,000.00.
Expected: INSS base = `30,000.00` (meal subsidy excluded). Employee 3% = `900.00`; employer 4% = `1,200.00`; total = `2,100.00`.

```oa-check
name: MZ IRPS annual resident reconciliation (600,000 MZN, 0 dependents)
inputs:
  annual_salary: 600000
  art56_min: 225000
  band3_rate: 20
  band3_parcela: 10500
  personal_ded: 1800
  paye_band_base: 1775
  paye_band_floor: 32750
  paye_coef: 20
steps:
  - excess: annual_salary - art56_min
  - colecta: pct(excess, band3_rate) - band3_parcela
  - annual_irps: colecta - personal_ded
  - monthly_gross: annual_salary / 12
  - monthly_paye: paye_band_base + pct(monthly_gross - paye_band_floor, paye_coef)
  - paye_annualised: monthly_paye * 12
expected:
  excess: 375000
  colecta: 64500
  annual_irps: 62700
  monthly_paye: 5225
  paye_annualised: 62700
```

```oa-check
name: MZ IRPS top bracket vs Art 56 floor (2,000,000 MZN and 168,000 MZN)
inputs:
  high_income: 2000000
  low_income: 168000
  art56_min: 225000
  top_rate: 32
  top_parcela: 141540
  personal_ded: 1800
steps:
  - high_excess: max(0, high_income - art56_min)
  - high_colecta: pct(high_excess, top_rate) - top_parcela
  - high_irps: max(0, high_colecta - personal_ded)
  - low_excess: max(0, low_income - art56_min)
expected:
  high_excess: 1775000
  high_colecta: 426460
  high_irps: 424660
  low_excess: 0
```

## Section 11 -- Law No. 11/2025 & Law No. 9/2025 (In Force 1 January 2026)

`Law 11/2025` (IRPS) and `Law 9/2025` (ISPC) took effect on **1 January 2026**; `Decree 73/2026` (new RCIRPS) enters into force on **11 January 2027**.

1. **Residence (`Law 11/2025 Art. 21`)** — Turns on primary residence, professional activity in Mozambique unless shown to be secondary, centre of economic interests, or Mozambican crew rule, plus mandatory communication of residence (`Art. 21(4)`).
2. **2nd-category organised accounting (`Law 11/2025 Arts. 3, 4, 72`)** — Simplified IRPS regimes (`Arts. 30(1)(b)–(c), 33, 73, 74`) are repealed; affected taxpayers move to organised accounting (`técnico de contas` designation deferred to May 2027 under `Decree 73/2026 Art. 4(3)`).
3. **ISPC continues (`Law 9/2025`, `AT Comunicado N.º 9/2026`)** — MZN 4,000,000.00 ceiling; 3%/4%/5% goods, 12% general services, 15% liberal professions (5-year limit), 20% excess; `Art. 7` exemption repealed.
4. **Employment-only annual return (`Law 11/2025 Art. 3`, `Decree 73/2026 Arts. 4(1), 10(1)(a)`)** — Waiver repealed from 1 Jan 2026; filing scheduled for June (`Art. 10(1)(a)`) but **deferred until AT approves the form** (`Art. 4(1)`).
5. **Digital / e-money 10% final WHT (`Art. 57(3)(e)–(f)`)** — 10% final WHT on e-money agent commissions (remitted by 20th) and non-resident digital goods/services (remitted by **10th** under `Decree 73/2026 Art. 28-A`).
6. **Autonomous capital gains (`Art. 54-A`)** — Taxed on the 10%–32% scale, filed and paid within 30 days (`Decree 73/2026 Arts. 10(1)(c), 24(3)`). Unsubstantiated/confidential expenses taxed at 35% (`Art. 54-A(2)`).

## PROHIBITIONS

- NEVER omit the `CIRPS Art. 56(1)` **MZN 225,000.00** minimum non-taxable subtraction before applying `Art. 54` brackets.
- NEVER deduct employee 3% INSS from 1st-category employment income (`CIRPS Art. 29` prohibits any deductions).
- NEVER state that ISPC was abolished in 2026 (`Law 9/2025` continues and expands ISPC to MZN 4,000,000).
- NEVER apply the progressive scale without confirming residency (`Law 11/2025 Art. 21`) — non-residents pay flat 20% (`Art. 57(2)`).
- NEVER apply `Art. 60(1)` personal/dependent deductions to a non-resident.
- NEVER include the meal subsidy in the INSS contribution base (`Decree 51/2017 Art. 11`).
- NEVER state a total INSS rate other than 7% (3% employee + 4% employer).
- NEVER include IRPS itself, fines, drawings, or personal expenses as 2nd-category deductions.
- NEVER present tax calculations as definitive — always label as estimated and pending local Mozambican practitioner review.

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
