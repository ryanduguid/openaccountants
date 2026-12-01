---
name: cameroon-social-contributions
description: Use this skill whenever asked about Cameroon (CM) social security contributions (CNPS), payroll-linked levies, or personal income tax on salaries. Trigger on phrases like "CNPS contributions", "Cameroon social security", "how much CNPS do I pay", "pension vieillesse", "prestations familiales", "risques professionnels", "Cameroon payroll tax", "Crédit Foncier CFC", "Fonds National de l'Emploi FNE", "Cameroon PIT", "IRPP Cameroun", "centimes additionnels communaux CAC", "Cameroon PAYE", "Cameroon expatriate tax domicile", or any question about Cameroon employer/employee contribution computation. Also trigger when classifying bank statement transactions that relate to CNPS debits, DGI/impôts payments, CFC or FNE remittances from Afriland, SGBC, BICEC, Ecobank, UBA Cameroon, or other Cameroonian banks. This skill covers CNPS pension/family/occupational-risk rates, the XAF 750,000 monthly ceiling, CFC and FNE payroll levies, the 10%/15%/25%/35% PIT scale (and the 11%/16.5%/27.5%/38.5% effective rates with the 10% CAC surcharge), local council/audiovisual levies, monthly remittance deadlines, registration, penalties, bank statement classification, and edge cases. ALWAYS read this skill before touching any Cameroon payroll or contribution work.
version: 0.5
jurisdiction: CM
tax_year: 2025
last_updated: 2026-11-28
reviewed_by: Nkinyam Courage Ndasi
review_status: pending_review
depends_on:
  - social-contributions-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Cameroon Social Security Contributions (CNPS) & Payroll

## Cameroon Social Security Contributions (CNPS) & Payroll Skill v0.5

> **Source-cited draft (tier 2), not accountant-reviewed.** On 2026-06-21 Nkinyam Courage Ndasi checked the rates, thresholds and deadlines listed for this guide against the cited authorities; the corrections of that fact check are in the sections below with their sources (the separate "Verified rates & thresholds" list that carried them was folded into the body on 2026-09-29). It was a check of listed facts, not a sign-off on the guide: no reviewer sign-off is recorded in the frontmatter, the guide is not on the roster in `PARTNERS.md`, and `review_status` is `pending_review`. Items the check flagged for clarification remain marked in the text.

## Section 1 -- Quick reference

**Read this whole section before computing or classifying anything.**

**Quick reference field table**

**Quick reference field table**

| Field | Value |
| --- | --- |
| Country | Republic of Cameroon |
| Currency | Central African CFA franc (XAF / FCFA) -- XAF only |
| Tax Authority | Direction Générale des Impôts (DGI), under MINFI |
| Social Security Authority | Caisse Nationale de Prévoyance Sociale (CNPS) |
| Primary Social Legislation | CNPS regime (pension, family allowances, occupational risks) [CLEISS regime page] |
| Primary Tax Legislation | Code Général des Impôts (CGI) / General Tax Code [MINFI] |
| Employee social rate | 4.20% (pension branch only) [CLEISS cotisations] |
| Employer social rate (CNPS) | 12.95%–15.20% depending on risk class [CLEISS; secondary summary] |
| Contribution ceiling (pension + family) | XAF 750,000/month (XAF 9,000,000/year) [CLEISS] |
| Occupational-risk base | Full salary, no ceiling [CLEISS] |
| Housing fund (CFC) | Employee 1.0% / Employer 1.5% of taxable salary [secondary summary, Other taxes] |
| Employment fund (FNE) | Employer 1.0% of taxable salary [secondary summary, Other taxes] |
| PIT base scale | 10% / 15% / 25% / 35% [MINFI] |
| PIT effective (incl. 10% CAC) | 11% / 16.5% / 27.5% / 38.5% [secondary summary] |
| PIT exemption threshold | Salaries ≥ XAF 62,000/month are taxed at source [MINFI] |
| Payment frequency | Monthly (PAYE + CNPS) |
| Monthly deadline | 15th of the month following the salary month [MINFI; secondary summary] |
| Minimum wage (SMIG, non-agricultural) | XAF 60,000/month [CLEISS; widely cited 2025/2026] |
| Tax year | Calendar year ending 31 December |
| Validated by | Verified by Nkinyam Courage Ndasi (3472800) on 2026-06-21 |
| Validation date | Verified by Nkinyam Courage Ndasi (3472800) on 2026-06-21 |

**CNPS branch overview (2025)**  _(CLEISS)_

| Branch | Employee | Employer | Ceiling |
| --- | --- | --- | --- |
| Old-age / invalidity / death pension (vieillesse-invalidité-décès) | 4.20% | 4.20% | XAF 750,000/mo [CLEISS] |
| Family allowances (prestations familiales), general regime | 0% | 7.00% | XAF 750,000/mo [CLEISS] |
| Occupational risks (risques professionnels) | 0% | 1.75% / 2.50% / 5.00% by risk class | full salary [CLEISS] |
| **CNPS totals (min risk 1.75%)** | **4.20%** | **12.95%** | mixed |
| **CNPS totals (max risk 5.00%)** | **4.20%** | **16.20%** | mixed |

