---
name: algeria-social-contributions
description: Use this skill whenever asked about Algeria social security / social insurance contributions (CNAS for salaried employees, CASNOS for self-employed/non-salaried) and the interaction with Algerian personal income tax (IRG). Trigger on phrases like "how much CNAS do I pay", "Algeria payroll contributions", "employer social security Algeria", "CNAS employee deduction", "CASNOS self-employed contribution", "G50 declaration", "DAS annual salary declaration", "IRG on salary", "Algerian minimum wage SNMG", "social security Algeria calculation", or any question about Algerian payroll, contribution or IRG obligations. Also trigger when classifying bank statement transactions that relate to CNAS/CASNOS debits, G50 tax payments, or DGI/Trésor payments from BNA, BEA, CPA, BADR, or other Algerian banks. This skill covers CNAS 26%/9% branch rates, the CASNOS 15% self-employed regime, the SNMG floor, IRG progressive brackets, G50/DAS filing and deadlines, penalties, bank statement classification patterns, and edge cases. ALWAYS read this skill before touching any Algerian contribution or payroll work.
version: 0.3
jurisdiction: DZ
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - social-contributions-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Algeria Social Security / Social Insurance Contributions (CNAS / CASNOS)

## Algeria Social Security / Social Insurance Contributions (CNAS / CASNOS) Skill v0.3

