---
name: algeria-income-tax
description: Use this skill whenever asked about Algeria personal income tax (IRG -- Impôt sur le Revenu Global) for employees and self-employed individuals. Trigger on phrases like "how much IRG do I pay", "barème IRG", "Algeria income tax", "IFU", "impôt forfaitaire unique", "G50", "G12", "G12 bis", "CNAS", "CASNOS", "auto-entrepreneur Algérie", "DZD tax", "salaire net", "self-employed tax Algeria", "déclaration revenu global", or any question about filing or computing income tax for an Algerian employee, sole trader, or micro-operator. Also trigger when preparing or reviewing an IRG payroll computation, an IFU turnover declaration, social contribution (CNAS/CASNOS) calculations, or advising on filing deadlines. This skill covers the IRG progressive scale, schedular/investment rates, the IFU micro regime, CNAS/CASNOS social contributions, the SNMG minimum wage, filing forms and deadlines, and penalties. ALWAYS read this skill before touching any Algerian income tax work.
version: 0.4
jurisdiction: DZ
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Algerian Income Tax (IRG) -- Employee & Self-Employed

## Section 1 -- Quick Reference

**Section 1 -- Quick Reference**

| Field | Value |
| --- | --- |
| Country | Algeria (People's Democratic Republic of Algeria) |
| Tax | Personal income tax -- IRG (Impôt sur le Revenu Global) |
| Currency | Algerian Dinar (DZD / DA) only |
| Tax year | Calendar year (1 January -- 31 December) |
| Primary legislation | Code des Impôts Directs et Taxes Assimilées (CIDTA, Arts. 66–75, 99, 104, 129, 134-2, 194-8, 196 bis–sexies, 282 bis–duodecies, 355-3, 365 bis, 402-1) |
| Supporting legislation | Loi de Finances 2022 (Loi n° 21-16); Loi de Finances 2024 (Loi n° 23-22); Loi de Finances 2025 (Loi n° 24-08); Loi de Finances 2026 (Loi n° 25-17); Décret présidentiel n° 26-01 (2026 SNMG) |
| Tax authority | Direction Générale des Impôts (DGI) -- mfdgi.gov.dz (archived DGI pages via Wayback; live site externally geoblocked) |
| Social security (employees) | CNAS ([teledeclaration.cnas.dz](https://teledeclaration.cnas.dz/)) |
| Social security (self-employed) | CASNOS ([casnos.dz](https://www.casnos.dz/)) |
| Filing portal | DGI Jibaya'tic / Moussahamatic |
| Annual return deadline | **G1** individual global return: **30 June** (CIDTA Art. 99-1, mod. Art. 7 LF 2025); **G29** employer salary recap: **30 April** (FY2025 extended to 30 June 2026) |
| Validated by | Pending -- requires sign-off by an Algerian tax professional |
| Validation date | Pending |
| Skill version | 0.4 |

### Algeria DOES levy a personal income tax

Unlike several Gulf jurisdictions, Algeria operates a full personal income tax (IRG) with a progressive scale topping out at 35%, plus mandatory social contributions (CNAS for employees, CASNOS for the self-employed) and a turnover-based micro regime (IFU). Residents are taxed on worldwide income; non-residents on Algeria-sourced income only ([Art. 104 CIDTA](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [AAPI Tax System](https://aapi.dz/en/systeme-fiscal-en/)).

### IRG Progressive Scale (2026) -- Annual Taxable Income

**IRG Progressive Scale (2026) -- Annual Taxable Income**  _(Loi n° 21-16 (LF 2022) Art. 31 amending Art. 104-I CIDTA — [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf), unchanged in LF 2025 & LF 2026; [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires))_

| Annual taxable income (DZD) | Rate | Cumulative tax at top of band |
| --- | --- | --- |
| 0 -- 240,000 | 0% | DZD 0 |
| 240,001 -- 480,000 | 23% | DZD 55,200 |
| 480,001 -- 960,000 | 27% | DZD 184,800 |
| 960,001 -- 1,920,000 | 30% | DZD 472,800 |
| 1,920,001 -- 3,840,000 | 33% | DZD 1,106,400 |
| > 3,840,000 | 35% | -- |

**Cumulative tax derivation (arithmetic, recomputed):**
- 23% × 240,000 = 55,200
- 55,200 + (27% × 480,000 = 129,600) = 184,800
- 184,800 + (30% × 960,000 = 288,000) = 472,800
- 472,800 + (33% × 1,920,000 = 633,600) = 1,106,400

- **Salary exemption** — Monthly taxable salaries ≤ DZD 30,000 are exempt from IRG ([Art. 104-II.3.a & Arts. 5, 68 CIDTA](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)).
- **40% IRG salary abattement (applied to calculated tax)** — Monthly salaries, pensions and life annuities receive a proportional 40% reduction **on the calculated tax (`impôt global`)**, floored at DZD 1,000/month (DZD 12,000/year) and capped at DZD 1,500/month (DZD 18,000/year) (`Art. 104-II.3.a CIDTA`). For taxable salaries > DZD 30,000 and < DZD 35,000/month, a statutory smoothing reduction (`2ème abattement`) applies: `IRG = IRG_after_1st_abattement × (137 / 51) − (27,925 / 8)` (or `IRG_after_1st_abattement × (93 / 61) − (81,213 / 41)` for disabled workers and general-regime pensioners between DZD 30,000 and DZD 42,500/month).
- **Non-monthly bonuses & occasional intellectual income** — Non-monthly bonuses, performance primes and back-pay (`rappels`) are taxed at **10%** withholding (`Art. 104-II.3.b CIDTA`); occasional teaching/research by employees is taxed at **10% libératoire** and other occasional intellectual income at **15% libératoire** (`Art. 104-II.3.c CIDTA`).
- **Isolation / special-conditions exemption** — Exemptions for special living/isolation allowances up to 70% of basic salary (`Art. 68 CIDTA`, [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)).

### Schedular / Investment Income Rates (2026)

**Schedular / Investment Income Rates (2026)**  _(Loi de Finances 2026 Art. 11 — [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf); Loi de Finances 2025 Art. 8 — [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf))_

| Income type | Rate | Notes |
| --- | --- | --- |
| Dividends (`Art. 104-II.4.a CIDTA`) | 10% libératoire | Reduced to 10% in 2026 by Art. 11 LF 2026 (note: Art. 150-2 non-resident corporate WHT was 15% per 2024 DGI IBS snapshot) |
| Interest | 10% | Sovereign Sukuk ≥ 5 yrs exempt from 1 Jan 2025 (`Art. 105 LF 2026`) |
| Share capital gains (`Art. 104-II.5.b CIDTA`) | 15% libératoire (5% if reinvested by 31 Dec N+1) | 20% non-residents; 5% reduced rate per `Art. 8 LF 2025` |
| Real estate capital gains (`Art. 78 CIDTA`) | 15% (50% reduction on sole principal residence) | If cost unknown, deemed 40% of sale price (`Art. 9 LF 2026`); 50% primary-residence relief (`Art. 8 LF 2025`) |
| Equity compensation | 35% (top marginal) | Progressive IRG |
| Business income (real regime) | Up to 35% (progressive) | `Art. 104-I CIDTA` |

### Rental / Property Income (annual gross ≤ DZD 1,800,000)

**Rental / Property Income (annual gross ≤ DZD 1,800,000)**  _(Art. 104-II.2 CIDTA; secondary practitioner summary, 14 Jul 2025)_

| Property type | Withholding rate |
| --- | --- |
| Residential | 7% |
| Unfurnished commercial/professional | 15% |
| Bare land | 15% |
| Agricultural land | 10% |
| Income > DZD 1,800,000 | Provisional 7%, creditable against final annual tax |

### IFU -- Impôt Forfaitaire Unique (Micro Regime)

**IFU -- Impôt Forfaitaire Unique (Micro Regime)**  _(CIDTA Arts. 282 ter, 282 sexies, 365 bis; [JO N° 86/2023 Art. 18](https://www.joradp.dz/FTP/jo-francais/2023/F2023086.pdf); [JO N° 84/2024 Arts. 22 & 29](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf); [JO N° 88/2025 Art. 143](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf); [Wayback DGI IFU](https://web.archive.org/web/20240811062029/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-forfaitaire-unique/ifu))_

| Field | Value |
| --- | --- |
| Eligibility | Annual turnover ≤ DZD 8,000,000 (`Art. 282 ter CIDTA`, `Art. 22 LF 2025`) |
| Rate -- production & sale of goods | **5%** (`Art. 282 sexies CIDTA`) |
| Rate -- services & other activities / BNC | **12%** (`Art. 282 sexies CIDTA`) |
| Minimum annual IFU tax | **DZD 30,000** (**DZD 10,000** for auto-entrepreneur), effective **2025** (`Art. 29 LF 2025`, `Art. 365 bis CIDTA`), payable in full by **30 June** |
| Auto-entrepreneur ceiling & rate | DZD 5,000,000 turnover (`Art. 282 ter CIDTA`); **0.5%** IFU (`Art. 18 LF 2024`); micro-importation **5% duty + 0.5% IFU** at customs on `(value + duty + 30% margin)` (`Art. 143 LF 2026`) |
| LF 2025 expanded exclusions (`Art. 22 LF 2025`) | Alcohol outlets, tobacco leaf processing, catering (`traiteurs`), event hall rental, supermarkets/large retail, vehicle/machinery rental, travel agencies, ad/PR agencies, training/education, insurance agents/brokers |

- **New taxpayer provisional instalments (`Art. 355-3 CIDTA`)** — New taxpayers are exempt from provisional IRG instalments during their first year of activity (`Art. 26 LF 2025` and `Art. 26 LF 2026`).
- **Start-up & incubator exemptions (`Arts. 100–101 LF 2026`)** — Start-ups holding the label are exempt from IRG/IBS/IFU for **4 years + 2 years** on renewal; incubators for **2 years** renewable.

### Social Contributions -- Quick Rates

**Social Contributions -- Quick Rates**  _([CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html); [CASNOS](https://www.casnos.dz/); [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/))_

| Regime | Who | Rate |
| --- | --- | --- |
| CNAS (employee share) | Employees | 9% of gross |
| CNAS (employer share) | Employers | 26% headline (25% + 0.5% FNPOS + 0.5% œuvres sociales) |
| CNAS total | -- | 35% headline (34.5% CLEISS branch sum) |
| CASNOS | Self-employed | 15% of declared base (7.5% health + 7.5% pension) |

### SNMG (Minimum Wage)

**SNMG (Minimum Wage)**

| Year | Monthly SNMG | Source |
| --- | --- | --- |
| 2025 | DZD 20,000 | Décret présidentiel n° 21-137 (in force through 2025) |
| 2026 | DZD 24,000 (`138.46 DA/hr`, 40h/wk) | Décret présidentiel n° 26-01, 7 Jan 2026, effective 1 Jan 2026 ([JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html)) |

### Conservative Defaults

**Conservative Defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown residency status | STOP -- residency determines worldwide vs Algeria-sourced scope |
| Unknown regime (IRG real vs IFU) | STOP -- do not compute without confirming turnover and regime |
| Spouse/dependent IRG tax reduction | None exists under `Art. 104 CIDTA` (only `Art. 68` family allowances are exempt) |
| Unknown business-use % (vehicle, phone, premises) | 0% deduction |
| Unknown expense deductibility | Not deductible |
| Unknown CNAS vs CASNOS status | STOP -- employee vs self-employed determines the social regime |
| Salary ≤ DZD 30,000/month | IRG-exempt -- compute social contributions only |

## Section 2 -- Required Inputs and Refusal Catalogue

### Required Inputs

**Minimum viable** -- bank statement and/or payslip (bulletin de paie) for the full tax year in CSV, PDF, or pasted text, plus confirmation of (a) residency, (b) employment vs self-employment, and (c) for self-employed, annual turnover (to determine IFU vs real regime).

**Recommended** -- payslips for all months, CNAS/CASNOS contribution records, prior-year IRG assessment or G50/G12 declarations, sales invoices (self-employed), confirmation of dependents/marital status.

**Ideal** -- complete income and expenditure account, asset register, all G50 monthly declarations, IFU G12/G12 bis filings, proof of provisional instalments.

**Refusal if minimum is missing -- SOFT WARN.** No statement or payslip at all = hard stop. Statement without supporting documents = proceed with reviewer warning: "This computation was produced from a bank statement / payslip alone. The reviewer must verify the IRG base, social contribution deductions, and any allowances against the CIDTA and the 2025 Finance Law."

### Refusal Catalogue

- **R-DZ-1** — Residency unknown. "Residency determines whether worldwide or only Algeria-sourced income is taxable. This skill cannot compute IRG without confirming residency. Please confirm before proceeding."
- **R-DZ-2** — Companies and partnerships. "This skill covers individual IRG, IFU micro-operators, and employee payroll only. Companies file IBS (corporate tax) separately. Escalate to an Algerian tax professional."
- **R-DZ-3** — Non-resident / expat with treaty relief. "Non-resident taxation and double-tax-treaty relief require specialised analysis. Out of scope. Escalate to an Algerian tax professional."
- **R-DZ-4** — Hydrocarbons / mining-sector income. "The hydrocarbons sector has a distinct fiscal regime. Out of scope. Escalate to a specialist."
- **R-DZ-5** — Arrears / enforcement. "Client has outstanding tax or social-contribution arrears (CNAS 5% + 1%/month under Loi 83-14 Art. 24; CASNOS 5% + 1%/month; IFU late payment 10% + 3%/month capped at 25% under CIDTA Art. 402-1; G50 IRG 10% / 25% under Art. 134-2). Do not advise. Escalate to an Algerian tax professional immediately."
- **R-DZ-6** — VAT (TVA) return requested. "This skill covers income tax (IRG/IFU) and related social contributions only. For Algerian VAT (TVA, standard 19%), use a dedicated VAT skill."

## Section 3 -- Transaction Pattern Library

This is the deterministic pre-classifier. When a bank statement / ledger transaction matches a pattern below, apply the treatment directly. Patterns use the local terminology (French/Arabic transliteration) common on Algerian bank statements. Match by case-insensitive substring on the counterparty name or description. If multiple patterns match, use the most specific. If none match, fall through to Tier 1 rules in Section 5.

### 3.1 Income Patterns (Credits)

**3.1 Income Patterns (Credits)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALAIRE, PAIE, RÉMUNÉRATION, EMPLOYEUR [name] | Employment income (IRG salary base) | Subject to monthly barème IRG after 9% CNAS |
| HONORAIRES, PRESTATION, FACTURE [nº], CLIENT | Business income | Self-employed -- IFU turnover or real-regime revenue |
| VIREMENT REÇU, VERSEMENT, DÉPÔT | Potential income | Check direction and counterparty |
| STRIPE, PAYPAL, WISE, PAYONEER PAYOUT | Business income | Platform payout -- match to invoices |
| LOYER REÇU, LOCATION | Rental income | Schedular property rate (see Section 1) |
| DIVIDENDES | Investment income | 10% libératoire withholding (2026, Art. 11 LF 2026) |
| INTÉRÊTS, PRODUITS FINANCIERS | Investment income | 10% withholding |
| REMBOURSEMENT IMPÔT, RISTOURNE DGI | EXCLUDE | Tax refund, not income |
| SUBVENTION, AIDE ÉTAT | Check nature | Capital grants EXCLUDE; revenue grants = income |

### 3.2 Expense Patterns (Debits) -- Deductible (real regime / IFU does NOT deduct expenses)

**3.2 Expense Patterns (Debits) -- Deductible (real regime / IFU does NOT deduct expenses)**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| LOYER LOCAL, BAIL COMMERCIAL | Business premises rent | Deductible (real regime) | Dedicated business premises |
| ASSURANCE PRO, RC PROFESSIONNELLE | Professional insurance | Deductible (real regime) |  |
| COMPTABLE, EXPERT-COMPTABLE, HONORAIRES COMPTA | Accountancy fees | Deductible (real regime) |  |
| AVOCAT, NOTAIRE, FRAIS JURIDIQUES | Legal fees | Deductible (real regime) | Must be business-related |
| FOURNITURES BUREAU, PAPETERIE | Office supplies | Deductible (real regime) |  |
| PUBLICITÉ, MARKETING, GOOGLE ADS, META ADS | Advertising | Deductible (real regime) |  |
| FRAIS BANCAIRES, COMMISSION BANCAIRE | Bank charges | Deductible (real regime) | Business account only |
| HÉBERGEMENT WEB, NOM DE DOMAINE, SAAS, ABONNEMENT LOGICIEL | IT / software | Deductible (real regime) | Capitalise if a durable asset |

**IFU note:** under the IFU micro regime, tax is a flat percentage of *turnover* -- business expenses are NOT separately deductible. The deductible patterns below apply only to operators taxed under the *real regime* (régime réel).

### 3.3 Expense Patterns (Debits) -- Utilities (apportion if mixed use)

**3.3 Expense Patterns (Debits) -- Utilities (apportion if mixed use)**

| Pattern | Category | Tier | Notes |
| --- | --- | --- | --- |
| SONELGAZ | Electricity/gas | T2 | 100% if dedicated premises; apportion if home |
| SEAAL, ADE | Water | T2 | Apportion if home premises |
| ALGÉRIE TÉLÉCOM, IDOOM, DJEZZY, MOBILIS, OOREDOO | Telecoms | T2 | Business-use portion only; default 0% if mixed |

### 3.4 Expense Patterns (Debits) -- NOT Deductible

**3.4 Expense Patterns (Debits) -- NOT Deductible**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| RESTAURANT, REPAS CLIENT, RÉCEPTION | Entertainment / meals | Confirm with reviewer | Must be strictly business-related and substantiated under CIDTA real-regime rules |
| COURSES, SUPERMARCHÉ, ARDIS, UNO | Personal / groceries | NOT deductible | Private living costs |
| AMENDE, PÉNALITÉ, CONTRAVENTION | Fines/penalties | NOT deductible | Public policy |
| IMPÔT, IRG, IBS, PAIEMENT DGI | Tax payments | NOT deductible | Tax cannot reduce income |
| PRÉLÈVEMENT PERSONNEL, RETRAIT ESPÈCES (personnel) | Drawings | NOT deductible | Not an expense |

### 3.5 Social & Tax Movements (special handling)

**3.5 Social & Tax Movements (special handling)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CNAS, COTISATION SÉCURITÉ SOCIALE | Social contribution | Employee 9% reduces IRG base; remit with G50 |
| CASNOS | Self-employed contribution | 15% of declared base; annual |
| G50, VERSEMENT DGI MENSUEL | Withholding remittance | Monthly IRG + CNAS remittance -- not an expense |
| ACOMPTE PROVISIONNEL, INSTALMENT IRG | Provisional instalment | Credit against final liability, not an expense |
| TVA, PAIEMENT TVA | VAT payment | EXCLUDE -- VAT liability, not expense |

### 3.6 Exclusions (Neither Income nor Expense)

**3.6 Exclusions (Neither Income nor Expense)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| VIREMENT INTERNE, COMPTE PROPRE, ENTRE COMPTES | EXCLUDE | Own-account transfer |
| REMBOURSEMENT PRÊT, ÉCHÉANCE CRÉDIT | EXCLUDE (principal) | Loan principal movement |

### 3.7 Algerian Banks -- Statement Format Reference

**3.7 Algerian Banks -- Statement Format Reference**

| Bank | Common patterns | Notes |
| --- | --- | --- |
| BNA (Banque Nationale d'Algérie) | VIREMENT, PRÉLÈVEMENT, FRAIS | PDF; French descriptions, date DD/MM/YYYY |
| CPA (Crédit Populaire d'Algérie) | VRT, PRLV, COMMISSION | PDF; counterparty in libellé field |
| BEA (Banque Extérieure d'Algérie) | VIREMENT, DÉPÔT, RETRAIT | PDF; common for businesses |
| BADR / BDL | VRT, PRLV, FRAIS | PDF; agricultural/development focus |
| Al Salam / AGB (private) | VIREMENT, CARTE, FRAIS | PDF/CSV; cleaner counterparty names |

## Section 4 -- Worked Examples

### Example 1 -- Monthly Salary IRG (employee)

**Input line:**
`28/03/2026 ; BNA VIREMENT ; EMPLOYEUR SARL ATLAS ; SALAIRE MARS ; +120,000.00 ; DZD`

**Reasoning:**
Gross monthly salary DZD 120,000. Deduct employee CNAS 9% first to reach the IRG taxable base, apply the progressive scale, then deduct the 40% abattement (`Art. 104-II.3.a CIDTA`, floored at DZD 1,000 / capped at DZD 1,500 per month) **from the calculated tax**.
- CNAS 9% × 120,000 = DZD 10,800
- IRG taxable base = 120,000 − 10,800 = DZD 109,200/month
- Annualised base = 109,200 × 12 = DZD 1,310,400.
- Annual scale IRG on 1,310,400: 55,200 (band 2) + 129,600 (band 3) + 30% × (1,310,400 − 960,000 = 350,400) = 55,200 + 129,600 + 105,120 = **DZD 289,920/year** ⇒ **DZD 24,160/month** gross scale tax.
- 40% abattement on tax: min(max(40% × 24,160 = 9,664, 1,000), 1,500) = **DZD 1,500/month** (capped).
- Final monthly IRG = 24,160 − 1,500 = **DZD 22,660/month** (DZD 271,920/year).

**Classification:** IRG base = DZD 109,200/month; IRG = DZD 22,660/month; net = 120,000 − 10,800 − 22,660 = **DZD 86,540**. *(Taxable base > DZD 30,000 so not exempt; no spouse/dependent IRG reduction exists under Art. 104 CIDTA.)*

### Example 2 -- Exempt Low Salary

**Input line:**
`28/03/2026 ; CPA VIREMENT ; EMPLOYEUR ; SALAIRE ; +28,000.00 ; DZD`

**Reasoning:**
Gross salary DZD 28,000; employee CNAS 9% × 28,000 = DZD 2,520; IRG taxable base = 28,000 − 2,520 = DZD 25,480 ≤ DZD 30,000 threshold ⇒ **IRG-exempt**. Net = 28,000 − 2,520 = **DZD 25,480**.

**Classification:** IRG = DZD 0. CNAS employee = DZD 2,520. *(Source: Art. 104-II.3.a CIDTA; [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf).)*

### Example 3 -- IFU Micro-Operator (sale of goods)

**Input line (annual turnover total from statement):**
Aggregate business credits for 2026 = DZD 6,000,000, activity = retail (sale of goods).

**Reasoning:**
Turnover DZD 6,000,000 ≤ DZD 8,000,000 ⇒ eligible for IFU (`Art. 282 ter CIDTA`). Sale of goods rate = 5% (`Art. 282 sexies CIDTA`).
- IFU = 5% × 6,000,000 = **DZD 300,000**.
- Above the DZD 30,000 statutory minimum (`Art. 365 bis CIDTA`, `Art. 29 LF 2025`), so the computed amount applies.

**Classification:** IFU = DZD 300,000 (declare on G12 / G12 bis). *(Source: Arts. 282 ter, 282 sexies, 365 bis CIDTA; [JO N° 84/2024 Art. 29](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf).)*

### Example 4 -- IFU Micro-Operator (services)

**Input line:**
Aggregate service revenue for 2026 = DZD 1,500,000, activity = consulting (services).

**Reasoning:**
Turnover ≤ DZD 8,000,000 ⇒ IFU eligible. Services rate = 12% (`Art. 282 sexies CIDTA`).
- IFU = 12% × 1,500,000 = **DZD 180,000**.
- Above DZD 30,000 minimum ⇒ DZD 180,000 applies.

**Classification:** IFU = DZD 180,000. *(Source: Art. 282 sexies CIDTA; [Wayback DGI IFU](https://web.archive.org/web/20240811062029/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-forfaitaire-unique/ifu).)*

### Example 5 -- CASNOS Self-Employed Contribution (2026 floor)

**Input line:**
`30/06/2026 ; BEA PRÉLÈVEMENT ; CASNOS ; COTISATION ANNUELLE ; -43,200.00 ; DZD`

**Reasoning:**
CASNOS contribution is 15% of declared annual base (`7.5%` social insurance + `7.5%` pension), floored at `SNMG × 12` and capped at `20 × SNMG × 12` ([CASNOS](https://www.casnos.dz/); [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html)). For 2026 (`SNMG = DZD 24,000/month`, `Décret présidentiel n° 26-01`), the annual floor base is `24,000 × 12 = DZD 288,000`, so `15% × 288,000 = DZD 43,200` (for 2025 at SNMG DZD 20,000, the floor was `15% × 240,000 = DZD 36,000`).

**Classification:** CASNOS minimum contribution = DZD 43,200 for 2026 (DZD 36,000 for 2025; base declaration due by 1 March on DAMANCOM, payment due 1 January–30 June). *(Source: [CASNOS](https://www.casnos.dz/); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html); [JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf).)*

### Example 6 -- Internal Transfer (Exclude)

**Input line:**
`15/05/2025 ; BNA VIREMENT INTERNE ; COMPTE ÉPARGNE ; ; -200,000.00 ; DZD`

**Reasoning:**
Transfer between own accounts. Neither income nor expense.

**Classification:** EXCLUDE.

## Section 5 -- Tier 1 Rules (When Data Is Clear)

### 5.1 Residency and Scope

- **Residency and scope** — Residents are taxed on worldwide income; non-residents only on Algeria-sourced income.  _(Source: Art. 3 CIDTA; [AAPI Tax System](https://aapi.dz/en/systeme-fiscal-en/).)_

### 5.2 IRG Salary Mechanics and Allowances

- **CNAS-first deduction mechanic** — Gross taxable salary less employee 9% CNAS social contributions (and pension deductions) gives the IRG taxable base (`Art. 73 CIDTA`, [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)).
- **Monthly barème IRG & 40% abattement on calculated tax** — Annualise the taxable base (`× 12`), apply the progressive scale (`Art. 104-I CIDTA`), divide by 12 to obtain the gross monthly scale tax (`impôt global`), then apply the **40% proportional abattement to the calculated tax** (min DZD 1,000/month, max DZD 1,500/month; DZD 12,000–18,000/year) (`Art. 104-II.3.a CIDTA`, [JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)).
- **Salary exemption & `2ème abattement` smoothing** — Taxable salaries ≤ DZD 30,000/month are fully exempt (`IRG = 0`). Between DZD 30,000 and DZD 35,000/month (general employees): `IRG = IRG_after_1st_abattement × (137 / 51) − (27,925 / 8)`. Between DZD 30,000 and DZD 42,500/month (disabled workers and general-regime pensioners): `IRG = IRG_after_1st_abattement × (93 / 61) − (81,213 / 41)`.
- **No spouse/dependent IRG reduction** — No spouse or dependent IRG tax reduction exists under `Art. 104 CIDTA`; only statutory family allowances (*allocations familiales*, *salaire unique*, *allocation maternité*) are exempt from the base under `Art. 68 CIDTA`.

### 5.3 Deductible vs Non-Deductible (real regime)

- **Deductible/non-deductible items** — Under the individual global return (`Art. 85 CIDTA`), mandatory alimony/support payments, qualifying loan/Mourabaha housing margin interest and eligible social/tax charges are deductible; private living expenses (childcare, private healthcare, life insurance) are NOT deductible.

### 5.4 IFU Regime

- **Eligibility** — Annual turnover ≤ DZD 8,000,000 (`Art. 282 ter CIDTA`, amended by `Art. 22 LF 2025`), covering industrial, commercial, non-commercial/liberal, artisanal activities, traditional craft cooperatives and professional civil companies, subject to statutory exclusions (`Art. 282 ter` items 1–20).  _([Wayback DGI IFU](https://web.archive.org/web/20240811062029/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-forfaitaire-unique/ifu); [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf))_
- **IFU rates (`Art. 282 sexies CIDTA`)** — **5%** (production and sale of goods), **12%** (services, BNC and other activities), **0.5%** (auto-entrepreneur up to DZD 5,000,000 turnover per `Art. 18 LF 2024`, [JO N° 86/2023](https://www.joradp.dz/FTP/jo-francais/2023/F2023086.pdf)). Micro-importers under auto-entrepreneur pay 5% customs duty and **0.5% IFU libératoire** at customs on `(customs value + duty + 30% flat margin)` (`Art. 143 LF 2026`, [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf)).
- **Minimum annual tax (`Art. 365 bis CIDTA`)** — **DZD 30,000** (**DZD 10,000** for auto-entrepreneur), effective **2025** (`Art. 29 LF 2025`), payable in full by **30 June**.
- **IFU expense treatment** — Under IFU, business expenses are NOT separately deductible -- tax is a flat % of turnover (or regulated margin under `Art. 282 quater`).

### 5.5 Schedular Withholding Rates

- **Schedular withholding rates** — Dividends **10% libératoire** in 2026 (`Art. 11 LF 2026`, `Art. 104-II.4.a CIDTA`); interest **10%** (sovereign Sukuk ≥ 5 yrs exempt from 1 Jan 2025 per `Art. 105 LF 2026`); share capital gains **15% libératoire** (**5%** if reinvested by 31 Dec N+1 per `Art. 8 LF 2025`; **20%** non-residents); real estate capital gains **15%** (deemed **40%** cost fallback if cost unknown per `Art. 9 LF 2026`; **50%** sole primary-residence relief per `Art. 8 LF 2025`).

### 5.6 CNAS -- Employee Social Contributions

**CNAS -- Employee Social Contributions total**  _([CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html); [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/))_

| Share | Rate of gross |
| --- | --- |
| Employee | 9% |
| Employer (headline) | 26% |
| **Total (headline)** | **35%** |

**Arithmetic check:** 9% + 26% = 35%. ✓

Coverage: social insurance (sickness, maternity, disability, death), work accidents, retirement, early retirement, and unemployment. No upper general earnings ceiling applies; the floor is the SNMG. Construction, public works and hydraulics add **+0.375%** each (employer and employee) via CACOBATPH.

**Branch breakdown (CLEISS Dec 2026)**  _([CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html))_

| Branch | Employer | Employee | Other funds | Total |
| --- | --- | --- | --- | --- |
| Social insurance (sickness, maternity, disability, death) | 11.5% | 1.5% | — | 13.0% |
| Work accidents & occupational illness | 1.25% | — | — | 1.25% |
| Retirement | 11.0% | 6.75% | 0.5% (FNPOS) | 18.25% |
| Early retirement | 0.25% | 0.25% | — | 0.5% |
| Unemployment insurance | 1.0% | 0.5% | — | 1.5% |
| **TOTALS** | **25.0%** | **9.0%** | **0.5%** | **34.5%** |

*Reconciliation:* CLEISS itemises `25.0%` employer + `0.5%` FNPOS social-housing fund + `9.0%` employee = `34.5%`; adding `0.5%` for *œuvres sociales* brings the headline employer rate to `26%` (`35%` total).

### 5.7 CASNOS -- Self-Employed Social Contributions

- **CASNOS rate (`casnos.dz`)** — **15%** of declared annual income (`7.5%` social insurance + `7.5%` pension) ([CASNOS](https://www.casnos.dz/); [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html)).
- **Floor, ceiling & deadlines** — Base floored at `SNMG × 12` and capped at `20 × SNMG × 12`: **2025** (`SNMG 20,000`): base `240,000–4,800,000 DA` → **36,000–720,000 DA**; **2026** (`SNMG 24,000`): base **288,000–5,760,000 DA** → **43,200–864,000 DA**. Annual base declaration (`DAMANCOM`) is due by **1 March** (5% provisional surcharge if missed); contribution payment is due **1 January – 30 June** (**30 September** for exclusively agricultural activities).
- **CASNOS late penalty (`casnos.dz`)** — **5%** initial surcharge + **1%** per additional month of delay.

### 5.8 SNMG (Minimum Wage)

**5.8 SNMG (Minimum Wage)**

| Year | Monthly SNMG |
| --- | --- |
| 2025 | DZD 20,000 *(Décret présidentiel n° 21-137)* |
| 2026 | DZD 24,000 *([Décret présidentiel n° 26-01, 7 Jan 2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf); [CLEISS](https://www.cleiss.fr/docs/cotisations/algerie.html))* |

- **2026 hourly rate** — DZD 138.46 (40h/week ⇒ 173.33h/month, `Décret présidentiel n° 26-01` Art. 1).

### 5.9 Filing Forms & Deadlines

**5.9 Filing Forms & Deadlines**  _([Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires); [Wayback DGI IFU](https://web.archive.org/web/20240811062029/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-forfaitaire-unique/ifu); [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/); [CASNOS](https://www.casnos.dz/); [JO N° 84/2024 Art. 7](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf); [JO N° 88/2025 Arts. 8, 18–21, 111](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf))_

| Obligation | Form | Deadline |
| --- | --- | --- |
| Annual individual global income return (`Art. 99-1 CIDTA`) | série G n° 1 (G1) | **30 June** of the following year (`Art. 7 LF 2025`) |
| Monthly withholding declaration & remittance (payroll IRG + taxes) | G50 (G50 ter quarterly for IFU/BNC) | Within **20 days** following month/quarter (`Art. 129 CIDTA`) |
| IFU provisional turnover declaration & payment (or 50% / 25% Sep / 25% Dec) | G12 | **30 June** (minimum DZD 30,000 / 10,000 paid in full by 30 June) |
| IFU final/definitive turnover declaration | G12 bis | **20 January** of following year |
| Employer annual payroll declaration (`Art. 75-3 CIDTA`) | G29 | **30 April** (with mandatory NIN & e-filing at IT-equipped offices per `Art. 8 LF 2026`; FY2025 extended to 30 June 2026) |
| Training & apprenticeship taxes (`1% + 1%` gross payroll, `Arts. 18–21 LF 2026`) | Special semestrial return | **20th of month following each semester** (20 July / 20 January, even if nil) |
| CNAS contribution declaration & payment (DAC) | DAC (`teledeclaration.cnas.dz`) | Within **30 days** after month-end (`≥ 10` staff) or quarter-end (`< 10` staff); **10 days** for activity/worker affiliation |
| CNAS annual salary declaration (DAS) | DAS | Within **30 days** after year-end (**by 31 January**) |
| CASNOS annual base declaration / payment | DAMANCOM | Base declaration **1 March**; payment **30 June** (30 Sept agricultural) |

- **Taxable period, e-filing & voluntary regularisation** — Taxable period: calendar year. Statute of limitations: 4 years. Mandatory e-filing for real-regime and BNC simplified taxpayers at IT-equipped tax offices (`Art. 111 LF 2026`; optional for IFU). Exceptional voluntary tax regularisation at **8% libératoire** without penalties is open until **31 December 2026** (`Art. 93 LF 2026`).

**2026 note:** On 16 April 2026 DGI extended FY2025 G04, G11, G29 and transfer-pricing filings from 30 April 2026 to 30 June 2026 ([EY Alert 2026-0907](https://taxnews.ey.com/news/2026-0907-algeria-extends-filing-deadline-for-2025-annual-income-tax-and-transfer-pricing-declarations)).

## Section 6 -- Tier 2 Catalogue (Reviewer Judgement Required)

### 6.1 IFU vs Real Regime Election

Turnover near the DZD 8,000,000 ceiling, mixed goods/services activities, or LF 2025 excluded activities (`Art. 22 LF 2025`) require judgement on regime and rate split.
**Flag for reviewer:** confirm turnover total, activity classification, and whether the auto-entrepreneur sub-regime (≤ DZD 5,000,000, 0.5% IFU) applies.

### 6.2 Family Allowances vs Tax Reductions

No spouse or dependent IRG tax reduction exists under `Art. 104 CIDTA`. Only statutory family allowances (*allocations familiales*, *salaire unique*, *allocation maternité*) are exempt from the base (`Art. 68 CIDTA`).
**Flag for reviewer:** separate exempt family allowances on the payslip before computing IRG.

### 6.3 Home / Mixed-Use Premises (real regime)

Apportion electricity (SONELGAZ), water (SEAAL/ADE), and telecoms by genuine business-use percentage.
**Conservative default:** 0% until documented.

### 6.4 Vehicle Business Use (real regime)

Only the business-use % of fuel, insurance, and depreciation is deductible; requires a usage log.
**Conservative default:** 0% business use until a log is provided.

### 6.5 Entertainment / Client Meals

Deductibility requires genuine business purpose and compliant invoices under CIDTA real-regime rules.
**Flag for reviewer** before allowing any deduction.

### 6.6 Isolation / Special-Conditions Exemption

Up to 70% of basic salary may be PIT-exempt for special living/isolation conditions.
**Flag for reviewer:** confirm eligibility and the exempt portion. *(Source: Art. 68 CIDTA; Wayback DGI IRG guidance.)*

### 6.7 Schedular Income Interaction

Rental, dividend, and interest income carry separate withholding; confirm whether final or creditable against the annual return.

## Section 7 -- Excel Working Paper Template

```
ALGERIA INCOME TAX -- IRG / IFU WORKING PAPER
Tax Year: 2026
Client: ___________________________
Residency: Resident / Non-resident
Regime: Employee (IRG payroll) / Self-employed real / IFU micro

PART A -- EMPLOYEE IRG (monthly)
  A1. Gross monthly salary (DZD)                     ___________
  A2. Less CNAS employee 9% (A1 × 0.09)              ___________
  A3. IRG taxable base (A1 - A2)                     ___________
  A4. If A3 <= 30,000 -> IRG = 0 (exempt)            ___________
  A5. Annualised base (A3 × 12)                      ___________
  A6. Annual scale IRG -> monthly scale (A6 / 12)    ___________
  A7. Less 40% abattement on tax (1,000–1,500)       ___________
  A8. 2ème abattement if 30,000 < A3 < 35,000        ___________
  A9. Net pay (A1 - A2 - final IRG)                  ___________

PART B -- SELF-EMPLOYED IFU
  B1. Annual turnover (DZD)                          ___________
  B2. Eligible? (B1 <= 8,000,000 & not excluded)     ___________
  B3. Activity: goods 5% / services 12% / auto-ent. 0.5% _______
  B4. IFU = B1 × rate                                ___________
  B5. Minimum IFU (30,000; 10,000 auto-entrepreneur) ___________
  B6. IFU due = max(B4, B5)                          ___________

PART C -- SELF-EMPLOYED REAL REGIME
  C1. Gross business income                          ___________
  C2. Less deductible expenses (real regime only)    ___________
  C3. Net taxable income (C1 - C2)                   ___________
  C4. IRG (apply progressive scale)                  ___________

PART D -- SOCIAL CONTRIBUTIONS
  D1. CNAS employee 9% (employee)                    ___________
  D2. CNAS employer 26% headline (25%+0.5% FNPOS+0.5%) _________
  D3. CASNOS 15% of base (2026: 288,000–5,760,000)   ___________

PART E -- FILING
  E1. G50 monthly remittance (within 20 days)        ___________
  E2. G12 provisional (30 June)                      ___________
  E3. G12 bis final (20 January)                     ___________
  E4. G1 annual global return (30 June)              ___________
  E5. G29 employer recap (30 April; NIN + e-filing)  ___________
  E6. CASNOS DAMANCOM base (1 March) / payment (30 June) _______

REVIEWER FLAGS:
  [ ] Residency confirmed?
  [ ] Regime confirmed (IRG real / IFU / employee)?
  [ ] Turnover <= 8,000,000 & LF 2025 exclusions checked?
  [ ] Exempt Art. 68 allowances separated from IRG base?
  [ ] CASNOS 2026 floor/ceiling (288,000–5,760,000 DA) applied?
  [ ] Isolation/special-conditions exemption checked?
```

## Section 8 -- Bank Statement Reading Guide

### Algerian Bank Statement Formats

**Algerian Bank Statement Formats**

| Bank | Format | Key fields | Notes |
| --- | --- | --- | --- |
| BNA | PDF | Date, Libellé, Débit, Crédit, Solde | French; date DD/MM/YYYY |
| CPA | PDF | Date, Libellé, Montant, Solde | Counterparty in libellé |
| BEA | PDF | Date, Opération, Débit, Crédit | Common for businesses |
| BADR / BDL | PDF | Date, Libellé, Mouvement, Solde | Development/agricultural |
| AGB / Al Salam (private) | PDF/CSV | Date, Counterparty, Amount | Cleaner counterparty names |

### Key Algerian Banking / Tax Terms

**Key Algerian Banking / Tax Terms**

| Term (FR/AR translit.) | English | Classification hint |
| --- | --- | --- |
| VIREMENT / VRT | Transfer | Check direction for income/expense |
| PRÉLÈVEMENT / PRLV | Direct debit | Regular expense (utility, CASNOS) |
| SALAIRE / PAIE | Salary | Employment income (IRG base) |
| HONORAIRES | Professional fees | Business income |
| FRAIS / COMMISSION | Charges / fees | Deductible (real regime) |
| LOYER | Rent | Premises expense or rental income |
| COTISATION | Contribution | CNAS / CASNOS |
| RETRAIT / ESPÈCES | Cash withdrawal | Ask what cash was spent on |
| SOLDE | Balance | Running balance |

## Section 9 -- Onboarding Fallback

If the client provides a statement but cannot answer onboarding questions immediately:

1. Classify all transactions using the pattern library (Section 3).
2. Mark all Tier 2 items as "PENDING -- reviewer must confirm".
3. Apply conservative defaults (Section 1).
4. Generate the working paper (Section 7) with clear flags.
5. Present the following questions to the client:

```
ONBOARDING QUESTIONS -- ALGERIA INCOME TAX
1. Are you tax-resident in Algeria (worldwide income) or non-resident?
2. Are you an employee (CNAS) or self-employed (CASNOS)?
3. If self-employed, what was your annual turnover (DZD)?
4. If self-employed, do you trade in goods (5% IFU), services (12% IFU), auto-entrepreneur (0.5% IFU), or real regime?
5. Do you receive any exempt family allowances (allocations familiales, salaire unique)?
6. Monthly gross salary (if employed)?
7. Do you qualify for the isolation/special-conditions exemption?
8. Do you have rental, dividend, or interest income?
9. CNAS/CASNOS contributions paid during the year?
10. Any provisional IRG instalments paid?
```

## Section 10 -- Reference Material

### Key Legislation / Authority References

**Key Legislation / Authority References**

| Topic | Reference |
| --- | --- |
| IRG progressive scale & 40% / `2ème` abattement | `Art. 104 CIDTA`, `Art. 31 LF 2022` ([JO N° 100/2021](https://www.joradp.dz/FTP/jo-francais/2021/F2021100.pdf)); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires) |
| Salary exemption (DZD 30,000) & Art. 68 exemptions | `Arts. 5, 68, 104-II.3.a CIDTA` ([Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires)) |
| 2026 dividends (10%), CG, Sukuk, G1 (30 June), G29 NIN | `Arts. 7–8, 26, 29 LF 2025` ([JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)); `Arts. 8–11, 18–21, 93, 100–101, 105, 111 LF 2026` ([JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf)) |
| IFU (8M ceiling, 5%/12%/0.5%, 30k/10k min, micro-import) | `Arts. 282 ter–duodecies, 365 bis CIDTA`; `Art. 18 LF 2024` ([JO N° 86/2023](https://www.joradp.dz/FTP/jo-francais/2023/F2023086.pdf)); `Arts. 22, 29 LF 2025`; `Art. 143 LF 2026`; [Wayback DGI IFU](https://web.archive.org/web/20240811062029/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-forfaitaire-unique/ifu) |
| CNAS 9% / 26% headline & 34.5% branches | [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html); [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/); [CNAS Télédéclaration](https://teledeclaration.cnas.dz/) |
| CASNOS 15% & 2025/2026 bands | [CASNOS](https://www.casnos.dz/); [CLEISS Dec 2026](https://www.cleiss.fr/docs/cotisations/algerie.html) |
| SNMG 2025 / 2026 (20,000 / 24,000 DA) | `Décret présidentiel n° 26-01`, 7 Jan 2026 ([JO N° 01/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026001.pdf)) |
| FY2025 G04/G11/G29/TP extension (30 June 2026) | [EY Tax News 2026-0907](https://taxnews.ey.com/news/2026-0907-algeria-extends-filing-deadline-for-2025-annual-income-tax-and-transfer-pricing-declarations) |

### Related Business Taxes (context only)

**Related Business Taxes (context only)**  _([AAPI Tax System](https://aapi.dz/en/systeme-fiscal-en/); [Wayback DGI IBS](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-reel/ibs); [JO N° 86/2023 Arts. 14–15, 79](https://www.joradp.dz/FTP/jo-francais/2023/F2023086.pdf))_

| Tax | Rate | Source |
| --- | --- | --- |
| IBS (corporate) -- manufacturing | 19% | `Art. 150 CIDTA`; AAPI |
| IBS -- building/public works/tourism | 23% | `Art. 150 CIDTA`; AAPI |
| IBS -- trade & services (other) | 26% | `Art. 150 CIDTA`; AAPI |
| IBS minimum (nil returns) | DZD 10,000/year | `Art. 356 bis CIDTA` |
| TVA (VAT) standard | 19% (reduced 9%, exempt 0%) | `Arts. 21 & 23 CTCA`; AAPI |
| TAP (professional activity tax) | **Abolished (0% for ordinary businesses)** | Repealed effective 1 Jan 2024 (`Arts. 14 & 79 LF 2024`) |
| TLS (Taxe Locale de Solidarité) | 3% pipeline hydrocarbons / 1.5% mining / 0% ordinary | `Art. 15 LF 2024` (`Arts. 231 bis–undecies CIDTA`) |

### Penalties (statutory primary sources)

**Penalties (statutory primary sources)**  _([JO N° 84/2024 Art. 16](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf); [JO N° 72/2004](https://www.joradp.dz/FTP/jo-francais/2004/F2004072.pdf); [CASNOS](https://www.casnos.dz/); [AAPI Social Regimes](https://aapi.dz/en/regimes-sociaux-en/); [Wayback DGI IRG](https://web.archive.org/web/20240811045424/http://mfdgi.gov.dz/fr/particuliers/irg-traitements-et-salaires); [Wayback DGI IFU](https://web.archive.org/web/20240811062029/http://mfdgi.gov.dz/fr/professionnels/services-pro/regime-forfaitaire-unique/ifu))_

| Breach | Penalty | Source |
| --- | --- | --- |
| G50 / IRG salary late filing or payment | 10% surcharge; 25% after registered *mise en demeure* (1-month grace) | `Art. 134-2 CIDTA` |
| G29 employer payroll failure | 5% of annual payroll | `Art. 194-8 CIDTA` (`Art. 16 LF 2025`) |
| IFU late filing (G12 / G12 bis) | 10% (≤ 1 month) / 20% (> 1 month); nil G12 bis: DZD 2,500 (≤ 1 mo) / 5,000 (1–2 mo) / 10,000 (> 2 mo) | `Art. 282 nonies CIDTA` |
| IFU late payment | 10% + 3%/month (capped at 25%) | `Art. 402-1 CIDTA` |
| CNAS late payment | 5% initial surcharge + 1%/month of delay | `Art. 24 Loi n° 83-14` |
| CNAS late DAS | 15% of contributions due + 5%/month (+ DZD 1,000/omitted worker) | `Arts. 16 & 16 bis Loi n° 83-14` (`Loi n° 04-17`) |
| CNAS/CASNOS failure to declare activity | DZD 5,000 + 20%/month | `Art. 7 Loi n° 83-14` (`Loi n° 04-17`; AAPI) |
| CASNOS late payment | 5% + 1%/month (plus 5% provisional surcharge if DAMANCOM missed by 1 March) | `CASNOS` |

### Test Suite

**Test 1 -- Employee, mid salary (with 40% abattement on tax).**
Input: Gross DZD 120,000/month, no special exemptions.
Expected: CNAS employee = 10,800; IRG base = 109,200; annualised 1,310,400; annual scale IRG = 55,200 + 129,600 + (30% × 350,400 = 105,120) = 289,920; monthly scale IRG = 24,160; 40% abattement capped at 1,500; monthly IRG = 24,160 − 1,500 = 22,660; net = 120,000 − 10,800 − 22,660 = **86,540**.

**Test 2 -- Exempt low salary.**
Input: Gross DZD 28,000/month.
Expected: CNAS employee = 2,520; IRG base = 25,480 ≤ 30,000 ⇒ IRG = 0. Net = 25,480.

**Test 3 -- IFU goods.**
Input: Turnover DZD 6,000,000, sale of goods.
Expected: IFU = 5% × 6,000,000 = 300,000 (> 30,000 minimum).

**Test 4 -- IFU services.**
Input: Turnover DZD 1,500,000, services.
Expected: IFU = 12% × 1,500,000 = 180,000 (> 30,000 minimum).

**Test 5 -- IFU below minimum.**
Input: Turnover DZD 200,000, services.
Expected: 12% × 200,000 = 24,000 < 30,000 ⇒ minimum IFU = **30,000** (`Art. 365 bis CIDTA`, `Art. 29 LF 2025`; DZD 10,000 if auto-entrepreneur).

**Test 6 -- CASNOS at 2026 SNMG floor.**
Input: Self-employed, declared base at 2026 SNMG (`24,000 × 12 = 288,000`).
Expected: CASNOS = 15% × 288,000 = **43,200/year** (2025 at SNMG 20,000: 15% × 240,000 = 36,000/year), due by 30 June.

**Test 7 -- Top-bracket annual IRG.**
Input: Annual taxable income DZD 4,000,000 (real regime).
Expected: 1,106,400 (through 3,840,000) + 35% × (4,000,000 − 3,840,000 = 160,000 = 56,000) = **DZD 1,162,400**.

```oa-check
name: DZ employee monthly IRG with 40% abattement on calculated tax
inputs:
  gross: 120000
  cnas_rate: 9
  scale_band2_cum: 55200
  scale_band3_add: 129600
  band4_floor: 960000
  band4_rate: 30
  abat_rate: 40
  abat_min: 1000
  abat_max: 1500
steps:
  - cnas_employee: pct(gross, cnas_rate)
  - taxable_base_mo: gross - cnas_employee
  - taxable_base_yr: taxable_base_mo * 12
  - scale_irg_yr: scale_band2_cum + scale_band3_add + pct(taxable_base_yr - band4_floor, band4_rate)
  - scale_irg_mo: scale_irg_yr / 12
  - abattement: clamp(pct(scale_irg_mo, abat_rate), abat_min, abat_max)
  - irg_monthly: scale_irg_mo - abattement
  - net_pay: gross - cnas_employee - irg_monthly
expected:
  cnas_employee: 10800
  taxable_base_mo: 109200
  scale_irg_mo: 24160
  abattement: 1500
  irg_monthly: 22660
  net_pay: 86540
```

```oa-check
name: DZ IFU minimum annual tax vs computed tax (2025-2026)
inputs:
  turnover_services: 200000
  services_rate: 12
  min_ifu: 30000
  turnover_auto: 1000000
  auto_rate: 0.5
  min_auto: 10000
steps:
  - services_raw: pct(turnover_services, services_rate)
  - services_due: max(services_raw, min_ifu)
  - auto_raw: pct(turnover_auto, auto_rate)
  - auto_due: max(auto_raw, min_auto)
expected:
  services_raw: 24000
  services_due: 30000
  auto_raw: 5000
  auto_due: 10000
```

## PROHIBITIONS

- NEVER compute IRG without confirming residency.
- NEVER apply the IRG scale to a taxable salary ≤ DZD 30,000/month -- it is exempt (`Art. 104-II.3.a CIDTA`).
- NEVER deduct the 40% salary abattement (DZD 1,000–1,500/month) from the taxable salary base -- it applies **to the calculated tax (`impôt global`)**.
- NEVER apply a spouse or dependent IRG reduction -- none exists under `Art. 104 CIDTA`.
- NEVER deduct business expenses under the IFU micro regime -- IFU is a flat % of turnover.
- NEVER apply abolished TAP (1%/2%) to ordinary businesses -- TAP was repealed effective 1 Jan 2024 (`Arts. 14 & 79 LF 2024`).
- NEVER allow fines, penalties, or income tax itself as a deduction.
- NEVER include VAT (TVA) collected in business income.
- NEVER treat CNAS/CASNOS contributions or provisional instalments as ordinary expenses.
- NEVER present tax calculations as definitive -- always label as estimated, pending professional review.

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