*Arithmetic check (employer, min risk): 7.00 + 4.20 + 1.75 = 12.95%. (max risk): 7.00 + 4.20 + 5.00 = 16.20%.*

> Note: research notes cite an employer band of "~12.95%–15.20%". The 15.20% figure appears to combine 7% + 4.2% + 2.5% (mid risk) + 1.5% CFC, mixing CNPS and the housing fund. Computed CNPS-only employer totals are 12.95% (min), 13.70% (mid 2.50%), 16.20% (max 5.00%). CLEISS's table at 1 January 2024 confirms the branch rates (family allowances 7%, pension 4.20% each side, work injury 1.75%, 2.50% or 5% by risk class), so the CNPS-only employer band is 12.95% to 16.20% and the 15.20% headline is the mid-risk CNPS total plus the 1.5% CFC housing fund ([CLEISS, Les cotisations au Cameroun](https://www.cleiss.fr/docs/cotisations/cameroun.html)).

**Family-allowance rate variants (replace the 7.00% general regime) [CLEISS]**  _(CLEISS)_

| Regime | Family-allowance employer rate |
| --- | --- |
| General | 7.00% |
| Agricultural workers | 5.65% |
| Private-education staff | 3.70% |

**Other mandatory payroll levies (not CNPS)**  _(secondary summary, Other taxes)_

| Levy | Employee | Employer | Source |
| --- | --- | --- | --- |
| Housing fund — Crédit Foncier du Cameroun (CFC) | 1.0% | 1.5% | secondary summary, Other taxes |
| National Employment Fund (FNE) | 0% | 1.0% | secondary summary, Other taxes |

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown risk class | Apply minimum 1.75% occupational-risk rate; flag for reviewer |
| Unknown regime (general vs agricultural vs education) | Assume general regime (7% family allowance) |
| Salary above ceiling, ceiling treatment unclear | Cap pension + family base at XAF 750,000/mo; apply risk on full salary [CLEISS] |
| Unknown whether worker is salaried | Treat as salaried; do not apply minimum-tax/turnover rules |
| Unknown CAC applicability | Apply the 10% CAC surcharge (effective rates) and flag |
| Ambiguous DGI vs CNPS debit | Classify per reference; if unclear, flag for reviewer |

## Section 2 -- Required inputs and refusal catalogue

### Required inputs

**Minimum viable** -- gross monthly taxable salary and whether the worker is salaried (employee) vs self-employed/voluntary insured. Without gross salary, STOP. Do not compute contributions.

**Recommended** -- the enterprise's CNPS occupational-risk classification (1.75% / 2.50% / 5.00%), the applicable family-allowance regime (general / agricultural / private-education), and the employee's CNPS registration status.

**Ideal** -- the employer's CNPS DIPE / récapitulatif, monthly DGI payroll returns, bank statements showing CNPS, DGI, CFC and FNE remittances, and residence/days-present information for any foreign national.

### Refusal catalogue

- **R-CM-SOC-1 -- Gross salary unknown** — Trigger: gross monthly taxable salary not provided. Message: "Gross monthly taxable salary is mandatory. CNPS and PIT both depend on it (with a XAF 750,000/month ceiling on the pension and family branches). Cannot proceed without it."
- **R-CM-SOC-2 -- Occupational-risk class unknown for a precise employer figure** — Trigger: a precise employer total is requested but the enterprise risk classification (1.75% / 2.50% / 5.00%) is unknown. Message: "Employer occupational-risk rate depends on the enterprise's CNPS risk classification. I will use the minimum 1.75% as a conservative default and flag it; the exact rate must be confirmed against the CNPS notification before filing."
- **R-CM-SOC-3 -- Self-employed / voluntary insured** — Trigger: the person is a voluntary/self-insured contributor rather than a salaried employee. Message: "Voluntary insured persons contribute 8.40% of declared income to the pension branch [CLEISS], but declared-income rules and eligibility require CNPS confirmation. Escalate to a Cameroon-qualified accountant."  _(CLEISS)_
- **R-CM-SOC-4 -- Penalty / arrears quantification** — Trigger: client has unpaid CNPS or PIT and asks for the arrears figure. Message: "For PIT and other spontaneous-payment taxes, late declaration or payment carries a 10% per month penalty capped at 30% of the principal plus late interest of 1.5% per month (CGI, Livre des procédures fiscales art. L 106, 2022 consolidated edition); interest on reassessed amounts is capped at 50% (art. L 95 and L 98). CNPS arrears follow CNPS rules, which are not in the CGI [RESEARCH GAP — CNPS penalty schedule not verified]. Do not quantify arrears without official DGI/CNPS statements. Escalate to a Cameroon-qualified accountant."
- **R-CM-SOC-5 — Expatriate residence determination.** Refer actual fiscal domicile and treaty questions for local review. Article 25 considers home or principal stay, non-incidental professional activity and the centre of economic interests. Tax treatment for state agents posted abroad has a separate rule. [2026 General Tax Code art 25](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=58).

## Section 3 -- Payment pattern library

