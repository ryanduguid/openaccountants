---
name: ivory-coast-income-tax
description: Use this skill whenever asked about Côte d'Ivoire (Ivory Coast) personal income tax, salary tax, or self-employed/business income tax. Trigger on phrases like "how much tax do I pay in Côte d'Ivoire", "Ivory Coast income tax", "ITS", "impôt sur les traitements et salaires", "salaire net", "net pay Abidjan", "CNPS contributions", "régime de l'entreprenant", "microentreprise tax", "BIC", "BNC", "taxe sur salaires", "RICF family reduction", "DGI", or any question about computing or filing income tax for an employee, self-employed person, or small business in Côte d'Ivoire. Also trigger when reading an Ivorian payslip or bank statement (FCFA / XOF), computing employer payroll tax, or advising on the entreprenant / microentreprise / réel regimes. This skill covers the post-2024-reform monthly ITS progressive scale, the RICF family-responsibility reduction, employer payroll tax, CNPS social security, business income regimes by turnover, withholding on BNC, filing deadlines, and penalties. ALWAYS read this skill before touching any Ivorian income tax work.
version: 0.3
jurisdiction: CI
tax_year: 2025
tax_year_notes: "Existing examples use the 2025 reference period unless dated separately. The 2026 TEE example and income and BIC filing updates identify their periods."
last_updated: 2026-11-29
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Côte d'Ivoire (Ivory Coast) Income Tax

## Côte d'Ivoire (Ivory Coast) Income Tax -- Skill v0.3

