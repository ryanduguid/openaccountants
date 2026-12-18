---
name: mozambique-payroll
description: Use this skill whenever asked about Mozambique payroll processing for employed persons in 2026. Trigger on phrases like "Mozambique payroll", "IRPS withholding", "IRPS Moçambique", "INSS deduction", "segurança social Moçambique", "PAYE Mozambique", "Form 19", "Modelo 19", "M/19", "tax withholding Mozambique", "salário líquido Moçambique", "net salary Mozambique", "employer INSS Mozambique", "salário mínimo Moçambique", "minimum wage Mozambique", "gross to net Mozambique", "non-resident 20% Mozambique", "Lista Nominal", or any question about computing employee pay, income-tax withholding, or social-security contributions for Mozambique-based employees. This skill covers IRPS (income tax) monthly withholding under CIRPS Art. 65-A (gross salary base, no INSS deduction per Art. 29), INSS social security (employee 3% + employer 4%), non-resident flat withholding, minimum wage by sector, and filing obligations to AT and INSS. ALWAYS read this skill before processing any Mozambique payroll.
version: 0.6
jurisdiction: MZ
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - payroll-workflow-base
category: payroll
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mozambique Payroll

> **Tier 2 (primary-source verified) — pending local Mozambican practitioner sign-off.** Verified against [Law 19/2017 (CIRPS republication)](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf), [BR I Série n.º 248, Supl. n.º 1 (Laws 9–12/2025)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf), [AT CIRPS 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf), [Decree 73/2026 (RCIRPS)](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf), [Decree 51/2017 (INSS)](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf), [RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf), [Wayback INSS Taxa](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/taxa-contributiva-contribuinte/), [Wayback INSS Dúvidas](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/), [Wayback INSS Salários Mínimos](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/salarios-minimos-em-vigor/) and [Banco de Moçambique MIMO](https://www.bancomoc.mz/pt/media/noticias/taxa-mimo-mantida-em-9-25-30-novembro-2026/).

## Section 1 -- Quick Reference

**Quick Reference table**

| Field | Value |
| --- | --- |
| Country | Mozambique (República de Moçambique) |
| Currency | Metical (MZN / MT) only |
| Standard pay frequency | Monthly (most common) |
| Tax year | Calendar year (1 January – 31 December) (`Decree 51/2018 Art. 53`; `Decree 73/2026 Art. 53`) |
| Income tax | YES — IRPS (*Imposto sobre o Rendimento das Pessoas Singulares*), progressive 10%–32% (`Art. 54`, excess over `Art. 56` MZN 225,000), employer-withheld monthly under `Art. 65-A` |
| Tax authority | AT (Autoridade Tributária de Moçambique — [at.gov.mz](https://www.at.gov.mz/)) |
| Social security authority | INSS (Instituto Nacional de Segurança Social — [Wayback INSS](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/)) |
| Resident PAYE | Monthly `Art. 65-A` table keyed to **gross monthly salary** (`salário bruto mensal`) × dependents (0–4+); **no 3% INSS deduction** (`CIRPS Art. 29`) |
| Non-resident tax | Flat **20%** final withholding on MZ-source employment income (`CIRPS Art. 57(2)(b)`) |
| IRPS PAYE form & deadline | **Modelo 19 (M/19)**, remitted by the **20th** of the following month (`Decree 73/2026 Art. 25(3)`) |
| INSS return & payment window | **20th of reference month to 10th of following month** via SISSMO (`Decree 51/2017 Arts. 12(2), 14(3)`) |
| Annual Nominal List (*Lista Nominal*) | By **30 April** each year (`RSM 2025 pp.3–4`) |
| Key legislation | `CIRPS` (`Law 19/2017`, amended `Law 11/2025` eff. 1 Jan 2026); `RCIRPS` (`Decree 73/2026` eff. 11 Jan 2027); `Decree 51/2017` (INSS); `RGIT` (`Decree 46/2002`); `Labour Law` (`Law 13/2023`) |
| Validated by | Pending — requires sign-off by a licensed Mozambican accountant |

## Section 2 -- Income Tax Withholding (IRPS — *Imposto sobre o Rendimento das Pessoas Singulares*)

Mozambique **does** levy personal income tax on employees. The employer is the **withholding agent**: it deducts IRPS monthly from gross salary (`CIRPS Art. 65-A`, `Decree 73/2026 Art. 26`) and remits it to AT via `Modelo 19` by the **20th of the following month**.

> Os rendimentos de trabalho dependente sujeitos a imposto são colocados à disposição do seu titular, não sendo efectuada quaisquer deduções. (`CIRPS Art. 29`, [Law 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf))

Employee **3% INSS contributions are NOT deductible** from 1st-category employment income for IRPS (`CIRPS Art. 29`; `AT 100 Questões` line 321; `Law 11/2025 Art. 65-A` explicit `"salário bruto mensal"`).

### IRPS Annual Progressive Table — Residents (`CIRPS Arts. 54, 56 and 60`)

Under `CIRPS Art. 56(1)` (unchanged in 2026), annual taxable income `≤ MZN 225,000.00` is exempt; the `Art. 54` brackets apply to the **excess above MZN 225,000.00**, followed by `Art. 60(1)` collection deductions (`1,800.00 MZN` personal + `600 / 900 / 1,200 / 1,800 MZN` for `1 / 2 / 3 / 4+` dependents).

**IRPS Annual Scale (`CIRPS Art. 54`, applied to excess over MZN 225,000.00)**  _([Law 19/2017](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf); [AT 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf))_

| Excess taxable income above MZN 225,000 (MZN) | Marginal rate | Parcela a abater (MZN) |
| --- | --- | ---: |
| 0 – 42,000 | **10%** | 0 |
| 42,000 – 168,000 | **15%** | 2,100 |
| 168,000 – 504,000 | **20%** | 10,500 |
| 504,000 – 1,512,000 | **25%** | 35,700 |
| Over 1,512,000 | **32%** | 141,540 |

- **Annual formula** — `IRPS_annual = max(0, (excess × marginal_rate − parcela_a_abater) − Art_60_deductions)`, where `excess = max(0, annual_gross − 225,000)`. (`CIRPS Arts. 29, 54, 56, 60`)

### Monthly PAYE Table — Operative Payroll Mechanism (`CIRPS Art. 65-A`, `Law 11/2025`)

Formula: `IRPS_mensal = Valor_tabela(salário bruto, dependentes) + Coeficiente × (salário bruto − limite inferior)`  _([Law 11/2025 Art. 65-A](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf); [Decree 73/2026 Art. 26(3)](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf))_

| Gross monthly salary (`salário bruto mensal`, MZN) | 0 dep | 1 dep | 2 dep | 3 dep | 4+ dep | Coefficient |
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

- **Exact mathematical reconciliation** — At `20,250.00 MZN/month` (`243,000.00/year`, 0 dependents): `(243,000 − 225,000) × 10% = 1,800.00`, minus `1,800.00` personal deduction (`Art. 60`) = **0.00**. For a steady 12-month salary at any level, `Art. 65-A × 12` equals `Arts. 54 + 56 + 60` to the centavo (`AT 100 Questões` Tables 1–16).
- **13th/14th month and holiday subsidies (`Art. 65-A(5)`)** — Subject to **autonomous** IRPS withholding using the `Art. 65-A` table separately (do not combine into the regular month's salary).

### Non-residents

The **20%** final withholding route for Mozambique-source employment income (`CIRPS Art. 57(2)(b)`) requires non-residence under `Law 11/2025 Art. 21` (effective 1 January 2026). An individual can remain resident whilst outside Mozambique. [Law 19/2017 Art. 57](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf) · [Law 11/2025 Arts. 21 and 57](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf)

### Other IRPS rates relevant to payroll-adjacent income

**Other IRPS rates relevant to payroll-adjacent income**  _([CIRPS Art. 57](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf); [Law 11/2025 Art. 57](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf); [Decree 73/2026 Art. 28](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf))_

| Income type | Rate | Source |
| --- | --- | --- |
| Independent/professional services (resident, by organised-accounting payer) | **20%** (on account) | `Decree 73/2026 Art. 28(1)(d)` |
| Professional artists and athletes (non-resident) | **10%** (final WHT) | `CIRPS Art. 57(3)` |
| Electronic-money agents' commissions | **10%** (final WHT, due 20th) | `Law 11/2025 Art. 57(3)(e)`; `Decree 73/2026 Art. 28(5)–(6)` |
| Non-resident digital goods/services (or non-IRPS-subject payer) | **10%** (final WHT, due **10th**) | `Law 11/2025 Art. 57(3)(f)`; `Decree 73/2026 Art. 28-A` |

## Section 3 -- Social Security (INSS) — Employee + Employer

**INSS rates**  _([Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf); [Wayback INSS Taxa](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/taxa-contributiva-contribuinte/))_

| Party | Rate | Source |
| --- | --- | --- |
| **Employee** | **3%** | `Decree 51/2017`; INSS *Taxa Contributiva* |
| **Employer** | **4%** | `Decree 51/2017`; INSS *Taxa Contributiva* |
| **Total** | **7%** | `Decree 51/2017`; INSS *Taxa Contributiva* |

*Column check:* employee 3% + employer 4% = **7%** total.

- **INSS base (`Decree 51/2017 Art. 11(1)`)** — Basic salary, seniority bonuses, management bonuses (*gratificação de gerência*), regular productivity/attendance premiums, substitution pay, night-work pay, and regular allowances/commissions.
- **Excluded from base & 13th-month conflict** — Meal subsidies and irregular one-off payments/reimbursements are excluded. However, INSS [Dúvidas Q7](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/duvidas/) states *"O 13° vencimento é incluso na declaração do mês em que é recebido"*, whereas [RSM 2025 p.16](https://www.rsm.global/mozambique/sites/default/files/media/2025/Mozambique%20Tax%20Pocket%20Guide%202025%20ENG.pdf) cites INSS Note `246/INSS/GAB-DG/432/2024` as excluding holiday pay, profit-sharing, dividends, and similar irregular payments. Flag 13th-month INSS treatment until the verbatim text of Note `246/2024` is obtained.
- **No salary floor or ceiling** — `Decree 51/2017` specifies no statutory cap or floor (other than sectoral minimum-wage compliance).
- **Employee 3% is NOT IRPS-deductible** — `CIRPS Art. 29` prohibits deductions from 1st-category income.
- **Registration & expat rules (`Decree 51/2017 Arts. 4, 7, 9, 123`)** — Employer registers within 15 days (`Art. 7`); workers within 30 days (`Art. 9(2)`). Foreign workers are exempt only with consular/certified proof of comparable foreign coverage (`Art. 4(1)–(2)`), and may reclaim pension contributions on permanent departure within **1 year** of the last contribution (`Art. 123(3)–(4)`).

## Section 4 -- Minimum Wage (sectoral)

Mozambique sets minimum wages by sector. 2025 values (`Diplomas Ministeriais 87–94/2025`) ran from 1 July 2025 ([Wayback INSS Salários Mínimos](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/salarios-minimos-em-vigor/); [DLA Piper 2025](https://www.dlapiperafrica.com/pt/mozambique/insights/2025/Approval-of-New-Minimum-Wages-2025)). 2026 values (`Diplomas Ministeriais 34–41/2026`, BR I Série n.º 94 of 20 May 2026) apply retroactively from **1 April 2026** (with Private Security at `8,690.00` per `Diploma 40/2026` and Microfinance at `17,924.17` per `Diploma 41/2026`). Selected monthly figures (MZN):

| Sector | From 1 Jul 2025 (MZN/month) | From 1 Apr 2026 (MZN/month) | Reference |
| --- | ---: | ---: | --- |
| Agriculture, livestock, hunting, forestry | 6,688.00 | 7,072.00 | `Diploma 87/2025`; `2026 MW` |
| Fishing (maritime/industrial/semi-industrial) | 6,726.88 | 7,063.22 | `Diploma 88/2025`; `2026 MW` |
| Construction | 8,400.00 | 8,652.00 | `Diploma 92/2025`; `2026 MW` |
| Private security | 8,465.00 | 8,690.00 | `Diploma 93/2025`; `Diploma 40/2026` |
| Fuel retail | 9,739.00 | 10,079.00 | `Diploma 93/2025`; `Diploma 39/2026` |
| Hotels / tourism | 9,700.00 | 10,600.00 | `Diploma 93/2025`; `2026 MW` |
| Non-financial services (general) | 10,310.00 | 10,845.00 | `Diploma 93/2025`; `2026 MW` |
| Microfinance / micro-insurance | 16,764.47 | 17,924.17 | `Diploma 94/2025`; `Diploma 41/2026` |
| Financial services — banks / insurance | 19,043.61 | 20,361.43 | `Diploma 94/2025`; `Diploma 41/2026` |

> From 1 April 2026, the banking/insurance sector minimum (`20,361.43 MZN/month`) exceeds the `20,250.00` IRPS PAYE floor (`11.14 MZN/month` PAYE at 0 dependents), while all other sector minimums remain below `20,250.00` (0% IRPS PAYE, 3% INSS).

## Section 5 -- Conservative Defaults

**Conservative Defaults table**

| Unknown | Conservative default | Why |
| --- | --- | --- |
| Residency status | Confirm under `Law 11/2025 Art. 21` before choosing table | 180-day test repealed 1 Jan 2026 |
| Number of dependents | Use **0 dependents** if unproven | Fewer dependents → higher withholding |
| INSS base composition | Include regular remuneration; exclude meal subsidy (`Art. 11(1)`) | `Decree 51/2017 Art. 11` |
| INSS ceiling | **None** — contribute on full regular remuneration | No statutory cap in `Decree 51/2017` |
| Employee INSS deductibility for IRPS | **NOT deductible** (`0.00`) | `CIRPS Art. 29` prohibits deductions |
| Expat INSS | Register and contribute **3% / 4%** unless consular/certified exemption proof held | `Decree 51/2017 Art. 4` |
| Currency | Metical (MZN) | Local currency |

## Section 6 -- Required Inputs + Refusal Catalogue

### Required inputs before computing payroll

- **1. Gross salary** — Gross monthly salary in Meticais (separated into regular remuneration vs meal subsidy and irregular items).
- **2. Residency status** — Residency under `Law 11/2025 Art. 21` and supporting evidence.
- **3. Number of dependents** — Dependents (`0–4+`) declared per `Decree 73/2026 Art. 26(2)`.
- **4. Pay frequency & sector** — Monthly assumed; sector required for minimum-wage compliance.
- **5. Expat foreign coverage** — Whether consular/certified exemption under `Decree 51/2017 Art. 4` is approved.

### Refusal catalogue

**Refusal catalogue**

| Situation | Action |
| --- | --- |
| No gross salary provided | REFUSE — request salary in Meticais |
| Salary stated in USD/EUR with no MZN conversion and no rate | REFUSE — request MZN figure |
| Request to deduct 3% employee INSS before IRPS | REFUSE — prohibited by `CIRPS Art. 29` |
| Request to apply resident table to a non-resident (or vice versa) | REFUSE — confirm residency under `Law 11/2025 Art. 21` |
| Request to omit IRPS or INSS | REFUSE — statutory; retaining employee 3% INSS is criminal *abuso de confiança* (`Decree 51/2017 Art. 90`) |
| Definitive "this is your exact tax" assertion requested | REFUSE — outputs are estimates pending local Mozambican practitioner sign-off |

## Section 7 -- Transaction / Payment Pattern Library

### Salary credits (money arriving in an employee account)

| Pattern (case-insensitive) | Classification |
| --- | --- |
| `SALARIO`, `ORDENADO`, `VENCIMENTO`, `PAGAMENTO SALARIO` | Net salary payment |
| `TRANSF.* [empresa]`, `CREDITO SALARIO` | Net salary payment |
| `SUBSIDIO REFEICAO`, `SUBS. ALIMENTACAO` | Meal subsidy (excluded from INSS base) |
| `13.* MES`, `SUBSIDIO NATAL` | 13th month (autonomous IRPS `Art. 65-A(5)`; check INSS `Dúvidas` Q7 vs Note `246/2024`) |
| `REEMBOLSO INSS`, `DEVOLUCAO INSS` | INSS refund/adjustment — not income |

### Employer debits (money leaving the employer account)

| Pattern | Classification |
| --- | --- |
| `AT`, `IRPS`, `RETENCAO IRPS`, `MODELO 19`, `M/19` | IRPS PAYE remitted to AT (due 20th) |
| `INSS`, `SEGURANCA SOCIAL`, `CONTRIBUICAO INSS` | INSS contribution (employer 4% + employee 3%, due 10th) |
| `PAGAMENTO SALARIOS`, `FOLHA SALARIAL`, `PROCESSAMENTO` | Net wages disbursed to employees |
| `IRPC`, `IMPOSTO RENDIMENTO PESSOAS COLECTIVAS` | Corporate income tax — not payroll |

## Section 8 -- Worked Examples

> All resident examples apply `CIRPS Art. 65-A` directly to **gross monthly salary** (no INSS deduction per `Art. 29`) and cross-check exact annual parity with `Arts. 54, 56 (225,000), 60`. INSS employee = 3%, employer = 4%, no ceiling.

### Example 1 — 2026 agriculture minimum-wage earner, below PAYE floor

**Inputs:** Salary **7,072.00 MZN/month** (2026 agriculture minimum from 1 Apr 2026), resident, 0 dependents.

- Monthly gross `7,072.00 ≤ 20,249.99` → **IRPS PAYE = 0.00 MZN**.
- INSS employee = `3% × 7,072.00 = 212.16 MZN`.
- **Net pay** = `7,072.00 − 0.00 − 212.16 = 6,859.84 MZN`.
- Employer INSS = `4% × 7,072.00 = 282.88 MZN`; total employer cost = `7,072.00 + 282.88 = 7,354.88 MZN`.

### Example 2 — 2026 banking minimum-wage earner, just above PAYE floor

**Inputs:** Salary **20,361.43 MZN/month** (2026 banking/insurance minimum from 1 Apr 2026), resident, 0 dependents.

- `Art. 65-A` band `20,250.00 – 20,749.99` (0 dep): `0.00 + 0.10 × (20,361.43 − 20,250.00) = 11.14 MZN` PAYE.
- INSS employee = `3% × 20,361.43 = 610.84 MZN`.
- **Net pay** = `20,361.43 − 11.14 − 610.84 = 19,739.45 MZN`.
- *(Annual cross-check: `20,361.43 × 12 = 244,337.16`; excess `244,337.16 − 225,000 = 19,337.16`; `19,337.16 × 10% − 1,800 = 133.72/yr = 11.14/mo`.)*

### Example 3 — Mid earner (30,000.00 MZN/month, 0 dependents; AT Table 3–4 pattern)

**Inputs:** Salary **30,000.00 MZN/month**, resident, 0 dependents.

- `Art. 65-A` band `22,250.00 – 32,749.99` (0 dep): `200.00 + 0.15 × (30,000.00 − 22,250.00) = 200.00 + 1,162.50 = 1,362.50 MZN` PAYE.
- Annual cross-check: `30,000 × 12 = 360,000.00`; excess `360,000 − 225,000 = 135,000.00`; `(135,000 × 15% − 2,100) − 1,800 = 18,150 − 1,800 = 16,350.00/yr` (`16,350.00 / 12 = 1,362.50 MZN/mo`).
- INSS employee = `3% × 30,000.00 = 900.00 MZN` (not deducted from IRPS).
- **Employee deductions** = `1,362.50 + 900.00 = 2,262.50 MZN`.
- **Net pay** = `30,000.00 − 2,262.50 = 27,737.50 MZN`.

### Example 4 — Higher earner (60,000.00 MZN/month, 0 dependents)

**Inputs:** Salary **60,000.00 MZN/month**, resident, 0 dependents.

- `Art. 65-A` band `32,750.00 – 60,749.99` (0 dep): `1,775.00 + 0.20 × (60,000.00 − 32,750.00) = 1,775.00 + 5,450.00 = 7,225.00 MZN` PAYE.
- Annual cross-check: `60,000 × 12 = 720,000.00`; excess `720,000 − 225,000 = 495,000.00`; `(495,000 × 20% − 10,500) − 1,800 = 88,500 − 1,800 = 86,700.00/yr` (`86,700 / 12 = 7,225.00 MZN/mo`).
- INSS employee = `3% × 60,000.00 = 1,800.00 MZN`.
- **Employee deductions** = `7,225.00 + 1,800.00 = 9,025.00 MZN`.
- **Net pay** = `60,000.00 − 9,025.00 = 50,975.00 MZN`.

### Example 5 — Top-band earner (150,000.00 MZN/month, 0 dependents)

**Inputs:** Salary **150,000.00 MZN/month**, resident, 0 dependents.

- `Art. 65-A` band `144,750.00+` (0 dep): `28,375.00 + 0.32 × (150,000.00 − 144,750.00) = 28,375.00 + 1,680.00 = 30,055.00 MZN` PAYE.
- Annual cross-check: `150,000 × 12 = 1,800,000.00`; excess `1,800,000 − 225,000 = 1,575,000.00`; `(1,575,000 × 32% − 141,540) − 1,800 = 362,460 − 1,800 = 360,660.00/yr` (`360,660 / 12 = 30,055.00 MZN/mo`).
- INSS employee = `3% × 150,000.00 = 4,500.00 MZN`.
- **Employee deductions** = `30,055.00 + 4,500.00 = 34,555.00 MZN`.
- **Net pay** = `150,000.00 − 34,555.00 = 115,445.00 MZN`.

### Example 6 — Non-resident, flat 20%

**Inputs:** MZ-source employment income **60,000.00 MZN/month**, **non-resident**.

- Non-resident final WHT = `20% × 60,000.00 = 12,000.00 MZN` (`CIRPS Art. 57(2)(b)`).
- INSS (`Decree 51/2017 Arts. 3–4`): `3%` employee (`1,800.00`) + `4%` employer (`2,400.00`) apply unless consular/certified proof of comparable foreign coverage is approved.
- **Net pay** (assuming INSS applies) = `60,000.00 − 12,000.00 − 1,800.00 = 46,200.00 MZN` (or `48,000.00 MZN` if INSS exempt).

### Example 7 — Employer total cost of a mid earner (30,000.00 MZN/month)

| Employer cost item | Computation | Amount (MZN) |
| --- | --- | ---: |
| Gross salary | — | 30,000.00 |
| INSS employer 4% | `4% × 30,000.00` | 1,200.00 |
| **Total employer cost** | `30,000.00 + 1,200.00` | **31,200.00** |

## Section 9 -- Tier 1 Rules (hard, non-negotiable)

- **1. IRPS withholding and filing** — IRPS is employer-withheld monthly on gross salary (`Art. 65-A`) and remitted via `Modelo 19 (M/19)` by the **20th** of the following month (`Decree 73/2026 Art. 25(3)`).
- **2. INSS rate, base and filing** — Employee 3% + employer 4% = 7% on regular remuneration, no ceiling, declared and paid **20th–10th** (`Decree 51/2017 Arts. 11, 12(2), 14(3)`).
- **3. Employee INSS is NOT deductible from IRPS** — `CIRPS Art. 29` prohibits deductions from 1st-category employment income; `Art. 65-A` applies directly to gross monthly salary.
- **4. 0% PAYE floor & Art. 56** — Monthly gross `≤ 20,249.99 MZN` (and annual taxable `≤ 225,000.00 MZN` under `Art. 56(1)`) pays 0% IRPS.
- **5. Non-resident flat rate** — Non-residents pay flat **20%** final WHT on MZ-source employment income (`Art. 57(2)(b)`).
- **6. Exclusions from INSS base** — Meal subsidies and irregular payments/reimbursements are excluded; flag 13th-month INSS (`Dúvidas` Q7 vs Note `246/2024`).
- **7. Nominal List deadline** — Annual *Lista Nominal* due **30 April** (`RSM 2025 pp.3–4`).
- **8. Law 11/2025 residency & 2026 return transition** — 180-day test repealed 1 Jan 2026 (`Art. 21`); 1st-cat-only annual filing waiver repealed (`Art. 3`), with filing deferred pending form approval (`Decree 73/2026 Art. 4(1)`).
- **9. Estimate disclaimer** — Outputs are estimates pending licensed Mozambican practitioner sign-off.

## Section 10 -- Tier 2 Catalogue (reviewer judgement required)

| Question | Why it needs a reviewer |
| --- | --- |
| 13th-month INSS inclusion vs exclusion | `INSS Dúvidas Q7` includes 13th month; `RSM 2025` / Note `246/2024` excludes irregular/holiday pay |
| 2026 employee-only final-return transition | `Decree 73/2026 Art. 4(1)` defers filing until form approved; `Art. 10(1)(a)` June vs `Art. 24(1)` May payment |
| Residency determination under `Law 11/2025` | 180-day test removed; facts-and-circumstances criteria apply (`Art. 21`) |
| Foreign-worker INSS exemption | Requires consular/certified foreign-scheme proof (`Decree 51/2017 Art. 4`) |
| Post-2006 RGIT consolidation check | Confirm no post-2002 amendment to `Decree 46/2002 Art. 25` fines outside Metical redenomination |
| Current municipal *Imposto Pessoal Autárquico* | Confirm annual municipal notice (`Decree 63/2009 Art. 8`: 4% Level A = `761.74 MZN` in 2026) |

## Section 11 -- Excel Working Paper Template

| Col | Header | Formula / source |
| --- | --- | --- |
| A | Employee name | input |
| B | Resident? (Y/N) | input |
| C | Dependents (0–4+) | input |
| D | Gross monthly salary (MZN) | input (regular remuneration) |
| E | Employee INSS 3% | `=D*3%` |
| F | Employer INSS 4% | `=D*4%` |
| G | Below PAYE floor? | `=IF(D<=20249.99,TRUE,FALSE)` |
| H | Excess over Art. 56 (resident) | `=MAX(0, D*12 - 225000)` |
| I | Annual IRPS (resident) | `=IF(H<=0,0,MAX(0,IF(H<=42000,H*0.10,IF(H<=168000,H*0.15-2100,IF(H<=504000,H*0.20-10500,IF(H<=1512000,H*0.25-35700,H*0.32-141540))))-1800-IF(C=0,0,IF(C=1,600,IF(C=2,900,IF(C=3,1200,1800))))))` |
| J | Monthly IRPS | `=IF(B="N", D*20%, IF(G, 0, I/12))` |
| K | Employee deductions | `=E+J` |
| L | Net pay | `=D-K` |
| M | Total employer cost | `=D+F` |

*(For variable monthly pay or dependents-adjusted threshold bands, use the exact `Art. 65-A` lookup table in Section 2 on `D` directly.)*

## Section 12 -- Bank Statement / Terminology Reading Guide

| Portuguese term | English / meaning |
| --- | --- |
| Salário / Ordenado / Vencimento | Salary / wage |
| Folha salarial / Processamento de salários | Payroll / payroll run |
| Retenção na fonte | Withholding at source |
| IRPS / Modelo 19 (M/19) | Personal income tax / monthly PAYE return |
| INSS / SISSMO | Social Security Institute / electronic portal |
| Lista Nominal | Annual employee nominal roster (due 30 April) |
| Subsídio de refeição / alimentação | Meal subsidy (excluded from INSS base) |
| Subsídio de férias / 13.º mês | Holiday pay / 13th month (`Art. 65-A(5)` autonomous IRPS) |
| Mínimo não tributável | `Art. 56(1)` annual exempt amount (MZN 225,000.00) |
| Taxa de juro directora (MIMO) | Banco de Moçambique policy rate (9.25% at 30 Nov 2026) |

## Section 13 -- Onboarding Fallback

1. **No prior payroll register available** → request the last 3 months of *folhas salariais*, INSS SISSMO guides, and AT `Modelo 19` receipts.
2. **Unknown dependents** → default **0 dependents**, flag for confirmation.
3. **Unknown residency** → gather evidence under `Law 11/2025 Art. 21`.
4. **Unknown sector** → obtain contract and verify against 2026 sectoral minimums (Section 4).
5. **Expat employee** → obtain consular/certified coverage certificate (`Decree 51/2017 Art. 4`) before omitting INSS.

## Section 14 -- Filing, Forms & Deadlines

**Filing, Forms & Deadlines**  _([Decree 73/2026](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf); [Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf); [RSM 2025 pp.3–4](https://www.rsm.global/mozambique/sites/default/files/media/2025/Mozambique%20Tax%20Pocket%20Guide%202025%20ENG.pdf))_

| Obligation | Form / Platform | Deadline | Source |
| --- | --- | --- | --- |
| **IRPS PAYE filing & payment** | **Modelo 19 (M/19)** ([eDeclaração](https://edeclaracao.at.gov.mz/)) | By the **20th** of the following month | `Decree 73/2026 Art. 25(3)` |
| **INSS declaration & payment** | SISSMO electronic guide | **20th of ref. month to 10th of following month** | `Decree 51/2017 Arts. 12(2), 14(3)` |
| **Employee Nominal List** | *Lista Nominal* | By **30 April** each year | `RSM 2025 pp.3–4` |
| **Annual PIT return (1st-cat only)** | Modelo 10 | **June** (`Art. 10(1)(a)`), deferred pending form approval (`Art. 4(1)`) | `Law 11/2025 Art. 3`; `Decree 73/2026` |

## Section 15 -- Penalties (late filing / late payment)

**Penalties table**  _([RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf); [Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf); [Decree 73/2026](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf))_

| Item | Detail | Source |
| --- | --- | --- |
| IRPS late/missing return (`M/19` / `Modelo 10`) | **MZN 3,000.00 – MZN 65,000.00** (doubled for legal persons under `Art. 13(4)`) | `RGIT Decree 46/2002 Art. 25` |
| IRPS unremitted withholding | **1× to 2×** the unpaid tax (`50%` min on 30-day voluntary disclosure; `5%/10%` proportional min) | `RGIT Decree 46/2002 Arts. 16–18, 24(1)` |
| IRPS compensatory interest | `12-month MAIBOR + 2 p.p.` (`Decree 51/2018 Art. 20(6)`) → **policy rate (`taxa MIMO` 9.25% at Nov 2026) + 2 p.p.** (from 11 Jan 2027) | `Decree 73/2026 Arts. 20(6), 23`; [Banco de Moçambique](https://www.bancomoc.mz/pt/media/noticias/taxa-mimo-mantida-em-9-25-30-novembro-2026/) |
| INSS late-payment interest | **2% per month or fraction thereof** | `Decree 51/2017 Art. 98(1)` |
| INSS fines | **1–5** min salaries (non-registration/false declarations) or **1–3** min salaries (missing remuneration decl.) × workers | `Decree 51/2017 Art. 94` |
| Retaining 3% employee INSS | Criminal *abuso de confiança* | `Decree 51/2017 Art. 90` |

## Section 16 -- Summary Employer/Employee Burden (2026)

**Summary Employer/Employee Burden**

| Contribution | Employee | Employer | Base / cap |
| --- | --- | --- | --- |
| IRPS (resident) | 0% (≤ 20,249.99) to 32% progressive | (withholding agent) | Gross monthly salary (`Art. 29` — no INSS deduction) |
| IRPS (non-resident) | 20% flat final WHT | (withholding agent) | MZ-source employment income (`Art. 57(2)(b)`) |
| INSS employee share | 3% | — | Regular remuneration, no ceiling (`Decree 51/2017`) |
| INSS employer share | — | 4% | Regular remuneration, no ceiling (`Decree 51/2017`) |
| **INSS total** | **7%** combined (3% employee + 4% employer) | (remitted together) | Regular remuneration, no ceiling |

## Section 17 -- Reference Material

**Reference Material table**  _([BR I Série n.º 248](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf); [AT 100 Questões](https://media.base44.com/files/public/6a10556912996cfabed12a84/d933269e8_CdigodoImpostoSobreoRendimentodePessoasSingularesCIRPS1.pdf); [Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf))_

| Topic | Figure | Source |
| --- | --- | --- |
| IRPS resident annual scale (`Art. 54`) | 10% / 15% / 20% / 25% / 32% (parcelas 0 / 2,100 / 10,500 / 35,700 / 141,540) on excess over `MZN 225,000` (`Art. 56`) | `CIRPS Arts. 54, 56` (`Law 19/2017`) |
| IRPS monthly PAYE floor (`Art. 65-A`) | `20,249.99 MZN/month` (0 dep; 0% below floor) | `Law 11/2025 Art. 65-A` |
| IRPS 1st-category deductions | None (3% INSS is NOT deductible) | `CIRPS Art. 29` (`Law 19/2017`) |
| IRPS non-resident WHT | 20% flat final WHT | `CIRPS Art. 57(2)(b)` |
| INSS rates | 3% employee / 4% employer / 7% total | `Decree 51/2017`; INSS *Taxa Contributiva* |
| M/19 (IRPS PAYE) deadline | 20th of following month | `Decree 73/2026 Art. 25(3)` |
| INSS deadline | 20th of reference month to 10th of following month | `Decree 51/2017 Arts. 12(2), 14(3)` |
| 2026 agriculture min wage | 7,072.00 MZN/month (from 1 Apr 2026) | `2026 MW` (AIM / Club of Mozambique) |
| 2026 private security / microfinance | 8,690.00 / 17,924.17 MZN/month (from 1 Apr 2026) | `Diplomas 40–41/2026` |
| 2026 banking/insurance min wage | 20,361.43 MZN/month (from 1 Apr 2026) | `Diploma 41/2026` |

Primary sources: [AT Portal](https://www.at.gov.mz/) · [BR I Série n.º 248 (AT WebDAV)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf) · [Law 19/2017 CIRPS](https://ocam.org.mz/wp-content/uploads/2024/06/Lei-n-19_2017-de-28-de-Dezembro-IRPS-2-1.pdf) · [Decree 73/2026](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento-do-IRPS-Moore_2026.pdf) · [Decree 51/2017](https://fracessoriasa.co.mz/wp-content/uploads/2021/05/41-Decreto-51-2017-Aprova-o-regulamento-de-seguranca-social-obrigatoria.pdf) · [RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf) · [Wayback INSS Taxa](https://web.archive.org/web/20260721172040/https://www.inss.gov.mz/taxa-contributiva-contribuinte/) · [DLA Piper 2026 IRPS](https://www.dlapiperafrica.com/en/mozambique/insights/2026/Changes-to-the-Personal-Income-Tax-Code) · [Club of Mozambique 2026 MW](https://clubofmozambique.com/news/mozambique-minimum-wages-rise-between-3-and-9-8-across-sectors/).

## Section 18 -- Test Suite

- **Agriculture min-wage earner (2026):** Salary `7,072.00/mo`, resident, 0 dep → IRPS PAYE `0.00`; employee INSS `212.16`; net `6,859.84`; employer cost `7,354.88`.
- **Banking min-wage earner (Apr 2026+):** Salary `20,361.43/mo`, resident, 0 dep → IRPS PAYE `11.14`; employee INSS `610.84`; net `19,739.45`.
- **Mid earner (`30,000.00/mo`, 0 dep):** `Art. 65-A` PAYE `1,362.50`; INSS EE `900.00`; net `27,737.50` (`1,362.50 × 12 = 16,350.00` annual).
- **Higher earner (`60,000.00/mo`, 0 dep):** `Art. 65-A` PAYE `7,225.00`; INSS EE `1,800.00`; net `50,975.00` (`7,225.00 × 12 = 86,700.00` annual).
- **Top-band earner (`150,000.00/mo`, 0 dep):** `Art. 65-A` PAYE `30,055.00`; INSS EE `4,500.00`; net `115,445.00` (`30,055.00 × 12 = 360,660.00` annual).
- **Non-resident flat 20% (`60,000.00/mo`):** WHT `12,000.00`; if INSS applies (`1,800.00` EE), net `46,200.00`.
- **Employer cost (`30,000.00/mo`):** Employer INSS 4% = `1,200.00`; total employer cost = `31,200.00`.
- **Currency refusal:** Salary stated in USD with no MZN conversion → REFUSE.

```oa-check
name: MZ payroll gross-to-net at 30,000 MZN and 60,000 MZN (0 dependents, Art 65-A)
inputs:
  sal_mid: 30000
  paye_mid_base: 200
  paye_mid_floor: 22250
  paye_mid_coef: 15
  sal_high: 60000
  paye_high_base: 1775
  paye_high_floor: 32750
  paye_high_coef: 20
  inss_ee_rate: 3
  inss_er_rate: 4
steps:
  - irps_mid: paye_mid_base + pct(sal_mid - paye_mid_floor, paye_mid_coef)
  - inss_ee_mid: pct(sal_mid, inss_ee_rate)
  - inss_er_mid: pct(sal_mid, inss_er_rate)
  - net_mid: sal_mid - irps_mid - inss_ee_mid
  - employer_cost_mid: sal_mid + inss_er_mid
  - irps_high: paye_high_base + pct(sal_high - paye_high_floor, paye_high_coef)
  - inss_ee_high: pct(sal_high, inss_ee_rate)
  - net_high: sal_high - irps_high - inss_ee_high
expected:
  irps_mid: 1362.50
  inss_ee_mid: 900
  net_mid: 27737.50
  employer_cost_mid: 31200
  irps_high: 7225
  inss_ee_high: 1800
  net_high: 50975
```

```oa-check
name: MZ payroll top bracket 150,000 MZN and 2026 banking minimum 20,361.43 MZN
inputs:
  sal_top: 150000
  paye_top_base: 28375
  paye_top_floor: 144750
  paye_top_coef: 32
  sal_bank: 20361.43
  paye_min_floor: 20250
  paye_min_coef: 10
  inss_ee_rate: 3
steps:
  - irps_top: paye_top_base + pct(sal_top - paye_top_floor, paye_top_coef)
  - inss_ee_top: pct(sal_top, inss_ee_rate)
  - net_top: sal_top - irps_top - inss_ee_top
  - irps_bank: round(pct(sal_bank - paye_min_floor, paye_min_coef), 2)
  - inss_ee_bank: round(pct(sal_bank, inss_ee_rate), 2)
  - net_bank: sal_bank - irps_bank - inss_ee_bank
expected:
  irps_top: 30055
  inss_ee_top: 4500
  net_top: 115445
  irps_bank: 11.14
  inss_ee_bank: 610.84
  net_bank: 19739.45
```

## PROHIBITIONS

- **IRPS withholding obligation** — NEVER skip IRPS withholding for taxable salaried employees — remit `Modelo 19 (M/19)` by the 20th (`Decree 73/2026 Art. 25(3)`).
- **No INSS deduction from IRPS** — NEVER deduct employee 3% INSS from 1st-category employment income (`CIRPS Art. 29` prohibits deductions; `Art. 65-A` applies to gross monthly salary).
- **Art. 56 MZN 225,000 floor** — NEVER omit the MZN 225,000.00 `Art. 56(1)` minimum non-taxable subtraction in annual IRPS reconciliations.
- **INSS contribution base exclusions** — NEVER include meal subsidies in the INSS contribution base (`Decree 51/2017 Art. 11`).
- **No INSS ceiling** — NEVER invent an INSS salary ceiling — `Decree 51/2017` specifies none.
- **Non-resident flat rate** — NEVER apply the resident progressive table to a non-resident (`Art. 57(2)(b)` 20% flat final WHT).
- **Residency test** — NEVER assume the repealed 180-day test for 2026 (`Law 11/2025 Art. 21`).
- **Filing deadlines** — NEVER miss INSS (`20th–10th`) or IRPS `M/19` (`20th`) or *Lista Nominal* (`30 April`).
- **Estimated computations disclaimer** — NEVER present payroll computations as definitive pending local Mozambican practitioner review.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a licensed accountant in Mozambique) before implementation.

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