Deterministic pre-classifier for bank statement transactions related to Cameroon payroll, social security, and tax. When a transaction matches a pattern below, apply the treatment directly. Match by case-insensitive substring on the counterparty/reference as it appears in the statement. CNPS, CFC, FNE, and PIT remittances are statutory obligations -- EXCLUDE them from any business revenue/expense or VAT (TVA) supply classification.

### 3.1 CNPS social security debits

**CNPS social security debits table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CNPS, CAISSE NATIONALE DE PREVOYANCE | EXCLUDE -- CNPS remittance | Monthly social contributions |
| PREVOYANCE SOCIALE, COTISATION CNPS | EXCLUDE -- CNPS remittance | Same |
| PENSION, VIEILLESSE, INVALIDITE | EXCLUDE -- CNPS pension branch | Pension contribution |
| PRESTATIONS FAMILIALES, ALLOCATIONS FAMILIALES | EXCLUDE -- CNPS family branch | Family allowances |
| RISQUES PROFESSIONNELS, ACCIDENT TRAVAIL | EXCLUDE -- CNPS risk branch | Occupational risk |

### 3.2 DGI / income-tax and PAYE debits (NOT CNPS)

**DGI/PAYE debits table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| DGI, IMPOTS, DIRECTION GENERALE DES IMPOTS | EXCLUDE -- tax remittance, not CNPS | PIT/IRPP and other taxes |
| IRPP, IR SALAIRES, PRECOMPTE | EXCLUDE -- PIT withholding | PAYE on salaries |
| TVA, TAXE VALEUR AJOUTEE | EXCLUDE -- VAT remittance | Not a contribution |
| CAC, CENTIMES ADDITIONNELS | EXCLUDE -- council surcharge on PIT | Part of PIT effective rate |

### 3.3 Other mandatory payroll levies

**Other mandatory payroll levies table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CFC, CREDIT FONCIER | EXCLUDE -- housing fund levy | 1% employee / 1.5% employer |
| FNE, FONDS NATIONAL EMPLOI | EXCLUDE -- employment fund levy | 1% employer |
| TAXE COMMUNALE, TAXE DEVELOPPEMENT LOCAL | EXCLUDE -- local council tax | Banded by monthly salary from XAF 62,000, up to XAF 2,500/mo (bands in `cameroon-payroll` §3) |
| RAV, REDEVANCE AUDIOVISUELLE, CRTV | EXCLUDE -- audiovisual royalty | Banded by monthly salary above XAF 50,000, up to XAF 13,000/mo (bands in `cameroon-payroll` §3) |

### 3.4 Salary and payroll (exclude from contribution classification)

**Salary and payroll table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALAIRE, PAIE, VIREMENT SALAIRE (outgoing) | EXCLUDE -- payroll expense | Net pay to employee; not a contribution |
| SALAIRE, PAIE (incoming) | EXCLUDE -- employment income received | Not a contribution |

### 3.5 Benefits received (not contributions)

**Benefits received table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| PENSION CNPS, RENTE, PENSION VIEILLESSE (credit) | EXCLUDE -- pension income received | Benefit, not a contribution paid |
| ALLOCATION FAMILIALE (credit) | EXCLUDE -- family benefit received | Not a contribution |

## Section 4 -- Worked examples

Bank statement classifications and computations for a hypothetical Cameroonian employer (general regime, minimum 1.75% risk class) and its salaried staff. All figures in XAF.

### Example 1 -- Employee earning below the ceiling (XAF 300,000/mo)

**Input line:**
`15.02.2025 ; CNPS COTISATION JANVIER ; DEBIT ; PENSION SALARIE ; -12 600 ; XAF`

**Reasoning:**
Salary XAF 300,000 < XAF 750,000 ceiling, so the full salary is the pension/family base. Employee pension = 300,000 × 4.20% = **XAF 12,600**. The debit matches "CNPS COTISATION" (pattern 3.1). This is the employee pension share withheld and remitted.

Employer side (same month, same employee):
- Pension 4.20% × 300,000 = 12,600
- Family 7.00% × 300,000 = 21,000
- Risk 1.75% × 300,000 = 5,250
- CNPS employer subtotal = **XAF 38,850** (= 12.95% × 300,000) ✓
- CFC employer 1.5% × 300,000 = 4,500; FNE 1.0% × 300,000 = 3,000
- CFC employee 1.0% × 300,000 = 3,000

**Classification:** EXCLUDE from VAT/revenue -- CNPS statutory remittance.

### Example 2 -- Employee above the ceiling (XAF 1,200,000/mo)

**Input line:**
`15.04.2025 ; CNPS PREVOYANCE SOCIALE ; DEBIT ; PENSION PLAFONNE ; -31 500 ; XAF`

**Reasoning:**
Salary XAF 1,200,000 > XAF 750,000 ceiling. Pension and family branches are capped at the ceiling; the occupational-risk branch uses the full salary (no ceiling) [CLEISS].
- Employee pension = 750,000 × 4.20% = **XAF 31,500** (capped). ✓ matches the debit.
- Employer pension = 750,000 × 4.20% = 31,500
- Employer family = 750,000 × 7.00% = 52,500
- Employer risk = 1,200,000 × 1.75% = 21,000 (full salary)
- CNPS employer subtotal = 31,500 + 52,500 + 21,000 = **XAF 105,000**