> **Tier 2 (primary-source verified) skill.** Verified against [Loi n° 04-17 (JO N° 72/2004)](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf) amending `Loi n° 83-14`, [Loi n° 08-08 (JO N° 11/2008)](https://www.joradp.dz/FTP/jo-francais/2008/F2008011.pdf), [Décret présidentiel n° 26-01 (JO N° 01/2026)](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf), [Loi de Finances 2025 (JO N° 84/2024)](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf), [Loi de Finances 2026 (JO N° 88/2025)](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf), [CASNOS](https://www.casnos.dz/), [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/), [CNAS Télédéclaration](https://teledeclaration.cnas.dz/), [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html) and [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires). A warranted Algerian accountant must sign off before filing.

## Section 1 -- Quick reference

**Read this whole section before computing or classifying anything.**

**Quick reference table**

| Field | Value |
| --- | --- |
| Country | Algeria (People's Democratic Republic of Algeria) |
| Currency | Algerian Dinar (DZD) only |
| Salaried contribution authority | CNAS (Caisse Nationale des Assurances Sociales des travailleurs salariés — [teledeclaration.cnas.dz](https://teledeclaration.cnas.dz/)) |
| Self-employed contribution authority | CASNOS (Caisse Nationale de Sécurité Sociale des Non-Salariés — [casnos.dz](https://www.casnos.dz/)) |
| Tax authority (IRG/IBS) | DGI — Direction Générale des Impôts, Ministère des Finances (`mfdgi.gov.dz`, archived via Wayback) |
| Consolidated rate publisher | CLEISS ([cleiss.fr](https://www.cleiss.fr/docs/cotisations/algerie.html)) |
| Salaried total contribution | 35% of gross headline — 26% employer + 9% employee (CLEISS itemised: 25% + 0.5% FNPOS + 9% = 34.5%, plus 0.5% œuvres sociales) |
| Self-employed (CASNOS) rate | 15% of declared annual income (7.5% insurance + 7.5% retirement) ([CASNOS](https://www.casnos.dz/); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)) |
| Minimum wage (SNMG) 2025 | 20,000 DZD/month (`Décret présidentiel n° 21-137`) |
| Minimum wage (SNMG) from 1 Jan 2026 | **24,000 DZD/month** (`138.46 DA/hr`, 40h/wk) (`Décret présidentiel n° 26-01`, [JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)) |
| Personal income tax | IRG — progressive 0%–35% (`Art. 104 CIDTA`, `Art. 31 LF 2022`, unchanged in 2026) |
| Salaried monthly IRG exemption & 40% abattement | Taxable base ≤ 30,000 DZD/month exempt; 40% abattement (1,000–1,500 DZD/mo) **on calculated tax**, plus `2ème abattement` for `30,000 < base < 35,000` (`Art. 104-II.3.a CIDTA`) |
| CNAS earnings ceiling | No general ceiling for salaried CNAS ([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)) |
| Salaried filing | G50 monthly by 20th (`G50 ter` quarterly for IFU/BNC); CNAS DAC within **30 days** (monthly `≥ 10` staff / quarterly `< 10` staff); DAS within **30 days after year-end (by 31 Jan)**; G29 **30 April** |
| Self-employed CASNOS filing | Base declaration (`DAMANCOM`) due **1 March**; annual payment **1 Jan – 30 June** (30 Sept agricultural) ([CASNOS](https://www.casnos.dz/)) |
| Validated by | Pending — requires sign-off by a warranted Algerian accountant |
| Validation date | Pending |

**Contribution regime overview**

| Regime | Who | Headline rate |
| --- | --- | --- |
| CNAS (salaried) | Employees and their employers | 26% employer + 9% employee = 35% of gross (CLEISS) |
| CASNOS (non-salaried) | Self-employed, professionals, traders | 15% of declared annual income (CLEISS) |

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown employment status (salaried vs self-employed) | STOP — CNAS and CASNOS regimes differ entirely; ask before computing |
| Salaried base unknown | Apply the SNMG floor (24,000 DZD/month for 2026; 20,000 DZD/month for 2025) as the minimum base |
| Self-employed declared income unknown | Apply the CASNOS floor: **288,000 DZD/year** (min 43,200 DZD) for **2026**; 240,000 DZD/year (min 36,000 DZD) for 2025 ([CASNOS](https://www.casnos.dz/); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)) |
| Tax year not stated | Assume 2026 (current tax year); confirm SNMG/bracket year before filing |
| Unknown whether a DZD debit is CNAS or IRG/G50 | Classify by counterparty (CNAS vs Trésor/DGI); flag for reviewer if unclear |
| Construction/public-works/hydraulics sector add-on uncertain | Flag — an extra 0.375% employer and 0.375% employee CACOBATPH unemployment add-on may apply (CLEISS) |

## Section 2 -- Required inputs and refusal catalogue

### Required inputs

**Minimum viable** -- employment status (salaried vs non-salaried/self-employed) and gross monthly salary (CNAS) or declared annual income (CASNOS). Without employment status, STOP — the two regimes are not interchangeable.

**Recommended** -- the tax year, the employer's sector (construction/public works/hydraulics carries an add-on), and for IRG: residency status and any other Algeria-source income.

**Ideal** -- CNAS DAC declarations, G50 declarations, DAS annual salary declaration, payslips showing the 9% employee deduction and IRG withheld, and bank statements showing CNAS/CASNOS and Trésor/DGI debits.

### Refusal catalogue

- **R-DZ-SC-1** — Employment status unknown. Trigger: not stated whether the client is salaried (CNAS) or self-employed (CASNOS). Message: "Employment status is mandatory. Salaried workers contribute 35% via CNAS (26% employer / 9% employee, no ceiling); self-employed contribute 15% via CASNOS within an income band. These regimes are not interchangeable. Cannot proceed without this information."
- **R-DZ-SC-2** — Contribution arrears / penalties. Trigger: client has unpaid CNAS or CASNOS contributions from prior periods. Message: "Late CNAS/CASNOS contributions attract a **5% initial surcharge plus 1% per month of delay** (`Art. 24 Loi n° 83-14`; CASNOS), late DAS attracts **15% + 5%/month** (`Art. 16`), and failure to declare activity incurs **5,000 DA + 20%/month** (`Art. 7`). Do not quantify arrears without a CNAS/CASNOS statement. Escalate to a warranted Algerian accountant."
- **R-DZ-SC-3** — Sector add-ons and exemptions. Trigger: client is in construction, public works, hydraulics, or claims a reduced-rate scheme (e.g. ANADE/ANGEM/CNAC exemptions). Message: "An additional 0.375% employer and 0.375% employee unemployment-branch contribution applies in construction/public works/hydraulics (CACOBATPH), and youth-employment/start-up schemes may carry temporary exemptions. These require case-specific confirmation. Escalate to a warranted Algerian accountant."
- **R-DZ-SC-4** — Non-resident / expat payroll. Trigger: client is a non-resident, on a bilateral social-security agreement, or seconded into/out of Algeria. Message: "Bilateral social-security agreements and secondment relief are outside the scope of this skill. Non-residents are taxed only on Algeria-source professional income. Escalate to a warranted Algerian accountant."
- **R-DZ-SC-5** — IRG/tax arrears quantification. Trigger: request to calculate unpaid IRG arrears/penalties across prior periods. Message: "Under `Art. 134-2 CIDTA`, late G50/IRG salary filing or payment carries a **10%** penalty, raised to **25%** after registered *mise en demeure* with 1-month grace (plus `Art. 194-8` 5% payroll penalty for late G29). Do not quantify multi-period arrears without DGI assessment notices. Escalate to a warranted Algerian accountant."

## Section 3 -- Payment pattern library

This is the deterministic pre-classifier for bank statement transactions related to Algerian contributions and payroll tax. When a transaction matches a pattern below, apply the treatment directly. Do not second-guess.

**How to read this table.** Match by case-insensitive substring on the counterparty/reference as it appears in the bank statement. Statements may be in French or Arabic. Contribution and IRG payments always EXCLUDE from any VAT (TVA) return — they are statutory payroll/personal obligations, not business supplies.

### 3.1 CNAS salaried contribution debits

**CNAS salaried contribution debits**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CNAS | EXCLUDE -- social contribution | Monthly DAC payment of the combined 35% (26% employer + 9% employee) |
| CAISSE NATIONALE ASSURANCES SOCIALES | EXCLUDE -- social contribution | Full CNAS name |
| COTISATION CNAS, COTISATIONS SOCIALES | EXCLUDE -- social contribution | "Contribution" reference |
| DAC, DECLARATION CNAS | EXCLUDE -- social contribution | DAC = the CNAS contribution declaration/payment (monthly if ≥ 10 staff, quarterly if < 10 staff; due within 30 days) |
| الضمان الاجتماعي (social security) | EXCLUDE -- social contribution | Arabic-language reference |

### 3.2 CASNOS self-employed contribution debits

**CASNOS self-employed contribution debits**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CASNOS | EXCLUDE -- self-employed contribution | 15% of declared annual income |
| CAISSE NON-SALARIES, NON SALARIES | EXCLUDE -- self-employed contribution | Full/abbreviated CASNOS reference |
| COTISATION CASNOS | EXCLUDE -- self-employed contribution | Contribution reference |

### 3.3 IRG / income tax payments (NOT a social contribution)

**IRG / income tax payments**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| G50, G-50, G 50 | EXCLUDE -- payroll tax (IRG withheld) | Monthly combined tax declaration, due 20th |
| IRG, IMPOT REVENU GLOBAL | EXCLUDE -- income tax | Not a CNAS/CASNOS contribution |
| TRESOR, RECETTE DES IMPOTS | EXCLUDE -- tax payment to the Treasury | DGI/Trésor counterparty |
| DGI, DIRECTION DES IMPOTS | EXCLUDE -- tax payment | Tax authority |
| IBS, IMPOT BENEFICES SOCIETES | EXCLUDE -- corporate tax | Company-level, not payroll contribution |

### 3.4 Salary and payroll (exclude from contribution classification)

**Salary and payroll**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALAIRE, PAIE, VIREMENT SALAIRE (outgoing) | EXCLUDE -- payroll expense | Net wage transfer, not a CNAS payment |
| SALAIRE (incoming) | EXCLUDE -- employment income received | Not a contribution |
| الراتب (salary) | EXCLUDE -- payroll/salary | Arabic-language reference |

### 3.5 Benefits received (not contributions paid)

**Benefits received**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| PENSION CNR, RETRAITE | EXCLUDE -- pension income received | CNR pays pensions; not a contribution |
| ALLOCATION CHOMAGE, CNAC | EXCLUDE -- unemployment benefit received | Inbound benefit, not a contribution |
| ALLOCATIONS FAMILIALES | EXCLUDE -- family benefit received | Outside the contribution base entirely |

## Section 4 -- Worked examples

Six bank statement classifications from a hypothetical Algerian small employer and a self-employed professional. All amounts in DZD. Figures reflect CLEISS Dec 2026, CASNOS, AAPI, and CIDTA; 2026 SNMG = 24,000 DZD/month (2025 SNMG = 20,000 DZD/month).

### Example 1 -- Monthly CNAS contribution debit (BNA)

**Input line:**
`10.02.2026 ; CNAS COTISATION 01/2026 ; DEBIT ; DAC JANVIER ; -33,600.00 ; DZD`

**Reasoning:**
Matches "CNAS COTISATION" (pattern 3.1). This is the DAC payment for January 2026 (due within 30 days after month-end if ≥ 10 staff, or quarter-end if < 10 staff). For four 2026 SNMG-floor employees (base 24,000 DZD/month each), total headline contribution = 35% × 24,000 × 4 = 33,600.00 DZD (2025 SNMG 20,000 DZD × 4 × 35% = 28,000.00 DZD). Check headcount and base; the combined 35% (26% employer + 9% employee) is remitted together. Exclude from TVA.

**Classification:** EXCLUDE from TVA -- CNAS social contribution.

### Example 2 -- Employee 9% deduction verification (single 2026 SNMG worker)

**Input line:**
`28.02.2026 ; VIREMENT SALAIRE FEVRIER ; DEBIT ; PAIE EMPLOYE ; -21,840.00 ; DZD`

**Reasoning:**
Matches "VIREMENT SALAIRE" (pattern 3.4) — a net wage transfer, not a contribution. Reconciliation: gross 2026 SNMG 24,000 DZD. Employee CNAS 9% = 24,000 × 0.09 = 2,160.00. IRG taxable base = 24,000 − 2,160 = 21,840.00 ≤ 30,000 exemption threshold, so IRG = 0 (`Art. 104-II.3.a CIDTA`). Net = 24,000 − 2,160 − 0 = 21,840.00 DZD (at 2025 SNMG 20,000: 20,000 − 1,800 = 18,200.00 DZD). The figure reconciles.

**Classification:** EXCLUDE from TVA -- net payroll expense. NOT a CNAS contribution remittance.

### Example 3 -- G50 / IRG payment to the Treasury (NOT a contribution)

**Input line:**
`19.02.2026 ; RECETTE DES IMPOTS G50 ; DEBIT ; IRG SALAIRES 01/2026 ; -9,072.00 ; DZD`

**Reasoning:**
Matches "RECETTE DES IMPOTS" / "G50" (pattern 3.3). This is the monthly G50 remittance of IRG withheld from salaries, due by the 20th of the following month (`Art. 129 CIDTA`). It is a tax payment to the DGI/Trésor, NOT a CNAS/CASNOS social contribution. Do not classify as social security. Exclude from TVA.

**Classification:** EXCLUDE from TVA -- payroll income tax (IRG via G50). NOT a contribution.

### Example 4 -- CASNOS self-employed annual contribution (CPA bank)

**Input line:**
`15.03.2026 ; CASNOS COTISATION 2026 ; DEBIT ; NON SALARIE ; -90,000.00 ; DZD`

**Reasoning:**
Matches "CASNOS COTISATION" (pattern 3.2). 15% of declared annual income ([CASNOS](https://www.casnos.dz/); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)). 90,000 / 0.15 = 600,000 DZD declared annual income, which sits inside the 2026 CASNOS band (`288,000–5,760,000 DZD`; 2025 band was `240,000–4,800,000 DZD`). Split is 7.5% social insurance (45,000) + 7.5% retirement (45,000). Inside the band, so neither floor nor ceiling bites. Exclude from TVA.

**Classification:** EXCLUDE from TVA -- CASNOS self-employed contribution.

### Example 5 -- CASNOS contribution at the 2026 floor (low declared income)

**Input line:**
`20.03.2026 ; CASNOS ; DEBIT ; COTISATION MINIMALE ; -43,200.00 ; DZD`

**Reasoning:**
Matches "CASNOS" (pattern 3.2). For 2026 (`SNMG = 24,000 DZD/month`), the CASNOS base is floored at `24,000 × 12 = 288,000 DZD/year` ([CASNOS](https://www.casnos.dz/); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)). `15% × 288,000 = 43,200.00 DZD` — the minimum annual 2026 CASNOS contribution (for 2025 at SNMG 20,000, the floor was `15% × 240,000 = 36,000.00 DZD`). Any declared income below 288,000 is contributed on the 288,000 floor. Exclude from TVA.

**Classification:** EXCLUDE from TVA -- CASNOS minimum contribution (floored at 288,000 DZD base for 2026).

### Example 6 -- Ambiguous CNAS debit (possible arrears + penalty)

**Input line:**
`05.04.2026 ; CNAS REGULARISATION ; DEBIT ; MAJORATION DE RETARD ; -41,500.00 ; DZD`

**Reasoning:**
Matches "CNAS" (pattern 3.1) but the reference "MAJORATION DE RETARD" signals a late-payment surcharge. Late CNAS contribution payments carry a **5% initial surcharge plus 1% per month of delay** under `Art. 24 Loi n° 83-14` (late DAS carries 15% + 5%/month under `Art. 16`). The amount mixes contribution principal with penalty, which cannot be separated without a CNAS statement. The penalty portion is not a normal deductible contribution. Flag for reviewer.

**Classification:** EXCLUDE from TVA. Flag for reviewer -- request a CNAS statement to split contribution principal from the 5% + 1%/month penalty.

## Section 5 -- Tier 1 rules

These rules apply when bank statement data is clear and all required inputs are available. Apply exactly as written.

### Rule 1 -- Salaried CNAS formula

- **CNAS formula** — CNAS_total = gross_salary x 35% CNAS_employer = gross_salary x 26% CNAS_employee = gross_salary x 9%  _(Headline 26% employer / 9% employee / 35% total (CLEISS). The employer remits both shares monthly. No general earnings ceiling applies (CLEISS).)_

### Rule 2 -- CNAS branch breakdown (CLEISS Dec 2026)

**CNAS branch breakdown**  _(https://www.cleiss.fr/docs/cotisations/algerie.html)_

| Branch | Employer | Employee | Other | Total |
| --- | --- | --- | --- | --- |
| Social insurance (illness, maternity, disability, death) | 11.5% | 1.5% | — | 13% |
| Work accidents & occupational illness | 1.25% | — | — | 1.25% |
| Retirement | 11% | 6.75% | 0.50% (FNPOS housing fund) | 18.25% |
| Early retirement | 0.25% | 0.25% | — | 0.5% |
| Unemployment insurance | 1% | 0.5% | — | 1.5% |
| **TOTAL** | **25% (+0.50% FNPOS)** | **9%** | **0.50%** | **34.5%** |

- **Reconciliation of headline vs itemised rates** — The headline 26% employer includes the 0.50% FNPOS social-housing fund and 0.50% *œuvres sociales*; CLEISS itemises pure employer branches at 25% + 0.50% FNPOS = 25.5%. Employer column 11.5 + 1.25 + 11 + 0.25 + 1 = 25.0%; employee column 1.5 + 0 + 6.75 + 0.25 + 0.5 = 9.0%; grand total 34.5% (35% headline with *œuvres sociales*).  _(https://www.cleiss.fr/docs/cotisations/algerie.html)_

### Rule 3 -- Construction / public works / hydraulics add-on

- **Sector add-on (unemployment branch)** — 0.375% employer and 0.375% employee via CACOBATPH (Applies in construction, public works, and hydraulics sectors; otherwise omit.)  _([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html))_

### Rule 4 -- Contribution base (salaried)

- **Contribution base definition** — The base is all gross salary elements, excluding family benefits, expense reimbursements, departure/severance bonuses, and special living-condition allowances ([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)). The SNMG minimum wage (`24,000 DZD/month` from 1 Jan 2026 per `Décret présidentiel n° 26-01`; `20,000 DZD/month` in 2025) floors the base. No general ceiling ([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)).

### Rule 5 -- Employee 9% is deductible for IRG

- **Employee 9% CNAS deductibility** — The employee's 9% CNAS deduction is subtracted from gross salary to arrive at the IRG taxable base (`Art. 73 CIDTA`; [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)). Compute IRG on `(gross − employee social contribution)`.

### Rule 6 -- Self-employed CASNOS formula (2026 vs 2025)

- **CASNOS formula (2026)** — `CASNOS = clamp(declared_annual_income, 288,000, 5,760,000) x 15%` (`2025: clamp(declared_annual_income, 240,000, 4,800,000) x 15%`)  _([CASNOS](https://www.casnos.dz/); [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html))_
- **CASNOS composition, bounds & deadlines** — `15% = 7.5%` social insurance + `7.5%` retirement. Floor = `SNMG × 12`; ceiling = `20 × SNMG × 12`. For **2026** (`SNMG 24,000`): floor **288,000 DZD/year** (min **43,200 DZD**), ceiling **5,760,000 DZD/year** (max **864,000 DZD**). For **2025** (`SNMG 20,000`): floor `240,000 DZD/year` (min `36,000 DZD`), ceiling `4,800,000 DZD/year` (max `720,000 DZD`). Annual base declaration (`DAMANCOM`) is due by **1 March** (5% provisional surcharge if missed); payment is due **1 January – 30 June** (**30 September** for exclusively agricultural activities); late payment penalty **5% + 1%/month** ([CASNOS](https://www.casnos.dz/)).

### Rule 7 -- IRG progressive brackets (annual)

**IRG progressive brackets (annual)**  _(`Art. 104-I CIDTA`, `Art. 31 LF 2022` — [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

| Annual taxable income (DZD) | Marginal rate | Tax at top of band | Cumulative tax at top of band |
| --- | --- | --- | --- |
| ≤ 240,000 | 0% | 0 | 0 |
| 240,001 – 480,000 | 23% | 55,200 | 55,200 |
| 480,001 – 960,000 | 27% | 129,600 | 184,800 |
| 960,001 – 1,920,000 | 30% | 288,000 | 472,800 |
| 1,920,001 – 3,840,000 | 33% | 633,600 | 1,106,400 |
| > 3,840,000 | 35% | — | — |

- **Cumulative check** — Progressive 0%–35% on annual taxable income (`Art. 104-I CIDTA`, unchanged in LF 2025 & LF 2026). Cumulative check: 0 → +55,200 → +129,600 = 184,800 → +288,000 = 472,800 → +633,600 = 1,106,400.  _([JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf))_

### Rule 8 -- Monthly salary IRG exemption & 40% abattement

- **Salaried monthly IRG exemption & 40% abattement (`Art. 104-II.3.a CIDTA`)** — Taxable monthly salary (`gross − 9% CNAS`) `≤ 30,000 DZD/month` is fully exempt (`IRG = 0`). Above `30,000 DZD/month`, apply the progressive scale to the taxable base, then deduct a **40% proportional abattement from the calculated tax (`impôt global`)** (min `1,000 DZD/month`, max `1,500 DZD/month`; `12,000–18,000 DZD/year`). For `30,000 < taxable base < 35,000 DZD/month`, apply the `2ème abattement`: `IRG = IRG_after_1st_abattement × (137/51) − (27,925/8)` (or `× (93/61) − (81,213/41)` for disabled workers and general-regime pensioners `< 42,500 DZD`).  _([JO N° 100/2021 Art. 31](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

### Rule 9 -- Filing schedule

**Filing schedule**  _([AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/); [CASNOS](https://www.casnos.dz/); [CNAS Télédéclaration](https://teledeclaration.cnas.dz/); [JO N° 84/2024 Art. 7](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf); [JO N° 88/2025 Arts. 8, 18–21](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf))_

| Obligation | Frequency | Deadline | Source |
| --- | --- | --- | --- |
| G50 (tax, incl. IRG salaries withheld) | Monthly (`G50 ter` quarterly for IFU/BNC) | **20th** of month/quarter following salary payment | `Art. 129 CIDTA` |
| CNAS activity & employee affiliation | One-off per event | Within **10 days** of activity start or hire | `Arts. 6 & 10 Loi n° 83-14`; AAPI |
| CNAS contribution declaration/payment (DAC) | Monthly (`≥ 10` staff) / Quarterly (`< 10` staff) | Within **30 days** following end of month or quarter | [AAPI](https://aapi.dz/en/regimes-sociaux-en/); `Loi n° 83-14` |
| DAS (*Déclaration Annuelle des Salaires*) | Annual | Within **30 days after year-end (by 31 Jan)** at `teledeclaration.cnas.dz` | `Art. 14 Loi n° 83-14`; AAPI |
| G29 annual salary recap | Annual | **30 April** (with employee NIN & e-filing per `Art. 8 LF 2026`; FY2025 extended to 30 June 2026) | `Art. 75-3 CIDTA`; EY Alert `2026-0907` |
| G1 annual global income return | Annual | **30 June** following the tax year | `Art. 99-1 CIDTA` (`Art. 7 LF 2025`) |
| CASNOS DAMANCOM base / payment | Annual | Base declaration **1 March**; payment **30 June** (30 Sept agricultural) | [CASNOS](https://www.casnos.dz/) |
| Training & apprenticeship taxes (`1% + 1%`) | Semestrial | **20th of month following each semester** (even if nil) | `Arts. 18–21 LF 2026` |

- **CNAS 10-day vs 30-day distinction** — The **10-day** deadline under `Loi n° 83-14` applies to *Declaration of Activity* (`Art. 6`) and *Employee Affiliation* (`Art. 10`), whereas the **DAC** (Contribution Declaration and payment) is due **within 30 days** following the end of the month (`≥ 10` staff) or quarter (`< 10` staff) ([AAPI](https://aapi.dz/en/regimes-sociaux-en/)).

### Rule 10 -- Universal mandatory affiliation

- **Mandatory affiliation** — All salaried workers must be affiliated to CNAS, and all non-salaried/self-employed to CASNOS, from the first day of activity. There is no income threshold for affiliation — coverage is universal and mandatory (CLEISS).  _(CLEISS)_

## Section 6 -- Tier 2 catalogue

When bank statement data is ambiguous or client circumstances are unclear, flag these situations for reviewer confirmation.

### T2-1 -- Salaried vs self-employed boundary (mixed activity)

- **T2-1** — Trigger: Client draws a salary and also earns self-employed/professional income. Issue: Salaried income falls under CNAS (35%); self-employed income under CASNOS (15%). Both regimes can apply simultaneously on different income streams. Action: Flag for reviewer. Split the income streams and confirm dual affiliation before computing.

### T2-2 -- Sector-specific add-on (construction / public works / hydraulics)

- **T2-2** — Trigger: Employer operates in construction, public works, or hydraulics. Issue: An extra 0.375% employer and 0.375% employee unemployment-branch contribution applies via CACOBATPH (CLEISS). It is easy to omit. Action: Flag for reviewer. Confirm the sector classification and add 0.375% employer and 0.375% employee.  _(CLEISS)_

### T2-3 -- Rate-source reconciliation (26% vs 25.5%)

- **T2-3** — Trigger: A contribution figure does not reconcile to a clean 26% employer. Issue: CLEISS itemises pure employer branches at 25% + 0.50% FNPOS = 25.5%, while headline payroll summaries add 0.50% for *œuvres sociales* to reach 26% (35% total). Action: Flag for reviewer where the exact branch split matters (e.g. branch-level reconciliation). Use 26%/9%/35% as the headline.

### T2-4 -- CNAS / CASNOS arrears and penalties

- **T2-4** — Trigger: Client has unpaid contributions from prior periods. Issue: Late CNAS/CASNOS payment attracts **5% + 1% per month of delay** (`Art. 24 Loi n° 83-14`; CASNOS), late DAS attracts **15% + 5%/month** (`Art. 16`), and non-declaration of activity attracts **5,000 DA + 20%/month** (`Art. 7`). Principal and penalty cannot be separated without a CNAS/CASNOS statement. Action: Do not quantify arrears. Escalate to a warranted Algerian accountant.  _([JO N° 72/2004](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf); [CASNOS](https://www.casnos.dz/))_

### T2-5 -- Non-ordinary salary components & disabled/pensioner smoothing

- **T2-5** — Trigger: Payslip includes non-monthly bonuses, `Art. 68` exempt allowances, or employee qualifies as disabled/pensioner. Issue: Non-monthly primes/rappels are taxed at 10% (`Art. 104-II.3.b`), `Art. 68` family/travel/isolation allowances are exempt, and disabled/pensioner workers use the `< 42,500 DZD` `2ème abattement`. Action: Flag for reviewer to confirm component classification and supporting status documents.

### T2-6 -- 2026 SNMG change and Finance Law 2025 IFU minimum

- **T2-6** — Trigger: Computation spans 2025 vs 2026, or involves the IFU minimum tax. Issue: SNMG rose from 20,000 DZD (2025) to **24,000 DZD/month** on **1 Jan 2026** (`Décret présidentiel n° 26-01`, [JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)), raising CASNOS bounds to **288,000–5,760,000 DZD** (`43,200–864,000 DZD`). Separately, `Art. 29 LF 2025` (`Art. 365 bis CIDTA`, [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)) raised the minimum annual IFU tax to **30,000 DZD** (**10,000 DZD** auto-entrepreneur) effective **2025**. Action: Confirm which year's SNMG and IFU floor apply.

## Section 7 -- Excel working paper template

When producing a contribution / payroll computation, structure the working paper as follows:

```
ALGERIA CONTRIBUTION & IRG COMPUTATION -- WORKING PAPER
Client: [name]
Tax Year: [year]                          Currency: DZD
Prepared: [date]

INPUT DATA
  Employment status:             [Salaried (CNAS) / Self-employed (CASNOS)]
  Sector:                        [Standard / Construction-PublicWorks-Hydraulics]
  Gross monthly salary (CNAS):   DZD [____]
  Declared annual income (CASNOS): DZD [____]
  Residency:                     [Resident / Non-resident]

CNAS COMPUTATION (salaried)
  Gross monthly base:            DZD [____]   (floored at SNMG: 20,000 [2024-25] / 24,000 [2026])
  Employer 26%:                  DZD [____]
  Employee 9%:                   DZD [____]
  Sector add-on 0.375% (if any): DZD [____]
  Total 35%:                     DZD [____]

CASNOS COMPUTATION (self-employed)
  Declared income (2026 clamp 288,000 - 5,760,000; 2025: 240,000 - 4,800,000): DZD [____]
  Contribution 15%:              DZD [____]
    of which 7.5% insurance:     DZD [____]
    of which 7.5% retirement:    DZD [____]

IRG COMPUTATION
  Gross salary (monthly):        DZD [____]
  Less employee CNAS 9%:         DZD [____]
  IRG taxable base:              DZD [____]
  Scale IRG (if base > 30,000):  DZD [____]
  Less 40% abattement (1k-1.5k): DZD [____]
  2eme abattement (<35k / <42.5k): DZD [____]
  Final IRG / Net pay:           DZD [____]

FILING
  G50 (IRG) due:                 20th of following month (G50 ter quarterly if IFU/BNC)
  CNAS DAC due:                  within 30 days (monthly >=10 staff / quarterly <10)
  DAS (annual salaries) due:     within 30 days after year-end (by 31 January)
  CASNOS DAMANCOM / payment:     base by 1 March; payment by 30 June

REVIEWER FLAGS
  [List any Tier 2 flags here]

CONSERVATIVE DEFAULTS APPLIED
  [List any defaults applied and their impact]
```

## Section 8 -- Bank statement reading guide

### How contribution and tax debits appear on Algerian bank statements

Statements from Algerian banks (BNA — Banque Nationale d'Algérie; BEA — Banque Extérieure d'Algérie; CPA — Crédit Populaire d'Algérie; BADR; BDL) are typically in French, sometimes Arabic. Amounts are in DZD with no decimal subunit in common use (the centime is largely nominal).

**CNAS (salaried contributions):**
- Description: "CNAS", "COTISATION CNAS", "DAC", "CAISSE NATIONALE ASSURANCES SOCIALES"
- Timing: Within 30 days after month-end (`≥ 10` staff) or quarter-end (`< 10` staff)
- Amount: ~35% headline of total gross payroll (combined employer 26% + employee 9%)

**CASNOS (self-employed contributions):**
- Description: "CASNOS", "COTISATION CASNOS", "NON SALARIE"
- Timing: Base declaration (`DAMANCOM`) by 1 March; annual payment 1 Jan–30 June (30 Sept agricultural)
- Amount: 15% of declared income, within 288,000–5,760,000 DZD (2026) or 240,000–4,800,000 DZD (2025)

**G50 / IRG (income tax to the Treasury):**
- Description: "G50", "RECETTE DES IMPOTS", "TRESOR", "IRG SALAIRES", "DGI"
- Timing: Monthly by the 20th
- Counterparty: DGI / Trésor, NOT CNAS/CASNOS

**Key identification tips:**
1. Contribution debits are always outgoing (DEBIT), never credits — inbound CNR/CNAC credits are benefits received, not contributions.
2. CNAS debits recur monthly; CASNOS typically annual.
3. Counterparty distinguishes regime: CNAS/CASNOS = social contribution; Trésor/DGI/G50 = income tax.
4. A "MAJORATION DE RETARD" or "REGULARISATION" reference signals penalties/arrears — flag for reviewer.
5. Family benefits (ALLOCATIONS FAMILIALES) are outside the contribution base entirely.

## Section 9 -- Onboarding fallback

If the client provides only a bank statement and no other information:

1. **Determine the regime** -- look for CNAS (salaried) vs CASNOS (self-employed) debit counterparties.
2. **Scan for contribution debits** -- identify all outgoing payments matching Section 3 patterns.
3. **Reverse-engineer the base:**
   - CNAS monthly debit ÷ 0.35 ≈ total gross monthly payroll base.
   - CASNOS debit ÷ 0.15 ≈ declared annual income (then check it sits within 288,000–5,760,000 for 2026, or 240,000–4,800,000 for 2025).
   - If a 2026 CASNOS debit = 43,200 (or 2025 = 36,000), the statutory floor is in play.
4. **Separate tax from contributions** -- G50/Trésor/DGI debits are IRG (income tax), not social contributions.
5. **Flag for reviewer:** "Regime and base derived from bank statement amounts only. Employment status, sector, and declared income have not been independently verified. Salaried IRG withholding and any sector add-on require confirmation before filing."

## Section 10 -- Reference material

### Contribution rate summary

**Contribution rate summary**

| Regime | Employer | Employee | Total | Base / band | Source |
| --- | --- | --- | --- | --- | --- |
| CNAS (salaried) | 26% | 9% | 35% | gross salary, SNMG floor, no general ceiling | CLEISS |
| CNAS branch total (itemised) | 25% + 0.50% FNPOS | 9% | 34.5% | as above | CLEISS |
| Construction/PW/hydraulics add-on | +0.375% | +0.375% | +0.75% | unemployment branch | CLEISS |
| CASNOS (self-employed) | — | 15% | 15% | 288,000 – 5,760,000 DZD/yr (2026); 240,000 – 4,800,000 (2025) | [CASNOS](https://www.casnos.dz/); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html) |

### Minimum wage (SNMG)

**Minimum wage (SNMG)**

| Period | SNMG (monthly) | Source |
| --- | --- | --- |
| 2024–2025 | 20,000 DZD | `Décret présidentiel n° 21-137` |
| From 1 Jan 2026 | 24,000 DZD (`138.46 DA/hr`, 40h/wk) | `Décret présidentiel n° 26-01` ([JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html) |

### IRG annual brackets (`Art. 104-I CIDTA`, LF 2022 unchanged through 2026)

**IRG annual brackets**

| Annual taxable income (DZD) | Marginal rate | Cumulative tax at top of band |
| --- | --- | --- |
| ≤ 240,000 | 0% | 0 |
| 240,001 – 480,000 | 23% | 55,200 |
| 480,001 – 960,000 | 27% | 184,800 |
| 960,001 – 1,920,000 | 30% | 472,800 |
| 1,920,001 – 3,840,000 | 33% | 1,106,400 |
| > 3,840,000 | 35% | — |

- **Other personal taxes and residency rules** — Monthly taxable salary ≤ 30,000 DZD/month exempt (`Art. 104-II.3.a CIDTA`). Other personal taxes: dividends **10% libératoire** in 2026 (`Art. 11 LF 2026`, [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf)); interest 10% (Sukuk ≥ 5 yrs exempt from 1 Jan 2025 per `Art. 105 LF 2026`); share capital gains **15% libératoire** (**5%** if reinvested by 31 Dec N+1 per `Art. 8 LF 2025`; 20% non-residents); real estate CG 15% (deemed 40% cost fallback per `Art. 9 LF 2026`; 50% sole principal residence relief per `Art. 8 LF 2025`). Residents taxed on worldwide income; non-residents only on Algeria-source income.  _([JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf); [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf))_

### Corporate income tax (IBS) — context only

**Corporate income tax (IBS) rates**  _([AAPI Tax System](https://aapi.dz/en/systeme-fiscal-en/); [Wayback DGI IBS](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-reel/ibs))_

| Activity | IBS rate | Source |
| --- | --- | --- |
| Manufacturing / production | 19% | `Art. 150 CIDTA`; AAPI |
| Building, public works, hydraulics, tourism/thermal | 23% | `Art. 150 CIDTA`; AAPI |
| Other (services / trade) | 26% | `Art. 150 CIDTA`; AAPI |
| Minimum CIT on nil returns | DZD 10,000 | `Art. 356 bis CIDTA` |
| Reduced rate on reinvested manufacturing profits | 10% | `Art. 150 CIDTA` |

- **Finance Law 2025 minimum IFU tax (`Art. 29 LF 2025`)** — Effective **2025**, `Art. 365 bis CIDTA` sets the minimum annual IFU tax at **DZD 30,000** (**DZD 10,000** for auto-entrepreneurs), payable in full by 30 June ([JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)).

### Penalties

**Penalties table**  _([JO N° 72/2004](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf); [CASNOS](https://www.casnos.dz/); [AAPI](https://aapi.dz/en/regimes-sociaux-en/); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

| Penalty | Rate / consequence | Source |
| --- | --- | --- |
| Late CNAS / CASNOS contribution payment | **5% initial surcharge + 1% per month** of delay (*majoration de retard*) | `Art. 24 Loi n° 83-14`; [CASNOS](https://www.casnos.dz/) |
| Late CNAS DAS declaration | **15% of contributions due + 5% per month** (+ DZD 1,000/omitted worker) | `Arts. 16 & 16 bis Loi n° 83-14` (`Loi n° 04-17`) |
| Failure to declare activity (CNAS / CASNOS) | **DZD 5,000 + 20% per month** | `Art. 7 Loi n° 83-14` (`Loi n° 04-17`; AAPI) |
| G50 / IRG salary late filing or payment | **10%** surcharge; **25%** after registered *mise en demeure* (1-month grace) | `Art. 134-2 CIDTA` |
| G29 late filing | **5% of annual payroll** | `Art. 194-8 CIDTA` (`Art. 16 LF 2025`) |

### Worked IRG reconciliation (with 40% abattement on calculated tax)

Annual gross 960,000 DZD (80,000/month). Employee CNAS 9% = 86,400/yr (7,200/mo). IRG taxable base = 960,000 − 86,400 = **873,600 DZD/yr** (72,800/mo).
Scale IRG on 873,600 = 0 (first 240,000) + 23% × (480,000 − 240,000) = 55,200 + 27% × (873,600 − 480,000 = 393,600) = 55,200 + 106,272 = **161,472 DZD/yr** (`13,456/mo`).
Less 40% abattement on calculated tax (`Art. 104-II.3.a CIDTA`), capped at 18,000 DZD/yr (`1,500/mo`): `161,472 − 18,000 = 143,472 DZD/yr` (`11,956/mo`).
Annual net = 960,000 − 86,400 − 143,472 = **730,128 DZD** (`60,844/mo`).

### Test suite

**Test 1:** Salaried, gross 24,000 DZD/month (2026 SNMG floor). -> Employer 26% = 6,240; Employee 9% = 2,160; Total 35% = 8,400. Taxable base = 21,840 ≤ 30,000 ⇒ IRG = 0. Net pay = 24,000 − 2,160 = 21,840.

**Test 2:** Salaried, gross 100,000 DZD/month. -> Employer 26% = 26,000; Employee 9% = 9,000; Total 35% = 35,000. (Branch check: employer 25% + 0.50% FNPOS reconciles to 25.5%; headline 26%.)

**Test 3:** CASNOS, declared income 600,000 DZD/yr (2026). -> 15% × 600,000 = 90,000 (45,000 insurance + 45,000 retirement). Inside 2026 band 288,000–5,760,000.

**Test 4:** CASNOS, declared income 100,000 DZD/yr (below 2026 floor). -> floored at 288,000; 15% × 288,000 = **43,200** minimum (2025 floor: 240,000 × 15% = 36,000).

**Test 5:** CASNOS, declared income 7,000,000 DZD/yr (above 2026 ceiling). -> capped at 5,760,000; 15% × 5,760,000 = **864,000** maximum (2025 cap: 4,800,000 × 15% = 720,000).

**Test 6:** Salaried, annual gross 960,000 DZD (80,000/mo), resident. -> Employee CNAS 9% = 86,400; IRG base = 873,600; scale IRG = 161,472; less 40% abattement capped at 18,000 = **143,472**; annual net = **730,128**.

**Test 7:** Construction-sector salaried, gross 50,000 DZD/month. -> Standard employer 26% = 13,000 PLUS 0.375% add-on = 187.50, employer total 13,187.50; employee 9% = 4,500 (+ 0.375% = 187.50 CACOBATPH).

**Test 8:** CNAS monthly debit observed = 8,400 DZD, single 2026 SNMG employee. -> 8,400 / 0.35 = 24,000 implied gross base (2026 SNMG floor). Reconciles.

```oa-check
name: DZ 2026 CASNOS floor and ceiling at SNMG 24,000 DA/month
inputs:
  snmg_2026: 24000
  casnos_rate: 15
  declared_low: 100000
  declared_high: 7000000
steps:
  - floor_base: snmg_2026 * 12
  - ceil_base: floor_base * 20
  - low_base: clamp(declared_low, floor_base, ceil_base)
  - high_base: clamp(declared_high, floor_base, ceil_base)
  - low_contrib: pct(low_base, casnos_rate)
  - high_contrib: pct(high_base, casnos_rate)
expected:
  floor_base: 288000
  ceil_base: 5760000
  low_contrib: 43200
  high_contrib: 864000
```

```oa-check
name: DZ CNAS salaried contribution and annual IRG reconciliation at 80,000 DA/month
inputs:
  gross_yr: 960000
  er_rate: 26
  ee_rate: 9
  band3_rate: 27
  band3_subtract: 74400
  abat_yr_cap: 18000
steps:
  - cnas_er: pct(gross_yr, er_rate)
  - cnas_ee: pct(gross_yr, ee_rate)
  - irg_base: gross_yr - cnas_ee
  - scale_irg: pct(irg_base, band3_rate) - band3_subtract
  - irg_due: scale_irg - abat_yr_cap
  - net_yr: gross_yr - cnas_ee - irg_due
expected:
  cnas_er: 249600
  cnas_ee: 86400
  irg_base: 873600
  scale_irg: 161472
  irg_due: 143472
  net_yr: 730128
```

### Prohibitions

- NEVER compute contributions without first establishing whether the client is salaried (CNAS) or self-employed (CASNOS) — the regimes differ entirely.
- NEVER apply a general earnings ceiling to salaried CNAS — none applies ([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)).
- NEVER omit the 0.375% sector add-on for construction/public works/hydraulics without confirming the sector.
- NEVER apply the raw annual IRG table without applying the 40% abattement **on the calculated tax** (`12,000–18,000 DZD/yr`) and checking the `30,000 DZD/month` exemption and `2ème abattement`.
- NEVER tell a self-employed client they owe contributions below the CASNOS floor (`288,000 DZD` base / `43,200 DZD` min for 2026; `240,000 DZD` / `36,000 DZD` for 2025).
- NEVER conflate CNAS/CASNOS (social contribution) with G50/IRG (income tax) — they go to different authorities.
- NEVER quantify contribution or tax arrears/penalties without an official CNAS/CASNOS or DGI statement — escalate.
- NEVER mix tax years' SNMG figures — `20,000 DZD` applies through 2025; `24,000 DZD` from 1 Jan 2026.
- NEVER present figures as definitive — this is a Tier 2 skill pending warranted-accountant sign-off.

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
