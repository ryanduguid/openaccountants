---
name: algeria-payroll
description: Use this skill whenever asked about Algeria payroll processing for employed persons. Trigger on phrases like "Algeria payroll", "IRG Traitements et Salaires", "IRG withholding Algeria", "retenue à la source Algérie", "CNAS deduction", "cotisation sociale Algérie", "G50 declaration", "DAS CNAS", "bordereau CNAS", "salaire net Algérie", "PAYE Algeria", "net salary Algeria", "SNMG", "salaire minimum Algérie", "abattement 40% salaire", "employer social security Algeria", "gross to net Algeria", "barème IRG", or any question about computing employee pay, income-tax withholding, or social-security contributions for Algeria-based employees. This skill covers IRG (income tax) withholding by the employer, CNAS social security (employee 9% + employer 26%), the branch-by-branch contribution breakdown, the 40% salary abattement, the SNMG minimum wage, and filing obligations to the DGI (G50) and CNAS (monthly + annual DAS). ALWAYS read this skill before processing any Algeria payroll.
version: 0.3
jurisdiction: DZ
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - payroll-workflow-base
category: payroll
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Algeria Payroll

## Algeria Payroll Skill v0.3

> **Tier 2 (primary-source verified) — pending local Algerian practitioner sign-off.** Verified against `Loi de Finances 2022` ([JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)), `Loi de Finances 2025` ([JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)), `Loi de Finances 2026` ([JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf)), `Décret présidentiel n° 26-01` ([JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)), `Loi n° 04-17` ([JO N° 72/2004](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf)), [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html), [AAPI](https://aapi.dz/en/regimes-sociaux-en/), [CNAS Télédéclaration](https://teledeclaration.cnas.dz/) and [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires). A licensed Algerian *expert-comptable* / *commissaire aux comptes* must sign off before filing.

## Section 1 -- Quick Reference

**Quick Reference**

| Field | Value |
| --- | --- |
| Country | Algeria (République algérienne démocratique et populaire) |
| Currency | Algerian Dinar (DZD / DA) only — wages paid in Dinars |
| Standard pay frequency | Monthly (most common) |
| Tax year | Calendar year (1 January -- 31 December) |
| Income tax | YES — IRG (Impôt sur le Revenu Global, Traitements et Salaires), progressive 0% / 23% / 27% / 30% / 33% / 35%, employer-withheld monthly (*retenue à la source*, `Art. 104 CIDTA`) |
| Tax authority | DGI (Direction Générale des Impôts — Jibaya'tic / Moussahamatic) |
| Social security authority | CNAS (Caisse Nationale des Assurances Sociales) |
| IRG declaration form | **G50** (*bordereau-avis de versement*, monthly by 20th; **G50 ter** quarterly for IFU/BNC simplified, `Art. 129 CIDTA`) |
| CNAS annual return | **DAS** (*Déclaration Annuelle des Salaires*), due within **30 days after year-end (by 31 January)** at [teledeclaration.cnas.dz](https://teledeclaration.cnas.dz/) (`Art. 14 Loi n° 83-14`; [AAPI](https://aapi.dz/en/regimes-sociaux-en/)) |
| Key legislation | `CIDTA` (Arts. 66–75, 104, 129, 134-2, 194-8, 196 bis–sexies); `LF 2022` (`Loi n° 21-16`); `LF 2025` (`Loi n° 24-08`); `LF 2026` (`Loi n° 25-17`); `Décret présidentiel n° 26-01`; `Loi n° 83-11` & `Loi n° 83-14` (mod. `Loi n° 04-17`) |
| Filing portals | DGI (G50 / G29); CNAS télédéclaration (`https://teledeclaration.cnas.dz/`) |
| Validated by | Pending -- requires sign-off by a licensed Algerian expert-comptable |
| Skill version | 0.3 |

## Section 2 -- Income Tax Withholding (IRG — Traitements et Salaires)

Algeria **does** levy personal income tax on salaries. The employer is the **withholding agent**: it deducts IRG monthly from payroll (*retenue à la source*, `Art. 129 CIDTA`) and remits it on the **G50** declaration (or quarterly **G50 ter** for IFU/BNC simplified employers). The progressive scale was enacted by `Art. 31 LF 2022` (`Art. 104-I CIDTA`, [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)) and remains unchanged for 2025 and 2026.

### IRG Progressive Scale — annual taxable salary income (DZD)

**IRG Progressive Scale — annual taxable salary income (DZD)**  _(`Art. 104-I CIDTA`, `Art. 31 LF 2022` — [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

| Annual taxable income (DZD) | Marginal rate | Cumulative tax at top of band (DZD) |
| --- | --- | --- |
| 0 – 240,000 | **0% (exonéré)** | 0.00 |
| 240,001 – 480,000 | **23%** | 55,200.00 |
| 480,001 – 960,000 | **27%** | 184,800.00 |
| 960,001 – 1,920,000 | **30%** | 472,800.00 |
| 1,920,001 – 3,840,000 | **33%** | 1,106,400.00 |
| Above 3,840,000 | **35%** | — |

**Subtract-method constants**  _(IRG = (annual taxable income × rate) − subtract)_

| Band | Rate | Subtract (DZD) |
| --- | --- | --- |
| 240,001 – 480,000 | 23% | 55,200.00 |
| 480,001 – 960,000 | 27% | 74,400.00 |
| 960,001 – 1,920,000 | 30% | 103,200.00 |
| 1,920,001 – 3,840,000 | 33% | 160,800.00 |
| 3,840,001+ | 35% | 237,600.00 |

*Continuity check:* at 480,000 → 0.23 × 480,000 − 55,200 = **55,200.00**; at 960,000 → 0.27 × 960,000 − 74,400 = **184,800.00**; at 1,920,000 → 0.30 × 1,920,000 − 103,200 = **472,800.00**; at 3,840,000 → 0.33 × 3,840,000 − 160,800 = **1,106,400.00**. All bands tie out.

### Monthly full exemption and `2ème abattement` smoothing

- **IRG monthly full exemption** — Taxable salaries (`salaire imposable`, after 9% CNAS deduction) not exceeding **30,000 DA/month** are fully exempt from IRG (`Art. 104-II.3.a` & `Arts. 5, 68 CIDTA`, [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)).
- **No spouse/dependent IRG reduction** — No spouse or dependent IRG reduction exists under `Art. 104 CIDTA`; only statutory family allowances (*allocations familiales*, *salaire unique*, *allocation maternité*) are exempt from the base under `Art. 68 CIDTA` ([Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)).

### 40% salary abattement (applied to calculated tax)

- **40% abattement (`Art. 104-II.3.a CIDTA`)** — Salaries, pensions and life annuities receive a **40% proportional reduction on the calculated tax (`impôt global`)** (NOT on the taxable salary base). It is floored at **12,000 DA/year (1,000 DA/month)** and capped at **18,000 DA/year (1,500 DA/month)** ([JO N° 100/2021 Art. 31](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)).
- **Smoothing (`2ème abattement`)** — For monthly taxable salary (`salaire imposable`) **above 30,000 DA and below 35,000 DA**, apply a second reduction after the 40% abattement: `IRG = IRG_after_1st_abattement × (137 / 51) − (27,925 / 8)`. For disabled workers (motor, mental, blind, deaf-mute) and general-regime pensioners with taxable income **above 30,000 DA and below 42,500 DA**, apply (non-cumulatively): `IRG = IRG_after_1st_abattement × (93 / 61) − (81,213 / 41)`.

### IRG — exact order of operations

- **IRG calculation order (`Arts. 73 & 104-II.3.a CIDTA`)** — 1. Start from monthly taxable gross salary (excluding exempt `Art. 68` allowances such as family allowances, travel/mission reimbursements and geographic-zone allowances). 2. Subtract employee CNAS (`9%`, plus `0.375%` CACOBATPH if construction) → **monthly IRG taxable base (`salaire imposable`)**. 3. If `salaire imposable ≤ 30,000 DA`, **IRG = 0** (total exemption). 4. Annualise (`salaire imposable × 12`), apply the progressive scale (`subtract-method`), divide by 12 → **gross monthly scale IRG (`impôt global`)**. 5. Subtract the **40% abattement** (`clamp(0.40 × gross_monthly_scale_IRG, 1,000, 1,500)`) **from the calculated scale tax** → `IRG after 1st abattement`. 6. If `30,000 < salaire imposable < 35,000 DA` (or `< 42,500 DA` for disabled/pensioners), apply the `2ème abattement` smoothing formula.  _([JO N° 100/2021 Art. 31](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_
- **Non-monthly bonuses & occasional intellectual income (`Art. 104-II.3.b–c CIDTA`)** — Non-monthly bonuses, performance primes, *gratifications* and back-pay (*rappels*) are treated as a separate monthly payment and taxed at **10%** withholding. Occasional teaching/research/invigilation by salaried staff is taxed at **10% libératoire**; other occasional intellectual activities at **15% libératoire**.

## Section 3 -- Social Security -- CNAS (Employee + Employer)

CNAS social security runs across five branches. The total statutory rate is 35% of gross salary = employer 26% + employee 9% (secondary summary, Other taxes; Rivermate). Contributions are levied on gross salary with no upper ceiling (uncapped) for the general salaried regime; the effective floor is the SNMG minimum wage — contributions cannot be based on less than the SNMG (secondary summary; Rivermate; CLEISS).

### Operative payroll figures

**Operative payroll figures**  _(secondary summary; Rivermate (rivermate.com/guides/algeria/taxes))_

| Side | Rate | Base |
| --- | --- | --- |
| Employee CNAS | **9%** | Gross salary (uncapped; floor = SNMG) |
| Employer CNAS | **26%** | Gross salary (uncapped; floor = SNMG) |
| **Total** | **35%** | — |

### Branch-by-branch breakdown (CLEISS Dec 2026, effective 1 January 2026)

**Branch-by-branch breakdown**  _(CLEISS — official French inter-scheme liaison body: https://www.cleiss.fr/docs/cotisations/algerie.html ; [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/))_

| Branch | Employer | Employee | Other funds | Total |
| --- | --- | --- | --- | --- |
| Assurances sociales (sickness, maternity, disability, death) | 11.5% | 1.5% | — | 13.0% |
| Accidents du travail / maladies professionnelles | 1.25% | — | — | 1.25% |
| Retraite (pension) | 11.0% | 6.75% | 0.5% (FNPOS social-housing) | 18.25% |
| Retraite anticipée (early retirement) | 0.25% | 0.25% | — | 0.5% |
| Assurance chômage (unemployment) | 1.0% | 0.5% | — | 1.5% |
| **TOTALS** | **25.0%** | **9.0%** | **0.5%** | **34.5%** |

*Column check:* employer 11.5 + 1.25 + 11.0 + 0.25 + 1.0 = **25.0%**; employee 1.5 + 0 + 6.75 + 0.25 + 0.5 = **9.0%**; other = **0.5%**; grand total = **34.5%**.

- **Reconciliation note** — CLEISS itemises the employer side as 25% + 0.5% FNPOS social-housing levy = 25.5%; adding 0.5% for œuvres sociales (social works) brings the headline employer figure to the commonly cited 26%. The Big-4 / payroll summaries (secondary summary, Rivermate) state the headline as a flat employer 26% / employee 9% / total 35%. Both describe the same regime; the 35% headline includes the social-works and housing-fund components that CLEISS lists separately. Use 26% employer / 9% employee / 35% total as the operative payroll figures, with the CLEISS table as the branch detail.  _(CLEISS; secondary summary; Rivermate)_

### Sector add-on (construction)

- **CACOBATPH construction add-on** — Construction / public works / hydraulics pay an extra 0.375% each (employer and employee) via CACOBATPH (sector leave / bad-weather fund). Apply only for those sectors.  _(CLEISS)_

## Section 4 -- Minimum Wage — SNMG (Salaire National Minimum Garanti)

**SNMG by year**  _([Décret présidentiel n° 26-01, JO N° 01/2026 p. 8](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf); [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html); [Radio Algérienne](https://news.radioalgerie.dz/en/node/75102))_

| Year | SNMG (DZD/month) | Status | Source |
| --- | --- | --- | --- |
| 2025 | **20,000** | Historical (through 31 Dec 2025) | `Décret présidentiel n° 21-137` |
| 2026 | **24,000** (`138.46 DA/hr`, 40h/wk) | In effect from **1 January 2026** | `Décret présidentiel n° 26-01` ([JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html) |

The SNMG is a single national figure applying to public and private sectors. It is the floor for CNAS contributions (contributions cannot be based on less than the SNMG).

> Context only (not a payroll deduction): the unemployment allowance (*allocation chômage*) was raised to **18,000 DA** alongside the 2026 SNMG hike (Algeria Invest).

## Section 5 -- Conservative Defaults

**Conservative Defaults**

| Unknown | Conservative default | Why |
| --- | --- | --- |
| Tax year | Default to **2026** (FL 2022 IRG scale still current; 2026 SNMG = 24,000 DA) | Skill tax_year is 2026; `LF 2026` made no change to salary scale |
| Sector (construction add-on) | Assume **no** CACOBATPH 0.375% add-on unless told construction | Avoids over-stating; flag if sector unknown |
| Whether `salaire imposable` ≤ 30,000 DA | Apply the **full IRG exemption** at/below 30,000 DA taxable base | Statutory exemption (`Art. 104-II.3.a CIDTA`) |
| Abattement amount | Apply **40% on calculated IRG**, floored 1,000 / capped 1,500 DA/month | Statutory bounds (`Art. 104-II.3.a CIDTA`) |
| CNAS base below SNMG | Floor the contribution base at the **SNMG** (24,000 DA for 2026 / 20,000 DA for 2025) | Contributions cannot be below SNMG |
| CNAS ceiling | **None** — compute on full gross (uncapped) | General salaried regime is uncapped |
| Currency | Algerian Dinar (DZD) | Wages are paid in Dinars |
| Headline CNAS split | **26% employer / 9% employee / 35% total** | Operative figure per the secondary summary/Rivermate |

When an input is missing or ambiguous, apply the conservative assumption (the one that does NOT understate withholding/contributions) and FLAG it for the reviewer.

## Section 6 -- Required Inputs and Refusal Catalogue

### Required inputs before computing payroll

- **Required inputs** — 1. Monthly gross salary in DZD (and whether it is the ordinary/fixed base). 2. Tax/fiscal year (defaults to 2026; FL 2022 IRG scale remains current). 3. Sector (to decide the CACOBATPH 0.375% construction add-on). 4. Whether the salary is at or below the SNMG floor (24,000 DA for 2026 / 20,000 DA for 2025). 5. Any non-ordinary pay components (non-monthly bonuses/primes taxed at 10%, or exempt `Art. 68` allowances).

### Refusal catalogue — DO NOT compute, refuse and request input

**Refusal catalogue**

| Situation | Action |
| --- | --- |
| No gross salary provided | REFUSE — request monthly salary in DZD |
| Salary stated in EUR/USD with no DZD conversion and no rate | REFUSE — request DZD figure |
| Request to omit IRG withholding or CNAS to "save money" | REFUSE — these are statutory; escalate to accountant |
| Salary below the SNMG offered as the contribution base | REFUSE — base cannot fall below the SNMG |
| Request to ignore the 30,000 DA monthly IRG exemption | REFUSE — statutory exemption; flag |
| Self-employed / non-salarié income mixed in | REFUSE payroll path — non-salariés have a separate CNAS band and IRG treatment |
| Definitive "this is your exact tax" assertion requested | REFUSE — outputs are estimates pending accountant sign-off |

## Section 7 -- Transaction / Payment Pattern Library (deterministic)

Classify bank-statement lines deterministically. Match case-insensitively; longest / most-specific pattern wins.

### Salary credits (money arriving in an employee account)

**Salary credits**

| Pattern (regex-ish, case-insensitive) | Classification |
| --- | --- |
| `SALAIRE`, `VIR.* SALAIRE`, `PAIE`, `VIREMENT SALAIRE` | Net salary payment |
| `ACOMPTE`, `AVANCE SUR SALAIRE` | Salary advance (not net pay; clears against salary) |
| `PRIME`, `INDEMNITE`, `IFSP`, `IEP` | Allowance / bonus component |
| `RAPPEL`, `RAPPEL SALAIRE` | Back-pay / arrears |
| `REMBOURSEMENT CNAS`, `IJ CNAS` | CNAS reimbursement / daily indemnity — not ordinary salary |

### Employer debits (money leaving the employer account)

**Employer debits**

| Pattern | Classification |
| --- | --- |
| `IRG`, `G50`, `RETENUE SOURCE`, `VERSEMENT IRG` | IRG withholding remitted to DGI (liability settlement) |
| `CNAS`, `COTISATION CNAS`, `SECURITE SOCIALE` | CNAS contribution (employer + employee portions) |
| `CACOBATPH` | Construction sector leave / bad-weather fund (0.375% each) |
| `DAS`, `DECLARATION ANNUELLE` | Annual salary declaration filing (CNAS) |
| `VIREMENT PAIE`, `SALAIRES`, `NOMINATIVE PAIE` | Net wages disbursed to employees |

## Section 8 -- Worked Examples

> All figures use the FL 2022 (`2025–2026` current) IRG scale (`Art. 104 CIDTA`), CNAS employee 9%, and the 40% abattement **on calculated tax** (min 1,000 / max 1,500 DA/month), plus the `2ème abattement` when `30,000 < taxable base < 35,000 DA`. Taxable base ≤ 30,000 DA/month is IRG-exempt (`IRG = 0`). Amounts rounded to the cent. Construction add-on excluded (general sector).

### Example 1 — At the 2026 SNMG, fully IRG-exempt

**Inputs:** Gross 24,000 DA/month (the 2026 SNMG).

- Employee CNAS 9% = 0.09 × 24,000 = **2,160.00**.
- Taxable base after CNAS = 24,000 − 2,160 = **21,840.00**.
- Taxable base ≤ 30,000 DA → **IRG = 0.00** (full monthly exemption).
- **Net pay** = 24,000 − 2,160 − 0 = **21,840.00 DA**.

*Bank line example:* `VIR SALAIRE — MARS` credit **21,840.00 DA**.

### Example 2 — Gross 30,000 DA (fully IRG-exempt)

**Inputs:** Gross 30,000 DA/month.

- Employee CNAS 9% = 0.09 × 30,000 = **2,700.00**.
- Taxable base after CNAS = 30,000 − 2,700 = **27,300.00**.
- Taxable base = 27,300 DA ≤ 30,000 → **IRG = 0.00** (exemption applies whenever taxable base ≤ 30,000 DA).
  *(Note: without the exemption, annualised base 27,300 × 12 = 327,600 would yield scale IRG 20,148/yr = 1,679.00/mo, minus 1,000.00 floor abattement = 679.00/mo; the Art. 104-II.3.a exemption zeroes it.)*
- **Net pay** = 30,000 − 2,700 − 0 = **27,300.00 DA**.

### Example 3 — Mid earner, 27% band (40% abattement applied to tax)

**Inputs:** Gross 45,000 DA/month.

- Employee CNAS 9% = 0.09 × 45,000 = **4,050.00**.
- Monthly IRG taxable base = 45,000 − 4,050 = **40,950.00**.
- Annualised taxable base = 40,950 × 12 = **491,400.00** (in the 27% band: 480,001–960,000).
- Scale IRG annual = 0.27 × 491,400 − 74,400 = 132,678.00 − 74,400 = **58,278.00**.
- Scale IRG monthly = 58,278.00 ÷ 12 = **4,856.50**.
- 40% abattement on tax = min(0.40 × 4,856.50 = 1,942.60, 1,500) = **1,500.00** (capped).
- IRG monthly = 4,856.50 − 1,500.00 = **3,356.50**.
- **Net pay** = 45,000 − 4,050 − 3,356.50 = **37,593.50 DA**.

### Example 4 — Higher earner, 27% band

**Inputs:** Gross 80,000 DA/month.

- Employee CNAS 9% = 0.09 × 80,000 = **7,200.00**.
- Monthly IRG taxable base = 80,000 − 7,200 = **72,800.00**.
- Annualised taxable base = 72,800 × 12 = **873,600.00** (in the 27% band: 480,001–960,000).
- Scale IRG annual = 0.27 × 873,600 − 74,400 = 235,872.00 − 74,400 = **161,472.00**.
- Scale IRG monthly = 161,472.00 ÷ 12 = **13,456.00**.
- 40% abattement on tax = min(0.40 × 13,456.00, 1,500) = **1,500.00** (capped).
- IRG monthly = 13,456.00 − 1,500.00 = **11,956.00**.
- **Net pay** = 80,000 − 7,200 − 11,956.00 = **60,844.00 DA**.

### Example 5 — Top-band earner (35% marginal)

**Inputs:** Gross 400,000 DA/month.

- Employee CNAS 9% = 0.09 × 400,000 = **36,000.00**.
- Monthly IRG taxable base = 400,000 − 36,000 = **364,000.00**.
- Annualised taxable base = 364,000 × 12 = **4,368,000.00** (above 3,840,000 → 35% band).
- Scale IRG annual = 0.35 × 4,368,000 − 237,600 = 1,528,800.00 − 237,600 = **1,291,200.00**.
- Scale IRG monthly = 1,291,200.00 ÷ 12 = **107,600.00**.
- 40% abattement on tax = min(0.40 × 107,600.00, 1,500) = **1,500.00** (capped).
- IRG monthly = 107,600.00 − 1,500.00 = **106,100.00**.
- **Net pay** = 400,000 − 36,000 − 106,100.00 = **257,900.00 DA**.

### Example 6 — Employer total cost of an 80,000 DA/month earner

**Employer total cost table**

| Employer cost item | Computation | Amount (DZD) |
| --- | --- | --- |
| Gross salary | — | 80,000.00 |
| Employer CNAS 26% | 0.26 × 80,000 | 20,800.00 |
| **Total employer cost** | sum | **100,800.00** |

Building on Example 4 (gross 80,000 DA/month, general sector):

*Check:* 80,000 + 20,800 = **100,800.00**. Employer-on-top burden = 20,800 = 26% of gross. (Construction add-on would add 0.375% × 80,000 = 300.00 DA on top — excluded here.)

### Example 7 — Smoothing band (`2ème abattement`, taxable base 30,001–34,999 DA)

**Inputs:** Gross 35,000 DA/month (general employee).

- Employee CNAS 9% = 0.09 × 35,000 = **3,150.00**.
- Monthly IRG taxable base = 35,000 − 3,150 = **31,850.00** (`30,000 < 31,850 < 35,000`).
- Annualised taxable base = 31,850 × 12 = **382,200.00** (23% band).
- Scale IRG annual = 0.23 × 382,200 − 55,200 = 87,906.00 − 55,200 = **32,706.00**.
- Scale IRG monthly = 32,706.00 ÷ 12 = **2,725.50**.
- 1st abattement (40%) = 0.40 × 2,725.50 = **1,090.20** (between 1,000 and 1,500).
- IRG after 1st abattement = 2,725.50 − 1,090.20 = **1,635.30**.
- `2ème abattement` (`Art. 104-II.3.a CIDTA`): 1,635.30 × (137 / 51) − (27,925 / 8) = 4,392.86 − 3,490.625 = **902.24 DA**.
- **Net pay** = 35,000 − 3,150 − 902.24 = **30,947.76 DA**.

## Section 9 -- Tier 1 Rules (hard, non-negotiable)

- **Tier 1 Rules** — 1. IRG is employer-withheld monthly (*retenue à la source*, `Art. 129 CIDTA`) and remitted to the DGI on the G50 (or quarterly G50 ter for IFU/BNC simplified); never skip it for salaried staff. 2. Apply the exact IRG order (`Art. 104-II.3.a CIDTA`): gross → minus 9% CNAS → if taxable base ≤ 30,000 DA/month then IRG = 0 → otherwise annualise → apply progressive scale (`subtract-method`) → ÷ 12 → subtract 40% abattement (`1,000–1,500 DA/month`) **from the calculated tax** → apply `2ème abattement` if `30,000 < taxable base < 35,000 DA/month` (or `< 42,500 DA/month` for disabled/pensioners). 3. No spouse/dependent IRG reduction exists under `Art. 104 CIDTA`; only `Art. 68` family allowances are exempt. 4. CNAS is employee 9% + employer 26% headline (25% + 0.5% FNPOS + 0.5% œuvres sociales) = 35% headline total, on uncapped gross, floored at the SNMG ([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)). 5. The CNAS contribution base can never fall below the SNMG (`24,000 DA` for 2026 per `Décret présidentiel n° 26-01`; `20,000 DA` for 2025). 6. Construction / public-works / hydraulics employers add CACOBATPH `0.375%` each (employer and employee). 7. Wages are paid in Algerian Dinars. 8. Remit G50 by the 20th of the following month; CNAS DAC within **30 days** (monthly `≥ 10` staff / quarterly `< 10` staff); DAS within 30 days after year-end (**by 31 January**); G29 by **30 April** (with employee NIN & e-filing); semestrial **1% + 1%** training and apprenticeship taxes by **20th of month following each semester** (`Arts. 18–21 LF 2026`). 9. Every output is an estimate pending licensed-accountant sign-off.  _([JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf); [JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html); [AAPI](https://aapi.dz/en/regimes-sociaux-en/))_

## Section 10 -- Tier 2 Catalogue (reviewer judgement required)

**Tier 2 Catalogue**

| Question | Why it needs a reviewer |
| --- | --- |
| CACOBATPH applicability for a given employer | Sector-specific (construction, public works, hydraulics) |
| Treatment of specific primes / indemnités (`Art. 68` vs `Art. 104-II.3.b` 10% non-monthly) | Component-specific payroll classification |
| Disabled / pensioner `2ème abattement` eligibility (`30,000 < base < 42,500`) | Requires medical/pension status documentation |
| Headline 26% vs CLEISS 25% + 0.5% FNPOS employer presentation | Social-works (`0.5%`) component shown separately by CLEISS |
| IT-equipped tax-office coverage for mandatory G29 e-filing (`Art. 8 LF 2026`) | Depends on local DGI tax office (`CDI`/`DGE`/`CPI`) deployment |

## Section 11 -- Excel Working Paper Template

**Excel Working Paper Template**

| Col | Header | Formula / source |
| --- | --- | --- |
| A | Employee name | input |
| B | Gross monthly salary (DZD) | input |
| C | Employee CNAS 9% | `=B*0.09` |
| D | Monthly IRG taxable base | `=B-C` |
| E | Annualised IRG base | `=D*12` |
| F | Annual scale IRG | nested IF on E using subtract constants (55,200 / 74,400 / 103,200 / 160,800 / 237,600) |
| G | Monthly scale IRG (pre-abattement) | `=F/12` |
| H | 1st Abattement (40% of scale IRG, 1,000–1,500) | `=IF(D<=30000, 0, MIN(MAX(G*0.40,1000),1500))` |
| I | Monthly IRG after 1st abattement | `=MAX(0, G-H)` |
| J | Monthly IRG final (with `≤30k` exemption & `2ème abattement`) | `=IF(D<=30000, 0, IF(D<35000, MAX(0, I*(137/51)-(27925/8)), I))` |
| K | Net pay | `=B-C-J` |
| L | Employer CNAS 26% | `=B*0.26` |
| M | CACOBATPH (construction only) | `=IF(construction, B*0.375%*2, 0)` |
| N | Total employer cost | `=B+L+IF(construction, B*0.375%, 0)` |

- **IRG formula for column F** — `=IF(E<=240000,0, IF(E<=480000, E*0.23-55200, IF(E<=960000, E*0.27-74400, IF(E<=1920000, E*0.30-103200, IF(E<=3840000, E*0.33-160800, E*0.35-237600)))))` *(Note: for disabled workers and pensioners with `30,000 < D < 42,500`, substitute `I*(93/61)-(81213/41)` in column J.)*  _(Section 11 formulas)_

Suggested layout (one row per employee per month):

## Section 12 -- Bank Statement / Terminology Reading Guide

**Terminology Reading Guide**

| French / Arabic-transliterated term | English / meaning |
| --- | --- |
| Salaire / Paie | Salary / payroll run |
| IRG (Impôt sur le Revenu Global) | Personal income tax |
| Traitements et Salaires | Wages and salaries (the salary category of IRG) |
| Retenue à la source | Withholding at source |
| Abattement | Deduction / allowance (here, the 40% proportional tax reduction on calculated IRG (impôt global)) |
| CNAS | National Social Insurance Fund |
| Cotisation | Contribution (social security) |
| G50 (bordereau) | Monthly tax/contribution declaration slip |
| DAS (Déclaration Annuelle des Salaires) | Annual salary declaration (CNAS) |
| SNMG | Guaranteed national minimum wage |
| Prime / Indemnité | Bonus / allowance |
| Acompte / Avance | Advance on salary |
| CACOBATPH | Construction-sector leave / bad-weather fund |
| FNPOS | Social-housing fund (0.5% pension-branch component) |
| Allocation chômage | Unemployment allowance |
| DGI | Directorate-General of Taxes |

## Section 13 -- Onboarding Fallback

- **Onboarding fallback steps** — If the engagement lacks key data: 1. No prior payroll register (*livre de paie*) available → request the last 3 months of payslips, G50 declarations, and CNAS bordereaux to back-solve the rates actually applied. 2. Unknown sector → default CACOBATPH off, FLAG; confirm before the first remittance. 3. Salary near the SNMG → confirm the contribution base is floored at the SNMG (`24,000 DA` for 2026 / `20,000 DA` for 2025), never below. 4. Year ambiguity → default to 2026 (FL 2022 IRG scale remains current; 2026 SNMG is 24,000 DA). 5. Mixed self-employed income → route *non-salarié* income to CASNOS (`288,000–5,760,000 DZD/year` for 2026; `240,000–4,800,000` for 2025, [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html); [CASNOS](https://www.casnos.dz/)).

## Section 14 -- Filing, Forms & Deadlines

**Filing, Forms & Deadlines**  _([Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires); [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/); [CNAS Télédéclaration](https://teledeclaration.cnas.dz/); [JO N° 88/2025 Arts. 8, 18–21](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf))_

| Item | Detail | Source |
| --- | --- | --- |
| Tax year | Calendar year ending 31 Dec | `CIDTA` |
| IRG withholding | Withheld monthly; declared/paid on **G50** by the **20th of the following month** (quarterly on **G50 ter** for IFU and BNC simplified taxpayers, `Art. 129 CIDTA`) | `Art. 129 CIDTA` |
| CNAS DAC (contribution declaration/payment) | Employer withholds 9% and remits 35% headline **within 30 days** after month-end (`≥ 10` employees) or quarter-end (`< 10` employees) | [AAPI](https://aapi.dz/en/regimes-sociaux-en/); `Loi n° 83-14` |
| CNAS annual return (**DAS**) | *Déclaration Annuelle des Salaires*, due within **30 days after year-end (by 31 January)** at `https://teledeclaration.cnas.dz/` | `Art. 14 Loi n° 83-14`; [AAPI](https://aapi.dz/en/regimes-sociaux-en/) |
| Annual IRG salary recap (**G29**) | *Série G n° 29*, due **30 April** (`Art. 75-3 CIDTA`; FY2025 extended to 30 June 2026 per [EY Alert 2026-0907](https://taxnews.ey.com/news/2026-0907-algeria-extends-filing-deadline-for-2025-annual-income-tax-and-transfer-pricing-declarations)). From 2026, requires employee **NIN** and mandatory `télédéclaration` at IT-equipped offices (`Art. 8 LF 2026`) | `Art. 75-3 CIDTA`; `Art. 8 LF 2026` |
| Training & apprenticeship taxes (`Arts. 18–21 LF 2026`) | **1% training + 1% apprenticeship** of semestrial gross payroll (net of eligible spend), declared/paid **20th of month following each semester** (even if nil) | `Arts. 196 bis–sexies CIDTA` |

## Section 15 -- Registration

- **Registration requirements** — Employers must submit an **Activity Declaration** to CNAS within **10 days** of hiring the first employee (`Art. 6 Loi n° 83-14`) and file an **Employee Affiliation** within **10 days** of hiring each worker (`Art. 10 Loi n° 83-14`), using `https://teledeclaration.cnas.dz/` ([AAPI](https://aapi.dz/en/regimes-sociaux-en/)). Tax registration (`NIF` — *numéro d'identification fiscale*) and declaration of existence (`G8`, within 30 days under `Art. 183 CIDTA`) with the DGI are required for G50/G29 filings.

## Section 16 -- Penalties (late filing / late payment)

**Penalties**  _([JO N° 72/2004](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf); [JO N° 84/2024 Art. 16](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf); [AAPI](https://aapi.dz/en/regimes-sociaux-en/); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

| Item | Detail | Source |
| --- | --- | --- |
| CNAS — late payment of contributions | **5% initial surcharge + 1% per month** of delay | `Art. 24 Loi n° 83-14` |
| CNAS — late DAS declaration | **15% of contributions due + 5% per month** of delay (+ **1,000 DA** per omitted or inaccurate worker) | `Arts. 16 & 16 bis Loi n° 83-14` (`Loi n° 04-17`) |
| CNAS — failure to declare activity / affiliate workers | **5,000 DA + 20% per month** for activity declaration; **1,000 DA** per unaffiliated worker (`Art. 13`, plus judicial fines `10,000–20,000 DA` / prison under `Art. 41`) | `Arts. 7, 13 & 41 Loi n° 83-14` (`Loi n° 04-17`) |
| IRG (G50 / G50 ter) — late filing or payment | **10%** surcharge, raised to **25%** after registered *mise en demeure* with 1-month grace | `Art. 134-2 CIDTA` |
| G29 annual salary recap — late filing | **5% of annual payroll** | `Art. 194-8 CIDTA` (`Art. 16 LF 2025`) |

## Section 17 -- Summary Employer/Employee Burden (general sector)

**Summary Employer/Employee Burden**

| Contribution | Employee | Employer | Base/cap |
| --- | --- | --- | --- |
| IRG | 0% / 23% / 27% / 30% / 33% / 35% progressive | (withholding agent) | annual taxable base; ≤30,000 DA/mo exempt |
| CNAS (all branches) | 9% | 26% | uncapped gross; floor = SNMG |
| CACOBATPH (construction only) | 0.375% | 0.375% | gross (construction sector) |

*Check:* CNAS employee 9% + employer 26% = **35% total** (operative figures, the secondary summary/Rivermate); CLEISS branch detail sums to 25% employer + 9% employee + 0.5% other = 34.5% (same regime, social-works component shown separately).

## Section 18 -- Reference Material

**Reference Material**  _([JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf); [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf); [JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf); [JO N° 72/2004](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf); [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html); [AAPI](https://aapi.dz/en/regimes-sociaux-en/); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

| Topic | Figure | Source |
| --- | --- | --- |
| IRG scale (current) | 0% / 23% / 27% / 30% / 33% / 35% | `Art. 104-I CIDTA`, `Art. 31 LF 2022` |
| IRG exempt threshold (annual / monthly) | 240,000 DZD/yr scale; ≤ 30,000 DA/month taxable salary | `Art. 104-II.3.a CIDTA` |
| Salary abattement | 40% **on calculated tax**, floor 12,000 / cap 18,000 DZD/year (1,000–1,500 DA/mo) | `Art. 104-II.3.a CIDTA` |
| `2ème abattement` smoothing | `IRG×(137/51)−(27,925/8)` (`30k<base<35k`); `IRG×(93/61)−(81,213/41)` (`<42.5k` disabled/ret.) | `Art. 104-II.3.a CIDTA` |
| CNAS split | 9% employee / 26% employer headline / 35% total | `AAPI`; `CLEISS Dec 2026` |
| CNAS branch detail | 25% er + 9% ee + 0.5% FNPOS = 34.5% (+0.5% œuvres sociales) | [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html) |
| CACOBATPH (construction) | 0.375% each | [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html) |
| SNMG 2025 / 2026 | 20,000 / 24,000 DZD/month (`138.46 DA/hr`) | `Décret présidentiel n° 26-01` |
| G50 / G50 ter / G29 deadlines | 20th of following month (or quarter); G29 30 April (NIN + e-filing) | `Arts. 75-3, 129 CIDTA`; `Art. 8 LF 2026` |
| CNAS DAC / DAS deadlines | DAC within 30 days (monthly ≥10 / quarterly <10); DAS by 31 January | `Loi n° 83-14`; [AAPI](https://aapi.dz/en/regimes-sociaux-en/); [CNAS portal](https://teledeclaration.cnas.dz/) |
| CNAS & G50 penalties | CNAS late payment 5% + 1%/mo; DAS 15% + 5%/mo; G50 10%/25%; G29 5% payroll | `Arts. 16, 24 Loi n° 83-14`; `Arts. 134-2, 194-8 CIDTA` |

Key authorities: DGI (`mfdgi.gov.dz`, archived IRG page via Wayback), JORADP (`joradp.dz`), AAPI (`aapi.dz`), CNAS (`teledeclaration.cnas.dz`), CLEISS (`cleiss.fr`).

## Section 19 -- Test Suite

Each test recomputes end-to-end. Expected values use the FL 2022 (`2025–2026` current) scale (`Art. 104 CIDTA`), CNAS employee 9%, and the 40% abattement **on calculated tax** (1,000–1,500 DA/month) plus `2ème abattement`.

- **Test 1: 2026 SNMG, exempt** — Gross 24,000 DA/mo. Employee CNAS = 2,160.00; taxable base = 21,840.00 ≤ 30,000 ⇒ IRG = 0.00; net = 21,840.00.  _(Section 19 -- Test Suite)_
- **Test 2: Gross 30,000 DA, exempt** — Gross 30,000 DA/mo. Employee CNAS = 2,700.00; taxable base = 27,300.00 ≤ 30,000 ⇒ IRG = 0.00; net = 27,300.00.  _(Section 19 -- Test Suite)_
- **Test 3: 27% band (gross 45,000)** — Gross 45,000 DA/mo. Taxable base = 40,950.00; annual base = 491,400.00; scale IRG annual = 58,278.00; scale IRG monthly = 4,856.50; 40% abattement capped at 1,500.00; IRG monthly = 3,356.50; net = 37,593.50.  _(Section 19 -- Test Suite)_
- **Test 4: 27% band (gross 80,000)** — Gross 80,000 DA/mo. Taxable base = 72,800.00; annual base = 873,600.00; scale IRG annual = 161,472.00; scale IRG monthly = 13,456.00; 40% abattement = 1,500.00; IRG monthly = 11,956.00; net = 60,844.00.  _(Section 19 -- Test Suite)_
- **Test 5: 35% band (gross 400,000)** — Gross 400,000 DA/mo. Taxable base = 364,000.00; annual base = 4,368,000.00; scale IRG annual = 1,291,200.00; scale IRG monthly = 107,600.00; 40% abattement = 1,500.00; IRG monthly = 106,100.00; net = 257,900.00.  _(Section 19 -- Test Suite)_
- **Test 6: Employer cost** — Gross 80,000 DA/mo, general sector. Employer CNAS 26% = 20,800.00; total employer cost = 100,800.00.  _(Section 19 -- Test Suite)_
- **Test 7: Bracket continuity** — Annual base 480,000 → scale IRG 55,200.00; 960,000 → 184,800.00; 1,920,000 → 472,800.00; 3,840,000 → 1,106,400.00 (subtract constants tie out).  _(Section 19 -- Test Suite)_
- **Test 8: Branch totals** — CLEISS employer column = 25.0%, employee column = 9.0%, other = 0.5% FNPOS, grand total = 34.5%.  _(Section 19 -- Test Suite)_
- **Test 9: SNMG floor** — Contribution base for a 15,000 DA/mo nominal wage is floored at the 2026 SNMG (24,000 DA/mo; 20,000 DA for 2025) → REFUSE a base below SNMG and flag.  _(Section 19 -- Test Suite)_
- **Test 10: Smoothing (`2ème abattement`)** — Gross 35,000 DA/mo. Taxable base = 31,850.00 (`30,000 < base < 35,000`); scale IRG monthly = 2,725.50; 1st abattement = 1,090.20; after 1st abattement = 1,635.30; `2ème abattement` = 1,635.30 × (137/51) − (27,925/8) = 902.24; net = 30,947.76.  _(Section 19 -- Test Suite)_

```oa-check
name: DZ payroll IRG at 80,000 DA/month (27% band, 40% abattement on tax)
inputs:
  gross: 80000
  cnas_rate: 9
  band3_rate: 27
  band3_subtract: 74400
  abat_rate: 40
  abat_min: 1000
  abat_max: 1500
steps:
  - cnas_employee: pct(gross, cnas_rate)
  - taxable_base_mo: gross - cnas_employee
  - taxable_base_yr: taxable_base_mo * 12
  - scale_irg_yr: pct(taxable_base_yr, band3_rate) - band3_subtract
  - scale_irg_mo: scale_irg_yr / 12
  - abattement: clamp(pct(scale_irg_mo, abat_rate), abat_min, abat_max)
  - irg_monthly: scale_irg_mo - abattement
  - net_pay: gross - cnas_employee - irg_monthly
expected:
  cnas_employee: 7200
  taxable_base_mo: 72800
  scale_irg_mo: 13456
  abattement: 1500
  irg_monthly: 11956
  net_pay: 60844
```

```oa-check
name: DZ payroll smoothing 2eme abattement at 35,000 DA/month gross
inputs:
  gross: 35000
  cnas_rate: 9
  band2_rate: 23
  band2_subtract: 55200
  abat_rate: 40
  abat_min: 1000
  abat_max: 1500
steps:
  - cnas_employee: pct(gross, cnas_rate)
  - taxable_base_mo: gross - cnas_employee
  - taxable_base_yr: taxable_base_mo * 12
  - scale_irg_yr: pct(taxable_base_yr, band2_rate) - band2_subtract
  - scale_irg_mo: scale_irg_yr / 12
  - abattement: clamp(pct(scale_irg_mo, abat_rate), abat_min, abat_max)
  - irg_after_1st: scale_irg_mo - abattement
  - irg_monthly: round(irg_after_1st * (137 / 51) - (27925 / 8), 2)
  - net_pay: gross - cnas_employee - irg_monthly
expected:
  cnas_employee: 3150
  taxable_base_mo: 31850
  scale_irg_mo: 2725.50
  abattement: 1090.20
  irg_after_1st: 1635.30
  irg_monthly: 902.24
  net_pay: 30947.76
```

## PROHIBITIONS

- **Withholding obligation** — NEVER skip IRG withholding for salaried employees — the employer is the legal withholding agent (`Art. 129 CIDTA`).  _(PROHIBITIONS)_
- **Exemption threshold** — NEVER apply IRG to a taxable salary (`salaire imposable`) of 30,000 DA/month or less — it is fully exempt (`Art. 104-II.3.a CIDTA`).  _(PROHIBITIONS)_
- **Abattement application** — NEVER deduct the 40% abattement (`1,000–1,500 DA/month`) from the taxable salary base — apply it **to the calculated scale IRG**, and apply the `2ème abattement` for `30,000 < base < 35,000 DA`.  _(PROHIBITIONS)_
- **No spouse/dependent reduction** — NEVER apply a spouse or dependent IRG reduction — none exists under `Art. 104 CIDTA`.  _(PROHIBITIONS)_
- **CNAS floor** — NEVER apply a CNAS contribution base below the SNMG (`24,000 DA` for 2026 / `20,000 DA` for 2025).  _(PROHIBITIONS)_
- **CNAS uncapped** — NEVER cap CNAS contributions — the general salaried regime is uncapped.  _(PROHIBITIONS)_
- **Employer CNAS share** — NEVER forget the employer's 26% headline CNAS share on top of the employee's 9%.  _(PROHIBITIONS)_
- **CACOBATPH restriction** — NEVER add CACOBATPH 0.375% outside the construction / public-works / hydraulics sectors.  _(PROHIBITIONS)_
- **Currency restriction** — NEVER pay or compute wages in a foreign currency — Algerian Dinars only.  _(PROHIBITIONS)_
- **Deadline compliance** — NEVER miss the monthly G50 (20th), CNAS DAC (30 days), DAS (31 January) or G29 (30 April) deadlines.  _(PROHIBITIONS)_
- **Professional review requirement** — NEVER present payroll computations as definitive — always label as estimated and direct to a licensed Algerian *expert-comptable*.  _(PROHIBITIONS)_

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a licensed expert-comptable in Algeria) before implementation.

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