**Classification:** EXCLUDE -- CNPS remittance (ceiling applied to pension/family, full salary for risk).

### Example 3 -- PIT (IRPP) withholding, not CNPS

**Input line:**
`15.03.2025 ; DGI IMPOTS IRPP SALAIRES ; DEBIT ; PRECOMPTE FEVRIER ; -45 000 ; XAF`

**Reasoning:**
Matches "DGI IMPOTS IRPP" (pattern 3.2). This is PIT withheld on salaries (PAYE), remitted to the DGI -- NOT a CNPS contribution. Exclude from VAT/revenue. Do not classify as social security.

**Classification:** EXCLUDE -- PIT (IRPP) remittance to DGI. NOT CNPS.

### Example 4 -- CFC housing-fund and FNE levies

**Input line:**
`15.05.2025 ; CREDIT FONCIER CFC + FNE ; DEBIT ; AVRIL 2025 ; -9 000 ; XAF`

**Reasoning:**
Matches "CREDIT FONCIER CFC" and "FNE" (pattern 3.3). For an employee on XAF 300,000:
- CFC employer 1.5% × 300,000 = 4,500
- FNE employer 1.0% × 300,000 = 3,000
- (CFC employee 1.0% × 300,000 = 3,000 is withheld separately, not in this XAF 9,000 employer remittance: 4,500 + 3,000 = 7,500; with the employee CFC 1,500 share rounding, see note.)

[RESEARCH GAP — reviewer to confirm whether CFC employee and employer shares are remitted together or separately on local returns; example amounts illustrate rate application only.]

**Classification:** EXCLUDE -- statutory payroll levies (housing fund + employment fund).

### Example 5 -- PIT computation on a XAF 500,000/mo salary (annualised)

**Reasoning (PIT base, per MINFI/the secondary summary standard payroll computation):**
Gross annual salary = 500,000 × 12 = XAF 6,000,000.
- Less 4.20% CNPS employee (pension) deductible. Pension base capped at 750,000/mo > 500,000, so full salary: 6,000,000 × 4.20% = 252,000.
- Less 30% professional-expense abatement on salary [secondary summary]: 6,000,000 × 30% = 1,800,000.
- Less standard deduction XAF 500,000 [MINFI].

Net taxable income = 6,000,000 − 252,000 − 1,800,000 − 500,000 = **XAF 3,448,000**, rounded down to nearest thousand = XAF 3,448,000.

Apply base scale (10/15/25/35):
- 0 – 2,000,000 @ 10% = 200,000
- 2,000,001 – 3,000,000 @ 15% = 150,000 (cumulative 350,000)
- 3,000,001 – 3,448,000 @ 25% = 448,000 × 25% = 112,000

Base PIT = 200,000 + 150,000 + 112,000 = **XAF 462,000**.
With 10% CAC surcharge: 462,000 × 1.10 = **XAF 508,200** annual PIT (effective).

*Cross-check via effective rates (11/16.5/27.5): 2,000,000×11% = 220,000; 1,000,000×16.5% = 165,000; 448,000×27.5% = 123,200; total = 508,200. ✓*

**Classification:** Computation only -- PIT withheld monthly and remitted to DGI by the 15th of the following month.

### Example 6 -- Salary below the PIT exemption threshold

**Input line:**
`28.02.2025 ; VIREMENT SALAIRE ; DEBIT ; PAIE FEVRIER ; -55 000 ; XAF`

**Reasoning:**
Gross salary XAF 55,000/month < XAF 62,000/month exemption threshold [MINFI], so no PIT is deducted at source. CNPS pension (4.20% × 55,000 = XAF 2,310 employee) and employer branches still apply -- the exemption is PIT-only, not a contribution exemption. Note XAF 55,000 is below the XAF 60,000 SMIG; flag the underpayment for reviewer.

**Classification:** EXCLUDE -- net salary payment. No PIT; CNPS still due. Flag sub-SMIG wage.

## Section 5 -- Tier 1 rules

Apply exactly as written when data is clear and inputs are available.

### Rule 1 -- CNPS employee contribution

- **Employee CNPS formula** — Employee CNPS = min(gross_salary, 750,000) × 4.20%   [pension branch only]  _(CLEISS)_
- **Employee contribution scope** — Employees contribute to the pension branch only; family allowances and occupational risks are employer-borne  _(CLEISS)_

### Rule 2 -- CNPS employer contribution

- **Employer CNPS formula** — Employer CNPS = min(gross, 750,000) × 4.20%   (pension) + min(gross, 750,000) × FAM%     (family: 7.00% general / 5.65% agric / 3.70% educ) + gross × RISK%                   (risk: 1.75% / 2.50% / 5.00%, no ceiling)  _(CLEISS; secondary summary)_
- **General-regime minimum-risk employer total** — 12.95% (mixed base)  _(CLEISS; secondary summary)_

