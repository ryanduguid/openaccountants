# Claims for algeria-payroll

Checked on 15 December 2026. The extracts below come verbatim from the [2026 Algeria payroll guide](../skills/international/algeria/algeria-payroll.md), verified against [Loi de Finances 2022 (`Loi n° 21-16`, JO N° 100/2021)](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf), [Loi de Finances 2025 (`Loi n° 24-08`, JO N° 84/2024)](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf), [Loi de Finances 2026 (`Loi n° 25-17`, JO N° 88/2025)](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf), [Décret présidentiel n° 26-01 (JO N° 01/2026)](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf), [Loi n° 04-17 (JO N° 72/2004)](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf), [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html), [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/), [CNAS Télédéclaration](https://teledeclaration.cnas.dz/), [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires) and [EY Alert 2026-0907](https://taxnews.ey.com/news/2026-0907-algeria-extends-filing-deadline-for-2025-annual-income-tax-and-transfer-pricing-declarations). Effective periods: IRG progressive scale, `≤ 30,000 DA` exemption, 40% abattement on calculated tax and `2ème abattement` from 1 January 2022 (unchanged in 2026); G29 5% penalty from 2025; SNMG DZD 24,000, CNAS 2026 schedule, G29 NIN/e-filing and semestrial 1% + 1% training/apprenticeship taxes from 1 January 2026.

> - **IRG monthly full exemption** — Taxable salaries (`salaire imposable`, after 9% CNAS deduction) not exceeding **30,000 DA/month** are fully exempt from IRG (`Art. 104-II.3.a` & `Arts. 5, 68 CIDTA`, [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)).
> - **No spouse/dependent IRG reduction** — No spouse or dependent IRG reduction exists under `Art. 104 CIDTA`; only statutory family allowances (*allocations familiales*, *salaire unique*, *allocation maternité*) are exempt from the base under `Art. 68 CIDTA` ([Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)).

> - **40% abattement (`Art. 104-II.3.a CIDTA`)** — Salaries, pensions and life annuities receive a **40% proportional reduction on the calculated tax (`impôt global`)** (NOT on the taxable salary base). It is floored at **12,000 DA/year (1,000 DA/month)** and capped at **18,000 DA/year (1,500 DA/month)** ([JO N° 100/2021 Art. 31](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)).
> - **Smoothing (`2ème abattement`)** — For monthly taxable salary (`salaire imposable`) **above 30,000 DA and below 35,000 DA**, apply a second reduction after the 40% abattement: `IRG = IRG_after_1st_abattement × (137 / 51) − (27,925 / 8)`. For disabled workers (motor, mental, blind, deaf-mute) and general-regime pensioners with taxable income **above 30,000 DA and below 42,500 DA**, apply (non-cumulatively): `IRG = IRG_after_1st_abattement × (93 / 61) − (81,213 / 41)`.

> - **IRG calculation order (`Arts. 73 & 104-II.3.a CIDTA`)** — 1. Start from monthly taxable gross salary (excluding exempt `Art. 68` allowances such as family allowances, travel/mission reimbursements and geographic-zone allowances). 2. Subtract employee CNAS (`9%`, plus `0.375%` CACOBATPH if construction) → **monthly IRG taxable base (`salaire imposable`)**. 3. If `salaire imposable ≤ 30,000 DA`, **IRG = 0** (total exemption). 4. Annualise (`salaire imposable × 12`), apply the progressive scale (`subtract-method`), divide by 12 → **gross monthly scale IRG (`impôt global`)**. 5. Subtract the **40% abattement** (`clamp(0.40 × gross_monthly_scale_IRG, 1,000, 1,500)`) **from the calculated scale tax** → `IRG after 1st abattement`. 6. If `30,000 < salaire imposable < 35,000 DA` (or `< 42,500 DA` for disabled/pensioners), apply the `2ème abattement` smoothing formula.  _([JO N° 100/2021 Art. 31](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_
> - **Non-monthly bonuses & occasional intellectual income (`Art. 104-II.3.b–c CIDTA`)** — Non-monthly bonuses, performance primes, *gratifications* and back-pay (*rappels*) are treated as a separate monthly payment and taxed at **10%** withholding. Occasional teaching/research/invigilation by salaried staff is taxed at **10% libératoire**; other occasional intellectual activities at **15% libératoire**.

> | Branch | Employer | Employee | Other funds | Total |
> | --- | --- | --- | --- | --- |
> | Assurances sociales (sickness, maternity, disability, death) | 11.5% | 1.5% | — | 13.0% |
> | Accidents du travail / maladies professionnelles | 1.25% | — | — | 1.25% |
> | Retraite (pension) | 11.0% | 6.75% | 0.5% (FNPOS social-housing) | 18.25% |
> | Retraite anticipée (early retirement) | 0.25% | 0.25% | — | 0.5% |
> | Assurance chômage (unemployment) | 1.0% | 0.5% | — | 1.5% |
> | **TOTALS** | **25.0%** | **9.0%** | **0.5%** | **34.5%** |

> - **CACOBATPH construction add-on** — Construction / public works / hydraulics pay an extra 0.375% each (employer and employee) via CACOBATPH (sector leave / bad-weather fund). Apply only for those sectors.  _(CLEISS)_

> | Year | SNMG (DZD/month) | Status | Source |
> | --- | --- | --- | --- |
> | 2025 | **20,000** | Historical (through 31 Dec 2025) | `Décret présidentiel n° 21-137` |
> | 2026 | **24,000** (`138.46 DA/hr`, 40h/wk) | In effect from **1 January 2026** | `Décret présidentiel n° 26-01` ([JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html) |

> | Item | Detail | Source |
> | --- | --- | --- |
> | Tax year | Calendar year ending 31 Dec | `CIDTA` |
> | IRG withholding | Withheld monthly; declared/paid on **G50** by the **20th of the following month** (quarterly on **G50 ter** for IFU and BNC simplified taxpayers, `Art. 129 CIDTA`) | `Art. 129 CIDTA` |
> | CNAS DAC (contribution declaration/payment) | Employer withholds 9% and remits 35% headline **within 30 days** after month-end (`≥ 10` employees) or quarter-end (`< 10` employees) | [AAPI](https://aapi.dz/en/regimes-sociaux-en/); `Loi n° 83-14` |
> | CNAS annual return (**DAS**) | *Déclaration Annuelle des Salaires*, due within **30 days after year-end (by 31 January)** at `https://teledeclaration.cnas.dz/` | `Art. 14 Loi n° 83-14`; [AAPI](https://aapi.dz/en/regimes-sociaux-en/) |
> | Annual IRG salary recap (**G29**) | *Série G n° 29*, due **30 April** (`Art. 75-3 CIDTA`; FY2025 extended to 30 June 2026 per [EY Alert 2026-0907](https://taxnews.ey.com/news/2026-0907-algeria-extends-filing-deadline-for-2025-annual-income-tax-and-transfer-pricing-declarations)). From 2026, requires employee **NIN** and mandatory `télédéclaration` at IT-equipped offices (`Art. 8 LF 2026`) | `Art. 75-3 CIDTA`; `Art. 8 LF 2026` |
> | Training & apprenticeship taxes (`Arts. 18–21 LF 2026`) | **1% training + 1% apprenticeship** of semestrial gross payroll (net of eligible spend), declared/paid **20th of month following each semester** (even if nil) | `Arts. 196 bis–sexies CIDTA` |

> - **Registration requirements** — Employers must submit an **Activity Declaration** to CNAS within **10 days** of hiring the first employee (`Art. 6 Loi n° 83-14`) and file an **Employee Affiliation** within **10 days** of hiring each worker (`Art. 10 Loi n° 83-14`), using `https://teledeclaration.cnas.dz/` ([AAPI](https://aapi.dz/en/regimes-sociaux-en/)). Tax registration (`NIF` — *numéro d'identification fiscale*) and declaration of existence (`G8`, within 30 days under `Art. 183 CIDTA`) with the DGI are required for G50/G29 filings.

> | Item | Detail | Source |
> | --- | --- | --- |
> | CNAS — late payment of contributions | **5% initial surcharge + 1% per month** of delay | `Art. 24 Loi n° 83-14` |
> | CNAS — late DAS declaration | **15% of contributions due + 5% per month** of delay (+ **1,000 DA** per omitted or inaccurate worker) | `Arts. 16 & 16 bis Loi n° 83-14` (`Loi n° 04-17`) |
> | CNAS — failure to declare activity / affiliate workers | **5,000 DA + 20% per month** for activity declaration; **1,000 DA** per unaffiliated worker (`Art. 13`, plus judicial fines `10,000–20,000 DA` / prison under `Art. 41`) | `Arts. 7, 13 & 41 Loi n° 83-14` (`Loi n° 04-17`) |
> | IRG (G50 / G50 ter) — late filing or payment | **10%** surcharge, raised to **25%** after registered *mise en demeure* with 1-month grace | `Art. 134-2 CIDTA` |
> | G29 annual salary recap — late filing | **5% of annual payroll** | `Art. 194-8 CIDTA` (`Art. 16 LF 2025`) |

## Evidence still required

- **Eight uncovered DZ catalogue topics**: `corporate_income`, `tax_system`, `formation`, `reporting`, `withholding_cross_border`, `capital_property`, `compliance`, and `special_regimes` have no dedicated canonical guides in the corpus.
- **Loi n° 83-14 original Art. 24 text**: `JO N° 28/1983` is a scanned image PDF; `Art. 24` (`5% + 1%/month` late-payment surcharge) is corroborated via `Loi n° 04-17` (`Art. 16`, citing `Art. 24`), [CASNOS](https://www.casnos.dz/) and [AAPI](https://aapi.dz/en/regimes-sociaux-en/), and awaits direct OCR verification of the 1983 Gazette page.
- **CACOBATPH and non-ordinary pay allowances**: Sector classification, CNAC recruitment reductions and itemised `Art. 68` exempt allowance ceilings (e.g., *indemnité de panier*, transport, geographic zone).
- **Local Algerian practitioner review**: Sign-off by a licensed Algerian *expert-comptable* / *commissaire aux comptes* (`tier: 2`, `review_status: pending_review`).