> **Tier 2 — research-verified, NOT yet professionally verified.** All figures are sourced inline to the consolidated Code général des Impôts and Livre de Procédures fiscales (the DGI's 2026 online edition), the annexes fiscales published by the DGBF, the DGI's 2025 tax booklet and fiscal calendar, the CNPS and CLEISS. Items with weak provenance are flagged `[RESEARCH GAP — reviewer to confirm]`. A warranted Ivorian tax practitioner (expert-comptable / conseil fiscal) must sign off before filing.

## Section 1 -- Quick Reference

**Quick Reference**

| Field | Value |
| --- | --- |
| Country | Republic of Côte d'Ivoire (Ivory Coast) |
| Tax | Personal income tax — **ITS** (Impôt sur les Traitements, Salaires, pensions et rentes viagères) on employment; BIC/BNC on business income |
| Currency | West African CFA franc — **XOF / FCFA** only |
| Tax year | Calendar year (1 January -- 31 December) |
| Primary legislation | [DGI Code général des Impôts, 2026 edition](https://cgici.com/), including art. 119 bis for the monthly salary scale effective from 1 January 2024 |
| Tax authority | **Direction Générale des Impôts (DGI)** — dgi.gouv.ci |
| Social security | **Caisse Nationale de Prévoyance Sociale (CNPS)** |
| Filing portal | DGI e-services (e-impots / SIGICI) |
| Salary tax collection | **PAYE** — withheld and remitted monthly by the employer |
| Ordinary BIC results deadline | 30 May for businesses subject to prior visa and 30 June for businesses subject to statutory audit certification. See the separate payment calendar below. [CGI art. 35](https://cgici.com/V2026/page-5.html?V=2020276) and [art. 50](https://cgici.com/V2026/page-6.html?V=2020276) |
| Validated by | Pending — requires sign-off by a warranted Ivorian tax practitioner |
| Validation date | Pending |
| Skill version | 0.3 |

> **Côte d'Ivoire DOES have a personal income tax.** Salaries are taxable when the earner is domiciled in Côte d'Ivoire, wherever the work is done or the employer sits, and when an earner domiciled abroad works in Côte d'Ivoire; pensions and annuities can be taxable by the beneficiary's Ivorian domicile or the payer's Ivorian domicile or establishment, subject to treaties  _(CGI art. 115, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/)_

The ordinary art. 255 annual IGR return is suspended until the general reform is completed. Check special declarations and income-category obligations separately. For taxable salaries paid from abroad to an Ivorian-domiciled person, art. 121(2) sets out self-calculation and payment under the withholding schedule. [CGI art. 255](https://cgici.com/V2026/page-69.html?V=2020276) · [CGI arts. 121–122](https://cgici.com/V2026/page-25.html?V=2020276) · [DGI fiscal calendar](https://www.dgi.gouv.ci/assets/documents/CALENDRIER.pdf)

### CRITICAL — which scale is current

A 2023/2024 reform (**Ordonnance n°2023-719**, effective **1 Jan 2024**) **merged** the three former salary levies — *IS/ITS*, *Contribution Nationale (CN)*, and *Impôt Général sur le Revenu (IGR)* — into a **single monthly progressive tax on salaries ("ITS")**. Many calculator/SEO sites still publish the **pre-2024 (abolished)** barème (0/10/15/20/25/35/60% plus separate 1.5% IGR + 1.5% CN). **Do NOT use the old scale.** The scale below is read in CGI art. 119 bis as consolidated by the DGI (cgici.com) and in the DGI's 2025 tax booklet; the 2025 and 2026 annexes fiscales leave it unchanged.

### ITS — Current Monthly Progressive Scale (per Art. 119 bis)

Applied **monthly**, per taxpayer (spouses taxed separately).

**ITS Monthly Progressive Scale**  _(Source: CGI art. 119 bis (Ordonnance n°2023-719, art. 1), DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/; DGI, Impôts et taxes en Côte d'Ivoire, édition 2025, p. 16 — https://www.dgi.gouv.ci/assets/documents/IMPOTS%20ET%20TAXES%20EN%20COTE%20D%27IVOIRE%20.pdf)_

| Monthly taxable income (FCFA) | Rate | Cumulative tax at top of band (FCFA) |
| --- | --- | --- |
| 0 -- 75,000 | 0% | 0 |
| 75,001 -- 240,000 | 16% | 26,400 |
| 240,001 -- 800,000 | 21% | 144,000 |
| 800,001 -- 2,400,000 | 24% | 528,000 |
| 2,400,001 -- 8,000,000 | 28% | 2,096,000 |
| Above 8,000,000 | 32% | — |

**Cumulative-tax check (recomputed):**
- 75,000 → 0
- 240,000 → 0 + (240,000−75,000)×16% = 165,000×0.16 = **26,400** ✓
- 800,000 → 26,400 + (800,000−240,000)×21% = 560,000×0.21 = 117,600 → **144,000** ✓
- 2,400,000 → 144,000 + (2,400,000−800,000)×24% = 1,600,000×0.24 = 384,000 → **528,000** ✓
- 8,000,000 → 528,000 + (8,000,000−2,400,000)×28% = 5,600,000×0.28 = 1,568,000 → **2,096,000** ✓

### RICF — Family-Responsibility Reduction (replaces old quotient familial)

A flat **monthly reduction** of the computed gross ITS, by number of "parts" (shares), capped at 5 parts.

**RICF reduction by parts**  _(Source: CGI art. 120 1°, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/; DGI, Impôts et taxes en Côte d'Ivoire, édition 2025, pp. 17-18 — https://www.dgi.gouv.ci/assets/documents/IMPOTS%20ET%20TAXES%20EN%20COTE%20D%27IVOIRE%20.pdf)_

| Parts | Monthly reduction (FCFA) |
| --- | --- |
| 1.0 | 0 |
| 2.0 | 11,000 |
| 3.0 | 22,000 |
| 4.0 | 33,000 |
| 5.0 (max) | 44,000 |

**Shares (parts) allocation:**

**Shares (parts) allocation**  _(Source: CGI art. 120 2°, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/)_

| Situation | Parts |
| --- | --- |
| Single / divorced / widowed, no children | 1.0 |
| Married, no children | 2.0 |
| Single / divorced, 1 child | 2.0 |
| Married / widowed, 1 child | 2.5 |
| Each additional dependent child | +0.5 |
| Minor/infirm adult dependent | +1.0 |
| **Maximum** | **5.0** |

- **Over-70 retirees additional reduction** — 75% reduction of the tax computed after the RICF (art. 120 1°). Employer contributions to complementary pension and provident schemes are exempt within one tenth of gross monthly taxable pay, excluding benefits in kind, and 320,000 FCFA a month (art. 116-9, as amended by Ordonnance n°2023-719)  _(CGI arts. 116 and 120, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/)_

### Conservative Defaults

**Conservative Defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown number of parts / family situation | Use **1.0 part** (zero RICF reduction) — never inflate parts without proof |
| Unknown resident vs non-resident | STOP — do not compute (see Refusal R-CI-3) |
| Unknown local vs expatriate (employer payroll tax) | Treat as **local** (2.8%) and flag for reviewer |
| Unknown business regime | Classify by turnover; if turnover unknown, STOP |
| Unknown whether allowance is taxable | Treat as **taxable** (reform removed most abatements) |
| Unknown benefit-in-kind value | Flag for reviewer (use DGI scheduled deemed values) |
| Unknown CNPS ceiling applicability | Apply the relevant ceiling; never exceed it |

## Section 2 -- Required Inputs and Refusal Catalogue

### Required Inputs

**Minimum viable (employee)** — full-year payslips (bulletins de paie) or a bank statement showing net salary, plus family situation (parts) and local/expat status.

**Minimum viable (self-employed/business)** — bank statement for the full tax year (CSV/PDF/text) **and** annual turnover (chiffre d'affaires TTC), which determines the regime.

**Recommended** — employer's monthly ITS returns (état 301 / déclaration), CNPS statements, invoices, prior-year DGI assessment, CGA membership status (halves several rates).

**Ideal** — complete income/expenditure account, asset register, benefit-in-kind schedule (housing/water/electricity/A-C), withholding certificates (BNC).

**Refusal if minimum is missing — SOFT WARN.** No bank statement or payslips at all = hard stop. Bank statement only, no invoices = proceed with reviewer warning: "Produced from bank statement alone — reviewer must verify all deductions are supported and the wholly-and-exclusively / professional-purpose test is met."

### Refusal Catalogue

- **R-CI-1** — Family situation (parts) unknown. "The RICF reduction depends on the number of parts. Compute provisionally at 1.0 part (no reduction) and flag, or obtain the family situation before finalising."
- **R-CI-2** — Companies / partnerships. "This skill covers individuals (employees, sole proprietors, liberal professions). Sociétés (SA, SARL, SAS) file corporate IS returns. Escalate to an expert-comptable."
- **R-CI-3** — Non-resident / expatriate complex cases. "Non-resident taxation, treaty relief, and split-year residence have distinct rules. Out of scope. Escalate."
- **R-CI-4** — Capital gains on property/shares. "Gains on buildings and shares need specialised analysis; no separate individual capital gains rate was found in the CGI. Escalate."
- **R-CI-5** — Arrears / DGI enforcement (mise en demeure, taxation d'office). "Penalties escalate to a 100% surcharge plus interest. Do not advise — escalate to an expert-comptable immediately."
- **R-CI-6** — VAT (TVA) return requested. "This skill covers income tax only. TVA standard rate is 18% (CGI art. 359) — use a dedicated VAT skill."

## Section 3 -- Transaction Pattern Library

Deterministic pre-classifier. Match by case-insensitive substring on the counterparty/description as it appears in the FCFA bank statement. If multiple match, use the most specific. If none match, fall through to Tier 1 rules (Section 5).

### 3.1 Income Patterns (Credits)

**Income Patterns (Credits)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALAIRE, PAIE, REMUNERATION, [employer name] VIREMENT | Employment income (ITS, PAYE) | Already net if PAYE withheld; reconcile to gross |
| HONORAIRES, PRESTATION, FACTURE, CONSULTING | Business income (BNC/BIC) | Professional fees — self-employed |
| VIREMENT CLIENT, REGLEMENT FACTURE | Business income | If TVA-registered, extract net of 18% TVA |
| STRIPE, PAYPAL, WISE, FLUTTERWAVE, PAYSTACK PAYOUT | Business income | Platform payout — match to invoices |
| WAVE, ORANGE MONEY, MTN MOMO, MOOV MONEY (received) | Business income (if business) | Mobile-money inflow — confirm business vs personal |
| LOYER RECU, LOCATION | Rental income | Not business income — separate schedule |
| INTERETS, INTERET CREDITEUR | Investment income | Interest |
| DIVIDENDES | Investment income | Dividend |
| REMBOURSEMENT DGI, RISTOURNE IMPOT | EXCLUDE | Tax refund — not income |
| SUBVENTION (capital) | EXCLUDE unless revenue grant | Capital grants exclude; revenue grants = income |

### 3.2 Expense Patterns (Debits) -- Deductible business expenses (réel regimes)

**Deductible business expenses**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| LOYER BUREAU, LOCATION LOCAL | Office rent | Deductible | Dedicated business premises |
| ASSURANCE PRO, RC PRO | Professional insurance | Deductible |  |
| EXPERT-COMPTABLE, COMPTABLE, AUDIT, CGA | Accountancy fees | Deductible | CGA membership also halves certain regime rates |
| AVOCAT, NOTAIRE, JURIDIQUE (business) | Legal fees | Deductible | Business-related only |
| FOURNITURES BUREAU, PAPETERIE | Office supplies | Deductible |  |
| PUBLICITE, MARKETING, GOOGLE ADS, META ADS | Marketing | Deductible |  |
| FORMATION, SEMINAIRE | Training | Deductible | Relating to current activity |
| FRAIS BANCAIRES, COMMISSION BANCAIRE | Bank charges | Deductible | Business account |
| HEBERGEMENT WEB, NOM DE DOMAINE, AWS, OVH | IT infrastructure | Deductible |  |

### 3.3 Expense Patterns (Debits) -- Software / SaaS

**Software / SaaS expenses**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| MICROSOFT 365, GOOGLE WORKSPACE | Software subscription | Deductible | Recurring = operating expense |
| ADOBE, CANVA, ZOOM, SLACK, NOTION | Software subscription | Deductible |  |
| ANTHROPIC, OPENAI, GITHUB | Software subscription | Deductible |  |

### 3.4 Expense Patterns (Debits) -- Utilities (may need apportionment)

**Utilities**

| Pattern | Category | Tier | Notes |
| --- | --- | --- | --- |
| CIE (Compagnie Ivoirienne d'Électricité) | Electricity | T2 if home office | 100% if dedicated premises; apportion if home |
| SODECI | Water | T2 if home office | Apportion if mixed |
| ORANGE CI, MTN CI, MOOV AFRICA | Telecoms / internet | T2 | Business-use portion only; default 0% if mixed |

### 3.5 Expense Patterns (Debits) -- Travel & vehicle

**Travel & vehicle**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| AIR COTE D'IVOIRE, ASKY, AIR FRANCE | Flights | Deductible if business travel | Wholly business purpose |
| HOTEL, BOOKING.COM | Accommodation | Deductible if business |  |
| YANGO, UBER, TAXI, WORO-WORO, GBAKA | Local transport | Deductible if business |  |
| TOTAL, SHELL, PETROCI, CARBURANT | Vehicle fuel | T2 — business % only | Requires log |

### 3.6 Expense Patterns (Debits) -- NOT deductible

**Not deductible**

| Pattern | Category | Treatment | Notes |
| --- | --- | --- | --- |
| RESTAURANT, MAQUIS, DEJEUNER CLIENT | Entertainment / meals | Not deductible | Personal/representation |
| SUPERMARCHE, PROSUMA, CARREFOUR, CASH CENTER | Personal / groceries | Not deductible | Private living costs |
| AMENDE, PENALITE, CONTRAVENTION | Fines/penalties | Not deductible | Public policy |
| IMPOT, DGI PAIEMENT, ITS, TVA | Tax payments | Not deductible | Tax cannot reduce income |
| PRELEVEMENT PERSONNEL, RETRAIT GAB (personal) | Drawings | Not deductible | Not an expense |

### 3.7 Exclusions (neither income nor expense)

**Exclusions**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| VIREMENT INTERNE, ENTRE MES COMPTES | EXCLUDE | Own-account transfer |
| REMBOURSEMENT PRET, PRINCIPAL CREDIT | EXCLUDE | Loan principal movement |
| CNPS, COTISATION SOCIALE | CNPS deduction line | Employee CNPS reduces taxable base via payroll — not a business expense line |
| TVA PAIEMENT, DGI TVA | EXCLUDE | VAT liability payment |

### 3.8 Ivorian Banks & Mobile Money -- Statement Format Reference

**Bank/mobile money formats**

| Provider | Common patterns | Notes |
| --- | --- | --- |
| SGBCI / Société Générale CI | VIREMENT, PRELEVEMENT, COMMISSION | PDF/CSV; description holds counterparty |
| Ecobank CI | TRANSFER, FRAIS, CARTE | PDF/CSV |
| NSIA Banque / BICICI | VIREMENT, AGIOS | PDF |
| Orange Money / MTN MoMo / Moov Money / Wave | DEPOT, RETRAIT, TRANSFERT, PAIEMENT MARCHAND | Mobile-money; confirm business vs personal |

## Section 4 -- Worked Examples

All amounts in **FCFA (XOF)**. ITS scale and RICF per Section 1.

### Example 1 -- Mid-range salaried employee, single (1 part)

**Input line:**
`30/04/2025 ; SGBCI VIREMENT ; EMPLOYEUR SARL TECHCI ; SALAIRE AVRIL ; +280 825 ; XOF`

**Reasoning.** Monthly taxable salary **350,000** (gross taxable; the credit shown is net after PAYE+CNPS — reconcile to gross of 350,000).
- ITS gross = 26,400 + (350,000 − 240,000) × 21% = 26,400 + 110,000 × 0.21 = 26,400 + 23,100 = **49,500**
- RICF, 1 part = **0** → net ITS = **49,500**
- CNPS pension employee 6.3% × 350,000 = **22,050** (below 3,375,000 ceiling)
- Net pay = 350,000 − 49,500 − 22,050 = **278,450**

**Classification:** ITS withheld 49,500; CNPS employee 22,050; net pay 278,450.

> (The bank credit 280,825 differs from 278,450 only if employer also reimburses a non-taxable allowance — flag if material.)

### Example 2 -- Same salary, married with 2 children (3.0 parts)

**Input:** Monthly taxable salary **350,000**; married, 2 dependent children → parts = 2.0 (married, 1 child = 2.5) + 0.5 (2nd child) = **3.0 parts**.
- ITS gross = **49,500** (as Example 1)
- RICF, 3 parts = **22,000** → net ITS = 49,500 − 22,000 = **27,500**
- CNPS employee 6.3% × 350,000 = **22,050**
- Net pay = 350,000 − 27,500 − 22,050 = **300,450**

**Classification:** ITS 27,500; CNPS 22,050; net pay 300,450.

### Example 3 -- Higher earner, married no children (2.0 parts)

**Input:** Monthly taxable salary **1,000,000**; married, no children → **2.0 parts**.
- ITS gross = 144,000 + (1,000,000 − 800,000) × 24% = 144,000 + 200,000 × 0.24 = 144,000 + 48,000 = **192,000**
- RICF, 2 parts = **11,000** → net ITS = **181,000**
- CNPS pension employee 6.3% × 1,000,000 = **63,000** (below 3,375,000 ceiling)
- Net pay = 1,000,000 − 181,000 − 63,000 = **756,000**

**Classification:** ITS 181,000; CNPS 63,000; net pay 756,000.

### Example 4 -- Employer payroll tax (taxe sur salaires), expatriate

**Input:** Employer employs one expatriate on monthly taxable remuneration **1,000,000**.
- Expatriate employer payroll tax = 12% × 1,000,000 = **120,000** (CGI art. 146 as reset by the 2025 annexe fiscale, art. 16-3; the 20% abatement of the base was removed by Ordonnance n°2023-719)
- (Local employee equivalent would be 2.8% × 1,000,000 = **28,000**)

**Classification:** Employer-borne taxe sur salaires = 120,000 (expat) — this is an employer cost, NOT withheld from the employee.

### Example 5 -- Self-employed consultant, BNC, resident withholding

**Input line:**
`15/06/2025 ; ECOBANK VIREMENT ; CLIENT BTP CI ; HONORAIRES FACTURE 2025-014 ; +925 000 ; XOF`

**Reasoning.** Registered resident liberal professional (BNC). The payer withholds **7.5%** WHT at source on the gross fee (CGI arts. 92 et seq. and 93; DGI booklet 2025 p. 15). If the gross invoice was 1,000,000, then WHT = 75,000 and the net received = 925,000. The BNC profit is taxed under the réel regime at **25%** (CGI art. 90); the 7.5% is a creditable advance, not final, for residents.

**Classification:** Gross fee 1,000,000; WHT credit 75,000; net received 925,000. Annual BNC profit taxed at 25% with WHT credited.

### Example 6 -- Régime de l'entreprenant, Taxe d'État (TEE), 2026

**Input:** Service provider, annual turnover **30,000,000 FCFA TTC**, NOT a CGA member.
- Falls in entreprenant TEE band (5,000,001–50,000,000). Services rate = **5%** (commerce/retail would be 4%).
- Annual TEE = 5% × 30,000,000 = **1,500,000**
- Once the annual tax is fixed, four equal instalments of **375,000** are due by **31 March, 30 June, 30 September and 30 November**. Until assessment, art. 79 uses one quarter of the preceding year's annual tax per payment. Reconcile when the current tax is fixed. [CGI art. 79](https://cgici.com/V2026/page-128.html?V=2020276) · [2026 fiscal annex art. 36](https://www.dgbf.ci/wp-content/uploads/2025/12/Annexe-1-Annexe-Fiscale-2026.pdf)
- An eligible Centre de Gestion Agréé (CGA) member pays **750,000** annual tax, or **187,500** per instalment once assessed. Verify membership timing and conditions. [CGI art. 80](https://cgici.com/V2026/page-128.html?V=2020276)

**Classification:** TEE 1,500,000 for 2026, or 750,000 with the qualifying CGA reduction.

## Section 5 -- Tier 1 Rules (When Data Is Clear)

### 5.1 ITS taxable base

- **ITS taxable base composition** — Includes all cash remuneration — base salary, living/housing allowances, bonuses, and employer-paid social contributions. The 2024 reform eliminated the former 20% abatement / standard employment-expense deduction. Benefits in kind (housing, electricity, water, A/C) are taxed at DGI deemed scheduled values.  _(CGI arts. 116 and 118, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/; annexe fiscale 2025, art. 16, on the removed 20% abatement — https://www.dgbf.ci/wp-content/uploads/2025/01/Annexe1-Annexe-Fiscale.pdf)_

**Some non-taxable thresholds**  _(CGI art. 116, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/)_

| Item | Exempt up to |
| --- | --- |
| Transport allowance | Exempt up to the amount fixed by joint order of the Employment and Budget ministers (art. 116-10); the 30,000 FCFA/month commonly reported was not read in a primary text `[RESEARCH GAP — reviewer to confirm]` |
| Special allowances for job-related expenses actually used for that purpose | Up to one tenth of total remuneration, allowances included (art. 116-1) |
| Employer contributions to complementary pension and provident schemes | Within one tenth of gross monthly taxable pay (excluding benefits in kind) and 320,000 FCFA a month, so 3,840,000 FCFA a year (art. 116-9) |
| Trainee indemnity | Exempt for up to six months on the part of the monthly indemnity up to 150,000 FCFA (art. 116-12) |

### 5.2 ITS computation order

- **ITS computation order** — 1. Determine monthly taxable income (Section 5.1). 2. Apply the progressive scale (Section 1) → gross ITS. 3. Subtract the RICF reduction for the number of parts (max 5). 4. If retiree over 70: apply the further 75% reduction (Section 1). 5. Result = monthly ITS withheld by employer (PAYE).

### 5.3 Employer payroll tax (taxe sur salaires, employer-borne)

**Employer payroll tax rates**  _(Annexe fiscale à la Loi de Finances n° 2024-1109 du 18 décembre 2024, art. 16 (CGI art. 146) — https://www.dgbf.ci/wp-content/uploads/2025/01/Annexe1-Annexe-Fiscale.pdf; CGI art. 146, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/)_

| Component | Local staff | Expatriate staff |
| --- | --- | --- |
| Contribution employeur proprement dite | — | 9.2% |
| Contribution nationale pour le développement économique, culturel et social | 1.2% | 1.2% |
| Taxe d'apprentissage | 0.4% | 0.4% |
| Taxe additionnelle pour la formation professionnelle continue | 1.2% | 1.2% |
| **Total on total taxable remuneration** | **2.8%** | **12%** |

- **The total is inclusive — do not add FDFP on top** — The taxe d'apprentissage and the taxe additionnelle formation professionnelle continue are components of the 2.8% / 12%, not further charges. Adding a separate 1.6% FDFP levy overstates a local employer's tax cost by 57%. The two columns sum exactly (1.2 + 0.4 + 1.2 = 2.8; 9.2 + 1.2 + 0.4 + 1.2 = 12.0)  _(Annexe fiscale à la Loi de Finances n° 2024-1109, art. 16 — CGI art. 146)_
- **Taxe d'apprentissage cut for 2025** — Art. 16(2) of the annexe replaces "0,50%" with "0,40%" in the second paragraph of CGI art. 143; a 0.5% figure is the pre-2025 rate  _(Annexe fiscale à la Loi de Finances n° 2024-1109, art. 16(2))_
- **Former reduction eliminated / employer cost note** — The 20% abatement was abolished by Ordonnance n° 2023-719 and the base is gross taxable remuneration; art. 16 of the 2025 annexe re-set the component rates so that the customary 2.8% and 12% totals are maintained on that unabated base. This is an employer cost — not withheld from the employee.  _(Annexe fiscale à la Loi de Finances n° 2024-1109, art. 16; CGI art. 146 — https://cgici.com/)_

### 5.4 CNPS social security

**CNPS contribution branches**  _(Source: CNPS, Employeur (rates, ceilings, base and deadlines) — https://www.cnps.ci/employeur; CLEISS, Les cotisations en Côte d'Ivoire, 1 January 2025 — https://www.cleiss.fr/docs/cotisations/cotedivoire.html)_

| Branch | Employee | Employer | Combined | Monthly ceiling (FCFA) |
| --- | --- | --- | --- | --- |
| Retirement / pension | 6.3% | 7.7% | **14.0%** | 3,375,000 |
| Family allowances (incl. maternity) | — | 5.75% | 5.75% | 70,000 |
| Work-injury (accidents du travail) | — | 2% to 5% (by risk) | 2%–5% | 70,000 |

**Arithmetic check:** pension employee 6.3% + employer 7.7% = **14.0%** combined ✓. Note the two ceilings: pension capped at **3,375,000/month**; family-allowance and work-injury capped at **70,000/month**. The pension ceiling is 45 times the SMIG (CNPS); with the SMIG at 75,000 FCFA since 1 January 2023 that is 3,375,000 FCFA (CLEISS), although the CNPS employer page still prints the pre-2023 figure of 1,647,315 FCFA and a 60,000 FCFA SMIG.

### 5.5 Minimum wage (SMIG)

- **SMIG** — 75,000 FCFA/month FCFA/month  _(Décret n°2022-986, in force since 1 Jan 2023; no revaluation as of 2026 (guidedufonctionnaire.com; sikafinance.com))_
- **SMAG (agricultural minimum)** — 39,960 FCFA/month FCFA/month  _(guidedufonctionnaire.com; sikafinance.com)_
- **SMIG equals 0% ITS band ceiling** — SMIG equals the 0% ITS band ceiling, so minimum-wage earners pay no ITS.

### 5.6 Business income regimes (by annual turnover, CA TTC)

**Business income regimes by turnover**  _(Sources: CGI arts. 34, 45, 71 bis, 73 and 77, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/; DGI, Impôts et taxes en Côte d'Ivoire, édition 2025, pp. 9-13 and 127-128 — https://www.dgi.gouv.ci/assets/documents/IMPOTS%20ET%20TAXES%20EN%20COTE%20D%27IVOIRE%20.pdf)_

| Regime | Turnover band (FCFA TTC) | Tax |
| --- | --- | --- |
| **Entreprenant — TCE (Taxe Communale)** | ≤ 5,000,000 | **2%** of turnover (commerce and trading) or **2.5%** (other activities, services included); street and market traders under 1,200,000 pay a forfait set by the municipal council (DGI booklet pp. 127-128) |
| **Entreprenant — TEE (Taxe d'État)** | 5,000,001 – 50,000,000 | **5%** of turnover TTC, **4%** for commerce and trading (CGI art. 77); replaces patente, profit tax and VAT (art. 72). Paid in twelfths by the 10th of each month in 2025; the 2026 annexe fiscale (art. 36, amending CGI art. 79) moves payment to four equal fractions due 31 March, 30 June, 30 September and 30 November |
| **Microentreprises** | 50,000,001 – 200,000,000 | **6%** of turnover TTC; **4%** for CGA members and taxpayers whose accounts are kept by an expert-comptable under a DGI convention (CGI art. 71 bis, as amended by the 2025 annexe fiscale) |
| **Réel Simplifié (RSI)** | 200,000,001 – 500,000,000 (CGI art. 45) | BIC/BNC at standard rate |
| **Réel Normal (RNI)** | > 500,000,000 (CGI art. 34); a business stays in the regime until turnover has been below the limit for three consecutive years, one for new businesses | BIC/BNC at standard rate |

The bands are read in the consolidated CGI (arts. 34, 45, 71 bis and 73); the 7% and 5% microenterprise rates quoted by secondary sources are the pre-2025 rates.

### 5.7 Profit-tax rates (réel regimes) and minimum tax

**Profit-tax rates and minimum tax**  _(Source: CGI arts. 39, 51 and 90, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/; DGI, Impôts et taxes en Côte d'Ivoire, édition 2025, pp. 8-9 and 13-15 — https://www.dgi.gouv.ci/assets/documents/IMPOTS%20ET%20TAXES%20EN%20COTE%20D%27IVOIRE%20.pdf)_

| Item | Rate |
| --- | --- |
| BIC / standard profit tax (general) | **25%** |
| Telecom / IT / communications, and gambling | **30%** (art. 51) |
| BNC (liberal professions) | **25%** (art. 90) |
| Minimum tax (IMF, réel normal) | **0.5% of turnover TTC**, floor **3,000,000** (500,000 for service stations and butane distributors), cap **35,000,000** FCFA (art. 39; the simplified regime's IMF is also 0.5% with a 3,000,000 floor, art. 53) |

### 5.8 Withholding on BNC service payments

**Withholding on BNC service payments**  _(Source: CGI arts. 92 and 93, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/; DGI, Impôts et taxes en Côte d'Ivoire, édition 2025, pp. 14-15 — https://www.dgi.gouv.ci/assets/documents/IMPOTS%20ET%20TAXES%20EN%20COTE%20D%27IVOIRE%20.pdf)_

| Payee | WHT rate | Final? |
| --- | --- | --- |
| Registered resident (non-salaried professionals, medical and paramedical included) | **7.5%** of gross amounts paid (arts. 92 et seq. and 93) | Creditable advance (not final) |
| Non-resident / no professional establishment in CI | **25%** of the net amount after a 20% deduction from gross receipts (art. 92-1 d) and 92-2 a)), subject to treaties | **Final (libératoire)** |

### 5.9 Other individual taxes

**Other individual taxes**

| Tax | Rate |
| --- | --- |
| VAT (TVA), standard | **18%** on a tax-exclusive base; 9% on milk, infant milk and durum-wheat pasta (CGI art. 359) |
| Capital gains — buildings sold by individuals | No separate individual rate was found in the consolidated CGI or the DGI booklet; the 17% quoted by commercial summaries was not traced `[RESEARCH GAP — reviewer to confirm]` |
| Capital gains — generally (other) | Gains realised in a business fall in BIC/BNC profit (CGI arts. 1 et seq.); treatment of private share gains not read `[RESEARCH GAP — reviewer to confirm]` |

## Section 6 -- Tier 2 Catalogue (Reviewer Judgement Required)

### 6.1 Number of parts (RICF)

- Confirm marital status, number and ages of dependent children, and any infirm/adult dependents.
- **Conservative default:** 1.0 part (no reduction) until family situation documented.
- Flag: max 5.0 parts; over-70 retiree 75% second reduction.

### 6.2 Benefits in kind

- Housing, electricity, water, A/C valued at DGI scheduled deemed amounts, added to the ITS base.
- **Conservative default:** flag for reviewer to apply the correct deemed value. `[RESEARCH GAP — DGI deemed BIK scale values not reproduced here; reviewer to source.]`

### 6.3 Local vs expatriate (employer payroll tax)

- 2.8% (local) vs 12% (expat) materially changes employer cost.
- **Conservative default:** local (2.8%) and flag.

### 6.4 Business regime classification

- Driven by turnover TTC and CGA membership. CGA membership halves entreprenant TEE and microentreprise rates.
- Flag if turnover is near a band boundary or CGA status is unconfirmed.

### 6.5 Home-office / mixed-use utilities (réel regimes)

- CIE (electricity), SODECI (water), telecoms apportioned to business-use %.
- **Conservative default:** 0% until a documented, reasonable basis is provided.

### 6.6 Vehicle business use

- Fuel/insurance/maintenance apportioned to business %; requires a log.
- **Conservative default:** 0% until log provided.

### 6.7 BNC withholding credit vs final tax

- 7.5% resident WHT is creditable; 20% non-resident WHT is final. Confirm payee status.

## Section 7 -- Excel Working Paper Template

```
CÔTE D'IVOIRE INCOME TAX -- WORKING PAPER (FCFA)
Tax Year: 2025
Client: ___________________________
Type: Employee (ITS) / Self-employed (BNC/BIC) / Entreprenant / Microentreprise
Family parts (RICF): ______   Local / Expatriate: ______   CGA member: Y / N

==== A. EMPLOYEE — MONTHLY ITS ====
  A1. Gross taxable salary (incl. taxable allowances, BIK)   ___________
  A2. ITS gross (progressive scale)                          ___________
  A3. Less RICF reduction (by parts)                         ___________
  A4. Less over-70 retiree reduction (75%, if applicable)    ___________
  A5. ITS withheld = A2 - A3 - A4                            ___________
  A6. CNPS employee pension (6.3%, ceiling 3,375,000)        ___________
  A7. NET PAY = A1 - A5 - A6                                 ___________

  Employer-borne (memo):
  A8. Taxe sur salaires (2.8% local / 12% expat)             ___________
  A9. CNPS employer pension 7.7%                             ___________
  A10. CNPS family allowance 5.75% (ceiling 70,000)          ___________
  A11. CNPS work-injury 2%-5% (ceiling 70,000)               ___________

==== B. SELF-EMPLOYED — BUSINESS INCOME ====
  B1. Annual turnover TTC                                    ___________
  B2. Regime (TCE/TEE/Micro/RSI/RNI)                         ___________
  B3a. Entreprenant/Micro turnover tax (rate x B1)           ___________
  B3b. OR réel net profit                                    ___________
  B3c. Profit tax @25% (or 30% telecom/IT)                   ___________
  B4. Minimum tax IMF (0.5% turnover; floor 3,000,000;
      cap 35,000,000) — pay the higher of B3c and B4         ___________
  B5. Less BNC WHT credit (7.5% resident, advance)           ___________
  B6. Tax due                                                ___________

REVIEWER FLAGS:
  [ ] Family parts confirmed (max 5)?
  [ ] Local vs expatriate confirmed?
  [ ] CGA membership confirmed?
  [ ] Benefits in kind valued per DGI scale?
  [ ] Correct business regime by turnover?
  [ ] CNPS ceilings applied (3,375,000 / 70,000)?
  [ ] BNC WHT credit vs final tax determined?
  [ ] Pre-2024 (abolished) salary scale NOT used?
```

## Section 8 -- Bank Statement / Payslip Reading Guide

### Ivorian formats

**Bank statement / payslip formats**

| Source | Format | Key fields | Notes |
| --- | --- | --- | --- |
| SGBCI / Société Générale | PDF, CSV | Date, Libellé, Débit, Crédit, Solde | Date DD/MM/YYYY; counterparty in Libellé |
| Ecobank CI | PDF, CSV | Date, Description, Amount, Balance |  |
| NSIA / BICICI | PDF | Date, Libellé, Montant | Shorter descriptions |
| Mobile money (Orange/MTN/Moov/Wave) | CSV/PDF | Date, Type, Montant, Numéro | DEPOT/RETRAIT/TRANSFERT; confirm business vs personal |
| Payslip (bulletin de paie) | PDF | Salaire brut, ITS, CNPS, Net à payer | ITS = withheld income tax; CNPS = social security |

### Key French / Ivorian terms

**Key French / Ivorian terms**

| Term | English | Classification hint |
| --- | --- | --- |
| VIREMENT | Transfer | Check direction (income/expense) |
| PRELEVEMENT | Direct debit | Recurring expense |
| SALAIRE BRUT / NET | Gross / net salary | Reconcile gross → net via ITS + CNPS |
| ITS | Income tax on salary | Tax withheld (not a deductible expense) |
| CNPS / COTISATION | Social security | Employee 6.3% pension reduces net pay |
| HONORAIRES | Professional fees | Business income (BNC) |
| AGIOS / FRAIS / COMMISSION | Bank charges | Deductible (business account) |
| RETENUE A LA SOURCE | Withholding tax | BNC WHT (7.5% / 20%) |
| TVA | VAT (18%) | Liability/recoverable — not income/expense |

## Section 9 -- Onboarding Fallback

If the client provides a bank statement/payslips but cannot answer onboarding questions immediately:

1. Classify all transactions using the pattern library (Section 3).
2. Mark all Tier 2 items "PENDING — reviewer must confirm".
3. Apply conservative defaults (Section 1) — including **1.0 part** for RICF.
4. Generate the working paper (Section 7) with flags.
5. Present these questions:

```
ONBOARDING QUESTIONS -- CÔTE D'IVOIRE INCOME TAX
1. Are you an employee (ITS via payroll) or self-employed/business owner?
2. Family situation: single/married/divorced/widowed? Number and ages of dependent children? Any infirm adult dependents?
3. Are you a local employee or an expatriate?
4. (Self-employed) What is your annual turnover (chiffre d'affaires TTC)?
5. Are you a member of a Centre de Gestion Agréé (CGA)?
6. Any benefits in kind (housing, electricity, water, A/C provided by employer)?
7. Any non-salary income (rental, interest, dividends)?
8. (Self-employed) Any withholding tax (retenue à la source) suffered on your fees?
9. Are you resident in Côte d'Ivoire for the full tax year?
10. Are you over 70 and receiving a pension?
```

## Section 10 -- Reference Material

### Key legislation / authority references

**Key legislation / authority references**

| Topic | Reference |
| --- | --- |
| Merged ITS salary scale (current) | Ordonnance n°2023-719 du 13 sept. 2023, Art. 119 bis (eff. 1 Jan 2024) |
| Current progressive salary scale | [DGI CGI 2026 edition, art. 119 bis](https://cgici.com/V2026/page-326.html?V=2020276) |
| Salary scale & RICF figures | CGI arts. 119 bis and 120, DGI consolidated edition (cgici.com); DGI booklet 2025 pp. 16-18 |
| Employer payroll tax (2.8%/12%) | CGI art. 146 (DGI consolidated edition); annexe fiscale 2025, art. 16-3 |
| CNPS contributions & ceilings | CNPS, Employeur (cnps.ci); CLEISS, Les cotisations en Côte d'Ivoire |
| Business regimes by turnover | CGI arts. 34, 45, 71 bis, 73 and 77; DGI booklet 2025 |
| Corporate/BIC rate & IMF minimum tax | CGI arts. 39 and 51; DGI booklet 2025 pp. 8-9 |
| BNC withholding (7.5% / 25% non-resident) | CGI arts. 92 and 93; DGI booklet 2025 pp. 14-15 |
| SMIG / SMAG | Décret n°2022-986; guidedufonctionnaire.com; sikafinance.com |
| Ordinary annual BIC results filing dates | CGI arts. 35 and 50. See the separate payment schedule below. |
| Penalties | Livre de Procédures fiscales arts. 161 to 163 (DGI consolidated edition, cgici.com) |

### Filing, payment, administration

- **Tax year = calendar year.** Salary tax is **withheld monthly by the employer (PAYE)** on each employee's own pay and parts (CGI arts. 119 bis and 120); the employer files monthly returns for both the employee ITS and the employer contributions, an annual salary summary (état 301) by 30 May, or 30 June where the accounts are audited, and an ITS regularisation statement in February. Employees with a local employer generally do not file a separate return  _(DGI, Calendrier des obligations fiscales, pp. 17-20 — https://www.dgi.gouv.ci/assets/documents/CALENDRIER.pdf; CGI art. 138 — https://cgici.com/)_
- **Monthly payment due dates (for the preceding month):** taxpayers of the centres des impôts — **15th**; entreprenant (TEE) and microenterprise taxpayers — **10th**; taxpayers of the large and medium enterprise directorates (DGE/DME) — **10th** for industrial, oil and mining companies, **15th** for commercial companies, **20th** for service providers. Art. 126 permits half-year payment when monthly ITS withholding is at most 10,000 FCFA, by 15 July or 15 January. If withholding exceeds 5,000 FCFA in a month, the article accelerates all withholding for the semester to the first 15 days of the following month. [CGI art. 126](https://cgici.com/V2026/page-26.html?V=2020276)  _(DGI, Calendrier des obligations fiscales, pp. 17-19 — https://www.dgi.gouv.ci/assets/documents/CALENDRIER.pdf)_
- **BIC annual results.** The statutory due date is 30 June for businesses subject to statutory audit certification and 30 May for other businesses in both real regimes. The DGI's 29 October 2026 notice extended financial statement filing for the year ended 31 December 2025 to 30 October 2026 for both certification and prior-visa cohorts. Verify any extension to results returns or separate obligations independently. [CGI arts. 35–36](https://cgici.com/V2026/page-5.html?V=2020276) · [CGI arts. 49 bis and 50](https://cgici.com/V2026/page-6.html?V=2020276) · [DGI notice 244](https://www.dgi.gouv.ci/#/liste-communiques)
- **BIC payment.** Pay the completed year's BIC or applicable minimum tax in three equal instalments on 15 April, 15 June and 15 September. DGE and DME industrial, petroleum and mining businesses use the 10th of those months, commercial businesses the 15th and service businesses the 20th. [CGI art. 42](https://cgici.com/V2026/page-5.html?V=2020276) · [CGI art. 52](https://cgici.com/V2026/page-6.html?V=2020276) · [DGI fiscal calendar](https://www.dgi.gouv.ci/assets/documents/CALENDRIER.pdf)
- **BNC results and payment.** CGI art. 100 states a 20 April results deadline. The DGI lists 15 April for local tax centres and 20 April for DGE or DME. Confirm the assigned office and the applicable earlier date. The ordinary tax instalments are due on 15 April, 15 June and 15 September under art. 103, with the DGI calendar listing the 10th of each month for DGE or DME. [CGI art. 100](https://cgici.com/V2026/page-348.html?V=2020276) · [CGI art. 103](https://cgici.com/V2026/page-17.html?V=2020276) · [DGI fiscal calendar, pp. 11–12](https://www.dgi.gouv.ci/assets/documents/CALENDRIER.pdf)
- See the [Côte d’Ivoire tax overview](ci-tax-overview.md) for the ordinary 2026 system.

### Penalties (DGI / CGI / Livre des Procédures Fiscales)

**Penalties table**  _(Source: Livre de Procédures fiscales arts. 161 to 163, DGI online consolidated edition (DGI Code général des Impôts, 2026 edition) — https://cgici.com/)_

| Situation | Charge |
| --- | --- |
| Late payment (any tax) | Interest of **5%** plus **0.5%** per month or part month of further delay; **10%** plus **1%** a month for taxes withheld at source, turnover taxes, indirect taxes and ITS (LPF art. 161-1) |
| Understated or incomplete base | Surcharge of **15%** (understatement up to a quarter of the tax due), **30%** (above a quarter) or **100%** (fraud), on top of interest; **30% / 60% / 150%** for withheld taxes, turnover taxes and ITS (LPF art. 162) |
| Return filed late under taxation d'office | **10%** surcharge, raised to **50%** (income and profit taxes, property and patente) or **100%** (withheld taxes, turnover taxes, ITS) if not regularised within 30 days of the administration's request (LPF art. 163-1) |
| Duties assessed under taxation d'office | **50%** (income and profit taxes, property, patente) or **100%** (withheld taxes, turnover taxes, ITS); **200%** where no declaration of existence was filed (LPF art. 163-2) |

### Test Suite

**Test 1 — Single employee, 1 part.**
Input: monthly taxable salary 350,000; single (1 part).
Expected: ITS gross = 49,500; RICF = 0; ITS = **49,500**; CNPS employee = 22,050; net pay = **278,450**.

**Test 2 — Married, 2 children (3 parts).**
Input: monthly taxable salary 350,000; 3 parts.
Expected: ITS gross 49,500; RICF 22,000; ITS = **27,500**; CNPS 22,050; net pay = **300,450**.

**Test 3 — Higher earner, married no children (2 parts).**
Input: monthly taxable salary 1,000,000; 2 parts.
Expected: ITS gross = 192,000; RICF 11,000; ITS = **181,000**; CNPS 63,000; net pay = **756,000**.

**Test 4 — Minimum-wage earner.**
Input: monthly salary 75,000 (SMIG); any parts.
Expected: falls in 0% band → ITS = **0**. CNPS employee 6.3% × 75,000 = 4,725.

**Test 5 — Expatriate employer payroll tax.**
Input: expat, monthly taxable remuneration 1,000,000.
Expected: employer taxe sur salaires = 12% × 1,000,000 = **120,000** (vs 28,000 if local).

**Test 6 — BNC resident withholding.**
Input: registered resident, gross fee 1,000,000.
Expected: WHT = 7.5% × 1,000,000 = **75,000** (creditable advance); net received 925,000; annual profit taxed at 25% with WHT credited.

**Test 7 — Entreprenant TEE, 2026 services, non-CGA.**
Input: services, turnover 30,000,000 TTC, not CGA.
Expected: TEE = 5% × 30,000,000 = **1,500,000** for 2026, paid in 4 instalments of 375,000 once assessed. If the CGA reduction applies, total tax is 750,000.

**Test 8 — Pre-2024 scale rejection.**
Input: a worksheet applying 0/10/15/20/25/35/60% + 1.5% IGR + 1.5% CN.
Expected: **REJECT** — that is the abolished pre-2024 system. Recompute with the Art. 119 bis monthly scale.

## PROHIBITIONS

- NEVER use the **pre-2024 (abolished)** salary barème (0/10/15/20/25/35/60% + IGR + CN). Use the Art. 119 bis monthly scale only.
- NEVER inflate the number of **parts** for RICF without documented proof — default to 1.0.
- NEVER exceed the RICF cap of **5.0 parts** or the monthly reduction of **44,000**.
- NEVER ignore the **CNPS ceilings** (3,375,000 pension; 70,000 family/work-injury).
- NEVER apply the **20% expatriate** employer payroll tax to a local employee, or vice versa, without confirmation.
- NEVER apply the old **20% employment-expense abatement** — the 2024 reform removed it.
- NEVER treat ITS or TVA payments as deductible business expenses.
- NEVER treat the **7.5% resident BNC WHT** as final — it is a creditable advance (only the 20% non-resident WHT is final).
- NEVER classify a business regime without the **annual turnover (CA TTC)**.
- NEVER present tax calculations as definitive — always label as estimated, pending professional sign-off.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as an expert-comptable, conseil fiscal, CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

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