### Rule 3 -- The XAF 750,000/month ceiling

- **Ceiling rule** — Pension and family branches are capped at XAF 750,000/month (XAF 9,000,000/year). The occupational-risk branch is assessed on the full salary with no ceiling.  _(CLEISS)_

### Rule 4 -- CFC and FNE levies

- **CFC and FNE levy rule** — CFC (housing fund): employee 1.0% + employer 1.5% of taxable salary. FNE (employment fund): employer 1.0% of taxable salary. [RESEARCH GAP — reviewer to confirm whether the CFC/FNE base is itself capped; secondary summary, states "taxable salary" without a stated cap.]  _(secondary summary, Other taxes)_

### Rule 5 -- PIT scale (base vs effective)

Base statutory scale (MINFI): 10% / 15% / 25% / 35%. The secondary summary effective rates include the 10% CAC surcharge: 11% / 16.5% / 27.5% / 38.5% (base × 1.10).

**PIT scale table**

| Net income (XAF) | Base rate | Effective (incl. CAC) | Cumulative base tax at top of band |
| --- | --- | --- | --- |
| 0 – 2,000,000 | 10% | 11% | 200,000 |
| 2,000,001 – 3,000,000 | 15% | 16.5% | 350,000 |
| 3,000,001 – 5,000,000 | 25% | 27.5% | 850,000 |
| Over 5,000,000 | 35% | 38.5% | — |

*Cumulative check: 2,000,000×10% = 200,000; +1,000,000×15% = 150,000 → 350,000; +2,000,000×25% = 500,000 → 850,000. ✓*

### Rule 6 -- PIT taxable base

- **PIT taxable base formula** — Net salary base = gross − 4.20% CNPS employee − 30% professional-expense abatement − XAF 500,000 standard deduction; round down to the nearest XAF 1,000  _(MINFI; secondary summary)_

### Rule 7 -- PIT exemption floor

- **PIT exemption floor rule** — Only salaries ≥ XAF 62,000/month are subject to PIT deduction at source; below this, exempt from PIT (not from CNPS)  _(MINFI)_

### Rule 8 -- Local payroll levies

- **Local development tax (taxe communale)** — banded by monthly salary from XAF 62,000 (250/month) to above 500,000 (2,500/month); the band table is in `cameroon-payroll` §3 (the reviewer's table of 2026-06-21; secondary summary, gives the top band, rounded to ~2,520)  _(cameroon-payroll §3; secondary summary)_
- **Audiovisual royalty (RAV/CRTV)** — banded by monthly salary from XAF 50,001 (750/month) to above 1,000,000 (13,000/month); the band table is in `cameroon-payroll` §3  _(cameroon-payroll §3; secondary summary, for the top band)_

### Rule 9 -- Monthly remittance

- **Monthly remittance rule** — PIT and CNPS for a salary month are remitted (and the monthly return filed) by the 15th of the following month  _(MINFI; secondary summary)_

### Rule 10 -- Registration

- **Registration rule** — Employers must register with CNPS and obtain an employer number; employees are registered as *assurés obligatoires*. Registration is mandatory from the first employee — no de-minimis headcount threshold found. [RESEARCH GAP — no numeric registration threshold confirmed.]  _(CNPS)_

### Rule 11 -- Voluntary insured persons

- **Voluntary insured contribution rule** — Voluntary/self-insured contributors pay 8.40% of declared income to the pension branch. This is outside standard salaried payroll — see Refusal R-CM-SOC-3.  _(CLEISS)_

### Rule 12 -- Non-salary income rates

- **Non-salary income rates rule** — Income from stocks and shares is taxed at an overall 16.5%; other (non-salary) activity income at 33%. These are out of scope for the salaried-payroll path but noted for classification.  _(secondary summary)_

## Section 6 -- Tier 2 catalogue

Flag these for reviewer confirmation when data is ambiguous.

### T2-1 -- Occupational-risk classification

- **T2-1** — Trigger: the enterprise risk rate (1.75% / 2.50% / 5.00%) is not on file. Issue: employer total swings materially with the risk class. Action: apply 1.75% as a conservative default; flag for reviewer to confirm against the CNPS notification.

### T2-2 -- Special family-allowance regime

- **T2-2** — Trigger: employer is agricultural or a private-education establishment. Issue: family-allowance rate is 5.65% (agric) or 3.70% (educ), not 7% [CLEISS]. Action: flag; confirm the regime before computing employer cost.  _(CLEISS)_

### T2-3 -- CAC surcharge applicability

- **T2-3** — Trigger: uncertainty whether the 10% CAC applies to a given PIT computation. Issue: the CAC mechanism is reconciled from MINFI base rates vs the secondary summary effective rates, not stated verbatim on a single official page [RESEARCH GAP]. Action: apply the effective (11/16.5/27.5/38.5) rates by default; flag for reviewer to confirm CAC treatment.

### T2-4 — Expatriate fiscal domicile

- **T2-4.** When a foreign national’s tax domicile is unclear, record the domestic connections and relevant treaty before referring the case. Day counts may matter under a treaty. [2026 General Tax Code art 25](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=58).

### T2-5 -- Salary above the ceiling

- **T2-5** — Trigger: salary > XAF 750,000/month. Issue: pension/family capped at the ceiling; risk on full salary. Some EOR guides incorrectly cap all branches [RESEARCH GAP — CLEISS treated as authoritative]. Action: apply CLEISS treatment (full salary for risk); flag if a source disagrees.

### T2-6 -- Arrears / penalties

- **T2-6** — Trigger: unpaid CNPS or PIT. Issue: for PIT, late declaration or payment of a spontaneous-payment tax carries 10% per month capped at 30% plus 1.5% per month interest (art. L 106); interest on reassessments is 1.5% per month capped at 50% (art. L 95 and L 98); understatement penalties are 30%, 100% or 150% for good faith, bad faith or fraud (art. L 96); no return after a formal notice means taxation d'office plus 100%, 150% on recidivism (art. L 97); all from the CGI 2022 consolidated edition. CNPS arrears follow CNPS rules [RESEARCH GAP — CNPS penalty schedule not verified]. Action: do not quantify without official statements. Escalate to a qualified accountant.

### T2-7 -- Sub-SMIG wages

- **T2-7** — Trigger: gross salary < XAF 60,000/month (non-agricultural). Issue: below the headline SMIG [CLEISS; widely cited]. Action: flag the underpayment; confirm the current decree (SMIG confirmed to 2023, cited as current — [RESEARCH GAP]).  _(CLEISS)_

## Section 7 -- Excel working paper template

```
CAMEROON PAYROLL / CNPS COMPUTATION -- WORKING PAPER
Client/Employer: [name]            CNPS employer no: [____]
Tax Year: [year]                   Prepared: [date]

INPUT DATA
  Employee name:                   [____]
  Gross monthly salary (XAF):      [____]
  Risk class (1.75/2.50/5.00%):    [____]
  Family regime (gen/agric/educ):  [____]
  Fiscal domicile confirmed:        [YES/NO]

CONTRIBUTION BASES
  Pension/family base (min(gross,750,000)):  XAF [____]
  Risk base (full gross):                    XAF [____]

EMPLOYEE CONTRIBUTIONS
  Pension 4.20% × capped base:     XAF [____]
  CFC 1.00% × taxable salary:      XAF [____]
  Employee total:                  XAF [____]

EMPLOYER CONTRIBUTIONS
  Pension 4.20% × capped base:     XAF [____]
  Family [7.00/5.65/3.70]% × capped base: XAF [____]
  Risk [1.75/2.50/5.00]% × full salary:   XAF [____]
  CFC 1.50% × taxable salary:      XAF [____]
  FNE 1.00% × taxable salary:      XAF [____]
  Employer total:                  XAF [____]

PIT (IRPP) COMPUTATION (if gross ≥ 62,000/mo)
  Annual gross:                    XAF [____]
  Less CNPS 4.20% (deductible):    XAF [____]
  Less 30% professional abatement: XAF [____]
  Less standard deduction 500,000: XAF [____]
  Net taxable (round down 1,000):  XAF [____]
  Base PIT (10/15/25/35 scale):    XAF [____]
  + 10% CAC surcharge:             XAF [____]
  PIT effective (annual):          XAF [____]
  PIT per month:                   XAF [____]

LOCAL LEVIES (banded)
  Taxe communale (≤2,500/mo):      XAF [____]
  RAV/CRTV (≤13,000):              XAF [____]

REMITTANCE
  Due by 15th of following month.

REVIEWER FLAGS / DEFAULTS APPLIED
  [List Tier 2 flags + RESEARCH GAPs here]
```

## Section 8 -- Bank statement reading guide

### How payroll debits appear on Cameroonian bank statements

Common banks: Afriland First Bank, SGBC (Société Générale Cameroun), BICEC, Ecobank Cameroun, UBA Cameroun, Commercial Bank of Cameroon.

**CNPS remittances:**
- Description: "CNPS", "CAISSE NATIONALE DE PREVOYANCE", "COTISATION CNPS", "PREVOYANCE SOCIALE"
- Timing: monthly, around or before the 15th of the following month
- Amount: employee 4.20% (pension) + employer branches; large employers remit a consolidated figure

**DGI / tax remittances:**
- Description: "DGI", "IMPOTS", "IRPP", "PRECOMPTE", "TVA"
- Timing: monthly, by the 15th
- These are tax, NOT CNPS — do not classify as social security

**CFC / FNE levies:**
- Description: "CREDIT FONCIER", "CFC", "FNE", "FONDS NATIONAL EMPLOI"

**Key identification tips:**
1. CNPS/DGI/CFC/FNE debits are outgoing (DEBIT), never credits.
2. They recur monthly with amounts proportional to the payroll.
3. Do not confuse CNPS (social security) with DGI/IRPP (income tax) — both are statutory but separate.
4. Inbound CNPS credits are benefits received (pension, family allowance), not contributions paid.
5. Amounts are in XAF (FCFA); no decimal sub-unit is used in practice.

## Section 9 -- Onboarding fallback

If the client provides only a bank statement and no other information:

1. **Scan for CNPS debits** — identify outgoing payments matching Section 3.1.
2. **Separate CNPS from DGI/CFC/FNE** — use the reference text per Sections 3.2–3.3.
3. **Reverse-engineer the salary base where possible:**
   - Employee pension debit ÷ 4.20% ≈ capped salary base (max XAF 750,000).
   - If the implied base hits XAF 750,000 exactly, salary is at or above the ceiling.
4. **Flag for reviewer:** "Contribution classification derived from bank statement amounts only. Risk class, family regime, and residence status have not been verified. Reviewer must confirm before filing CNPS/DGI returns."

## Section 10 -- Reference material

**Section 10 heading**

### Contribution summary (2025, general regime)

**Contribution summary (2025, general regime)**  _(CLEISS / the secondary summary / computed)_

| Item | Employee | Employer (min risk) | Base | Source |
| --- | --- | --- | --- | --- |
| Pension | 4.20% | 4.20% | min(gross, 750,000) | CLEISS |
| Family allowances | 0% | 7.00% | min(gross, 750,000) | CLEISS |
| Occupational risks | 0% | 1.75% / 2.50% / 5.00% | full gross | CLEISS |
| CFC (housing) | 1.00% | 1.50% | taxable salary | secondary summary |
| FNE (employment) | 0% | 1.00% | taxable salary | secondary summary |
| **Social total (min risk)** | **5.20%** | **15.45%** | mixed | computed |

*Arithmetic check: employee 4.20 + 1.00 (CFC) = 5.20%. Employer 4.20 + 7.00 + 1.75 + 1.50 + 1.00 = 15.45%.* ✓

### PIT scale (2025)

**PIT scale (2025)**  _(MINFI)_

| Net income (XAF) | Base rate | Effective (incl. 10% CAC) | Source |
| --- | --- | --- | --- |
| 0 – 2,000,000 | 10% | 11% | MINFI |
| 2,000,001 – 3,000,000 | 15% | 16.5% | MINFI |
| 3,000,001 – 5,000,000 | 25% | 27.5% | MINFI |
| Over 5,000,000 | 35% | 38.5% | MINFI |

- **PIT deductions** — PIT deductions: 4.20% CNPS, 30% professional abatement, XAF 500,000 standard deduction.  _(MINFI)_
- **PIT exemption threshold** — Exemption: salaries < XAF 62,000/mo  _(MINFI)_
- **Other income rates** — Stocks/shares income 16.5%; other activity income 33%  _(secondary summary)_

### Thresholds and figures

**Thresholds and figures**  _(CLEISS / MINFI)_

| Item | Value | Source |
| --- | --- | --- |
| Pension/family ceiling | XAF 750,000/mo (9,000,000/yr) | CLEISS |
| PIT exemption floor | XAF 62,000/mo | MINFI |
| Standard deduction | XAF 500,000 | MINFI |
| Professional abatement | 30% | secondary summary |
| SMIG (non-agricultural) | XAF 60,000/mo | CLEISS (confirmed 2023, cited current) |
| SMIG (agricultural) | XAF 45,000/mo | CLEISS |
| Taxe communale max | XAF 2,500/mo (salary > 500,000; bands from 62,000 in `cameroon-payroll` §3) | Reviewed table (2026-06-21); secondary summary, for the top band |
| RAV/CRTV max | XAF 13,000/mo (gross > 1,000,000; bands from 50,001 in `cameroon-payroll` §3) | Reviewed table (2026-06-21); secondary summary, for the top band |
| Voluntary insured rate | 8.40% of declared income | CLEISS |
| Record retention | 10 years | secondary summary |

### Filing deadlines

**Filing deadlines**  _(MINFI)_

| Filing | Deadline | Source |
| --- | --- | --- |
| Monthly PAYE + CNPS | 15th of following month | MINFI |
| Employer annual income summary (DIPE / récapitulatif) | 15 March | secondary summary |
| Annual income summary for specified senior public figures and public or parapublic employees | 31 July ordinarily | [2026 General Tax Code art 74 bis](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=74) |
| Annual income summary for employees of private taxpayers under the large, medium and specialised units | 30 September | [2026 General Tax Code art 74 bis](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=74) |
| Annual income summary for other individuals | 31 October | [2026 General Tax Code art 74 bis](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=74) |
| Annual adjustment — Large Taxpayers' Unit | 15 March | secondary summary |
| Annual adjustment — Medium & Specialized Tax Centres | 15 April | secondary summary |
| Annual adjustment — Divisional Tax Centres | 15 May | secondary summary |

For the 2025 return, the Ministry of Finance moved the 31 July 2026 deadline for that cohort to 31 August 2026. The extension covered IRPP and property tax (TPF). Check the applicable DGI notices and non-working-day rules for other cases. [DGI 2026 extension notice](https://www.impots.cm/fr/actualites/prorogation-darpp).

### Penalties

Tax penalties below are confirmed against the CGI, Livre des procédures fiscales, art. L 95 to L 98 and L 106, in the 2022 consolidated edition, the latest full edition the DGI publishes online (https://www.impots.cm/sites/default/files/documents/CGI%202022.pdf); the Finance Law 2026 explanatory statement proposes stronger sanctions under art. L 97 and L 99 for non-filing after a formal notice. CNPS penalty figures are not in the CGI and remain unverified [RESEARCH GAP — CNPS penalty schedule not verified].

**Penalties**

| Breach | Penalty |
| --- | --- |
| Late payment | 1.5%/month interest; for spontaneous-payment taxes such as PIT withholding, late declaration or payment also carries 10%/month capped at 30% of the principal (art. L 106) |
| Failure to file / late declaration | Spontaneous-payment taxes: 10%/month capped at 30% (art. L 106); no return after a formal notice: taxation d'office plus 100%, 150% on recidivism (art. L 97) |
| Insufficient declaration (good faith) | 30%, plus 1.5%/month interest capped at 50% (art. L 96, L 95 and L 98) |
| Bad faith | 100% (art. L 96) |
| Fraud | 150% (art. L 96) |

### Residence / expat

- **Fiscal domicile.** Check the home or principal stay, professional activity and centre of economic interests tests. Article 25 has a special rule for certain posted state agents. [2026 General Tax Code art 25](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=58).
- **Scope.** Those fiscally domiciled in Cameroon are generally taxed on worldwide income. For others, Cameroon-source income is taxable, subject to treaties and statutory exemptions. [2026 General Tax Code art 25](https://www.impots.cm/sites/default/files/publications/CODE%20GENERAL%20DES%20IMPOTS%202026%20%20VERSION%20FRANCAISE.pdf#page=58).

### Test suite

**Test 1:** Salary XAF 300,000/mo, general regime, min risk. → Employee pension 300,000 × 4.20% = **XAF 12,600**. Employer CNPS 300,000 × 12.95% = **XAF 38,850**.

**Test 2:** Salary XAF 750,000/mo (exactly the ceiling), min risk. → Employee pension 750,000 × 4.20% = **XAF 31,500**. Employer CNPS = 750,000 × 12.95% = **XAF 97,125** (all branches on 750,000 since risk base = full salary = ceiling here).

**Test 3:** Salary XAF 1,200,000/mo, min risk. → Employee pension capped: 750,000 × 4.20% = **XAF 31,500**. Employer = pension 31,500 + family 52,500 + risk (1,200,000 × 1.75% = 21,000) = **XAF 105,000**.

**Test 4:** Salary XAF 55,000/mo. → Below XAF 62,000 PIT floor → **no PIT**. CNPS pension employee 55,000 × 4.20% = **XAF 2,310** still due. Below SMIG — flag.

**Test 5:** Annual salary XAF 6,000,000 PIT base. → Net taxable = 6,000,000 − 252,000 − 1,800,000 − 500,000 = **XAF 3,448,000**. Base PIT = 200,000 + 150,000 + (448,000 × 25% = 112,000) = **XAF 462,000**. Effective (incl. CAC) = **XAF 508,200**.

**Test 6:** Net taxable income XAF 5,000,000 (top of 25% band). → Base PIT = 850,000. Effective = 850,000 × 1.10 = **XAF 935,000**.

**Test 7:** Net taxable income XAF 8,000,000. → Base = 850,000 + (3,000,000 × 35% = 1,050,000) = **XAF 1,900,000**. Effective = 1,900,000 × 1.10 = **XAF 2,090,000**.

**Test 8:** Agricultural employer, salary XAF 400,000/mo, min risk. → Employer = pension 16,800 + family (400,000 × 5.65% = 22,600) + risk (400,000 × 1.75% = 7,000) = **XAF 46,400**.

### Prohibitions

- **Never compute without gross salary** — NEVER compute contributions without the gross monthly salary.
- **Never apply ceiling to occupational risk** — NEVER apply the XAF 750,000 ceiling to the occupational-risk branch — risk is on full salary  _(CLEISS)_
- **Never omit family-allowance branch** — NEVER omit the employer family-allowance branch (7% general) — it is the largest single employer cost.
- **Never conflate CNPS and DGI/IRPP** — NEVER conflate CNPS (social security) with DGI/IRPP (income tax) — separate obligations, separate authorities.
- **Never apply PIT below floor / never treat as CNPS exemption** — NEVER apply PIT below the XAF 62,000/month floor; but NEVER treat that floor as a CNPS exemption.
- **Quote penalty figures with their article** — Quote tax penalty figures with their article of the CGI Livre des procédures fiscales (L 95 to L 106, 2022 consolidated edition) and confirm them against the current edition before relying on them; CNPS penalty figures remain unverified [RESEARCH GAP].
- **Never assume 7% family rate for agricultural/education** — NEVER assume the 7% family rate for agricultural or private-education employers.
- **Never present figures as definitive** — NEVER present contribution or PIT figures as definitive — label as estimated and direct the client to official CNPS/DGI statements.
- **Never quantify arrears/penalties without official statements** — NEVER quantify arrears or penalties without official statements — escalate to a Cameroon-qualified accountant.
- **Confirm tax domicile.** Escalate uncertain cases under the domestic and applicable treaty tests before applying payroll tax.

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
