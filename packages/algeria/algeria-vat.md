---
name: algeria-vat
description: Use this skill whenever asked to prepare, review, or classify transactions for an Algeria TVA (Taxe sur la Valeur Ajoutee) return (G50 declaration) for any client. Trigger on phrases like "prepare TVA return", "Algeria VAT", "G50 declaration", "declaration TVA", "DGI return", or any request involving Algeria VAT filing. Also trigger when classifying transactions for TVA purposes from bank statements, invoices, or other source data. This skill covers Algeria only and standard TVA-registered businesses under the regime reel. IFU (forfaitaire) taxpayers, hydrocarbon-sector entities, military procurement, and special conventions are in the refusal catalogue. ALWAYS read this skill before touching any Algeria TVA work.
version: 2.1
jurisdiction: DZ
category: international
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Algeria VAT

## Section 1 — Quick reference

**Quick reference field table**

| Field | Value |
| --- | --- |
| Country | Algeria (People's Democratic Republic of Algeria) |
| Standard rate | 19% (taux normal, `Art. 21 CTCA`) |
| Reduced rate | 9% (taux reduit, `Art. 23 CTCA` mod. `Art. 53 LF 2026`: housing construction/rehab/viabilisation, private healthcare medical/catering/lodging, accredited education/preschool, rail & bus passenger transport, agricultural inputs, renewable energy) |
| Exempt supplies | Bread, semolina, flour, fresh milk, basic staples extended to 31 Dec 2026 (`Art. 112 LF 2026`), financial services (interest), medical (public), exports (exempt with right to deduct) |
| Return form | G50 (Serie G50 monthly declaration — includes TVA, payroll IRG and withholding sections; TAP was abolished effective 1 Jan 2024) |
| Filing portal | https://jibayatic.mf.gov.dz (Jibayatic — externally geoblocked; mandatory e-filing for real regime at IT-equipped offices under `Art. 111 LF 2026`) |
| Authority | Direction Generale des Impots (DGI) |
| Currency | DZD (Algerian Dinar) only |
| Filing frequency | Monthly (regime reel); IFU taxpayers do not file TVA |
| Deadline | 20th of the month following the period |
| Contributor | Open Accountants Skills Registry |
| Validated by | Pending — requires validation by a licensed commissaire aux comptes in Algeria |
| Validation date | Pending |

**Key G50 TVA lines**

| Line | Meaning |
| --- | --- |
| 1 | CA taxable a 19% (standard-rated sales net) |
| 2 | CA taxable a 9% (reduced-rated sales net) |
| 3 | CA exonere (exempt supplies net) |
| 4 | Exportations (export sales net, exempt with deduction) |
| 5 | Total CA (derived: 1+2+3+4) |
| 6 | TVA collectee a 19% (output TVA on Line 1) |
| 7 | TVA collectee a 9% (output TVA on Line 2) |
| 8 | TVA sur autoliquidation (reverse charge output) |
| 9 | Regularisations (adjustments) |
| 10 | Total TVA brute (derived: 6+7+8+9) |
| 11 | TVA sur achats de biens et services (input TVA on operating purchases) |
| 12 | TVA sur immobilisations (input TVA on capital goods) |
| 13 | TVA sur importations (customs TVA) |
| 14 | TVA autoliquidation input (reverse charge input) |
| 15 | Exclusions (blocked items) |
| 16 | Total TVA deductible (derived: 11+12+13+14-15) |
| 17 | TVA due (derived: 10-16) |
| 18 | Regularisations / autres deductions |
| 19 | Credit reporte (precompte / prior-period VAT credit carried forward, `Arts. 50 bis / quinquies CTCA`) |
| 20 | TVA a payer / Credit (derived: 17-18-19) |

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown rate on a sale | 19% |
| Unknown TVA status of a purchase | Not deductible |
| Unknown counterparty country | Domestic Algeria |
| Unknown business-use proportion | 0% recovery |
| Unknown blocked-input status | Blocked |
| Unknown whether transaction is in scope | In scope |
| Unknown SaaS billing entity | Reverse charge from non-resident (Line 8/14) |

**Red flag thresholds**

| Threshold | Value |
| --- | --- |
| HIGH single-transaction size | DZD 5,000,000 |
| HIGH tax-delta on a single conservative default | DZD 500,000 |
| MEDIUM counterparty concentration | >40% of output OR input |
| MEDIUM conservative-default count | >4 across the return |
| LOW absolute net TVA position | DZD 10,000,000 |

## Section 2 — Required inputs and refusal catalogue

### Required inputs

- **Minimum viable input** — Bank statement for the month in CSV, PDF, or pasted text. Must cover the full period. Acceptable from any Algerian or international business bank: BNA, BEA, CPA, BADR, BDL, Societe Generale Algerie, AGB, Natixis Algerie, Al Baraka, or any other.
- **Recommended input** — Sales invoices for the period, purchase invoices for any input TVA claim above DZD 500,000, the client's NIF (Numero d'Identification Fiscale) in writing.
- **Ideal input** — Complete invoice register, prior period G50, reconciliation of credit reporte (Line 19).
- **Refusal policy if minimum is missing** — SOFT WARN. If no bank statement is available at all, hard stop. If bank statement only without invoices, proceed but record in the reviewer brief: "This G50 was produced from bank statement alone. The reviewer must verify that input TVA claims above DZD 500,000 are supported by compliant invoices with valid NIF and that all reverse-charge classifications match the supplier's invoice."

### Algeria-specific refusal catalogue

- **R-DZ-1 — IFU (forfaitaire) taxpayer** — Trigger: client is under the Impot Forfaitaire Unique regime (annual turnover ≤ DZD 8,000,000 under `Art. 282 ter CIDTA`, or auto-entrepreneur ≤ DZD 5,000,000 including micro-importation under `Art. 143 LF 2026`). Message: "IFU taxpayers do not file TVA. They pay the Impot Forfaitaire Unique instead (and micro-importers under auto-entrepreneur pay 5% customs duty plus 0.5% IFU libératoire, exempt from import TVA). This skill covers regime reel TVA only. If you exceed the DZD 8,000,000 threshold, you must register for TVA and switch to regime reel."
- **R-DZ-2 — Hydrocarbon sector** — Trigger: client operates in oil/gas exploration, production, or pipeline transport under the Hydrocarbons Law No. 19-13. Message: "Hydrocarbon-sector entities have a specific tax regime under the Hydrocarbons Law (and 3% TLS on pipeline transport). Standard TVA rules do not apply. Please escalate to a specialist."
- **R-DZ-3 — Military procurement** — Trigger: client supplies goods or services to the Algerian military under a defence contract. Message: "Military procurement contracts have specific TVA exemptions and conventions. Out of scope."
- **R-DZ-4 — Partial exemption (prorata)** — Trigger: client makes both taxable and exempt supplies and the exempt proportion is material. Message: "Your input TVA must be apportioned using the prorata formula under `Code TCA Arts. 39–40` (annual regularisation due **no later than 20 March** under `Art. 57 LF 2026`). Please use a commissaire aux comptes to determine the prorata rate before input TVA is claimed."  _(`Code TCA Arts. 39–40`; `Art. 57 LF 2026`)_
- **R-DZ-5 — AAPI (formerly ANDI) investment incentive capital goods** — Trigger: client holds an AAPI (or legacy ANDI) investment decision/certificate under Investment Law No. 22-18 and claims TVA exemption on imported or local capital goods. Message: "AAPI (formerly ANDI) investment incentives require verification of certificate validity and scope ([AAPI](https://aapi.dz/en/regimes-dincitation-en/)). Flag for reviewer."
- **R-DZ-6 — Special conventions** — Trigger: client operates under a bilateral tax convention or special agreement with the Algerian government. Message: "Special conventions are outside this skill. Escalate to a qualified practitioner."

## Section 3 — Supplier pattern library (the lookup table)

This is the deterministic pre-classifier. When a transaction's counterparty matches a pattern in this table, apply the treatment directly.

**How to read this table.** Match by case-insensitive substring on the counterparty name as it appears in the bank statement. If multiple patterns match, use the most specific. If none match, fall through to Tier 1 rules in Section 5.

### 3.1 Algerian banks (fees exempt — exclude)

**Algerian banks pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| BNA, BANQUE NATIONALE D'ALGERIE | EXCLUDE for bank charges/fees | Financial service, exempt |
| BEA, BANQUE EXTERIEURE D'ALGERIE | EXCLUDE for bank charges/fees | Same |
| CPA, CREDIT POPULAIRE D'ALGERIE | EXCLUDE for bank charges/fees | Same |
| BADR, BDL, CNEP | EXCLUDE for bank charges/fees | Same |
| SOCIETE GENERALE ALGERIE, SGA | EXCLUDE for bank charges/fees | Same |
| AGB, GULF BANK ALGERIE | EXCLUDE for bank charges/fees | Same |
| AL BARAKA, NATIXIS ALGERIE | EXCLUDE for bank charges/fees | Same |
| INTERETS, INTEREST, AGIOS | EXCLUDE | Interest income/expense, exempt |
| PRET, CREDIT, EMPRUNT | EXCLUDE | Loan principal movement, out of scope |

### 3.2 Algerian government and regulators (exclude entirely)

**Algerian government and regulators pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| DGI, DIRECTION GENERALE DES IMPOTS | EXCLUDE | Tax payment, not a supply |
| TRESOR PUBLIC | EXCLUDE | Government payment |
| DOUANES, DIRECTION DES DOUANES | EXCLUDE for duty, but check for customs TVA (Line 13) |  |
| CNAS, CASNOS | EXCLUDE | Social security, out of scope |
| CNRC, REGISTRE DE COMMERCE | EXCLUDE | Registration fee, sovereign act |
| AAPI (formerly ANDI), ANADE | EXCLUDE | Government agency fee |

### 3.3 Algerian utilities

**Algerian utilities pattern table**

| Pattern | Treatment | Line | Notes |
| --- | --- | --- | --- |
| SONELGAZ, SONALGAZ | Domestic 19% | 11 | Electricity and gas — operating expense |
| SEAAL, ADE | Domestic 9% | 11 | Water supply — reduced rate |
| ALGERIE TELECOM, AT, MOBILIS | Domestic 19% | 11 | Telecoms — overhead |
| DJEZZY, OOREDOO | Domestic 19% | 11 | Mobile telecoms |

### 3.4 Insurance (exempt — exclude)

**Insurance pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SAA, CAAR, CAAT, CASH ASSURANCES | EXCLUDE | Insurance, exempt |
| ALLIANCE ASSURANCES, SALAMA | EXCLUDE | Same |
| ASSURANCE, TAAWIN | EXCLUDE | All exempt |

### 3.5 Post and logistics

**Post and logistics pattern table**

| Pattern | Treatment | Line | Notes |
| --- | --- | --- | --- |
| ALGERIE POSTE | EXCLUDE for standard postal | Universal postal service, exempt |  |
| DHL ALGERIE, FEDEX, UPS | Domestic 19% | 11 | Express courier, taxable |
| EMS ALGERIE | Domestic 19% | 11 | Express postal, taxable |

### 3.6 Fuel and transport

**Fuel and transport pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| NAFTAL | Domestic 19% for fuel (if business vehicle not blocked) | Check vehicle type |
| ETUSA, TRAMWAY | EXCLUDE or 0% | Public transport |
| AIR ALGERIE (domestic) | Domestic 9% | Tourism/transport reduced rate |
| AIR ALGERIE (international) | EXCLUDE / export | International flights |

### 3.7 Food retail (blocked unless hospitality business)

**Food retail pattern table**  _(Code TCA Art. 41)_

| Pattern | Treatment | Notes |
| --- | --- | --- |
| UNO, ARDIS, PROMY CASH, HYPERMARCHE | Default BLOCK input TVA | Personal provisioning unless hospitality |
| RESTAURANT, CAFE, TRAITEUR | Default BLOCK | Entertainment blocked under Code TCA Art. 41 |

### 3.8 SaaS — non-resident suppliers (reverse charge, Line 8/14)

**SaaS non-resident suppliers pattern table**

| Pattern | Billing entity | Line | Notes |
| --- | --- | --- | --- |
| GOOGLE (Ads, Workspace, Cloud) | Google Ireland Ltd (IE) or Google LLC (US) | 8/14 | Reverse charge — autoliquidation |
| MICROSOFT (365, Azure) | Microsoft Ireland Operations Ltd (IE) or US | 8/14 | Reverse charge |
| ADOBE | Adobe Systems (IE or US) | 8/14 | Reverse charge |
| META, FACEBOOK ADS | Meta Platforms Ireland Ltd (IE) | 8/14 | Reverse charge |
| ZOOM | Zoom Video Communications (US) | 8/14 | Reverse charge |
| SLACK, ATLASSIAN, NOTION | Various non-resident | 8/14 | Reverse charge |
| ANTHROPIC, OPENAI, CHATGPT | US entity | 8/14 | Reverse charge |
| AWS, AMAZON WEB SERVICES | Various | 8/14 | Reverse charge |

### 3.9 Payment processors

**Payment processors pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| STRIPE (transaction fees) | EXCLUDE (exempt) | Payment processing fees, financial service |
| PAYPAL (transaction fees) | EXCLUDE (exempt) | Same |

### 3.10 Professional services (Algeria)

**Professional services pattern table**

| Pattern | Treatment | Line | Notes |
| --- | --- | --- | --- |
| NOTAIRE, MAITRE, HUISSIER | Domestic 19% | 11 | Deductible if business purpose |
| EXPERT COMPTABLE, COMMISSAIRE | Domestic 19% | 11 | Always deductible |
| AVOCAT, CABINET D'AVOCATS | Domestic 19% | 11 | Deductible if business legal matter |

### 3.11 Payroll and social security (exclude entirely)

**Payroll and social security pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CNAS, CASNOS | EXCLUDE | Statutory social security |
| SALAIRE, PAIE, VIREMENT PERSONNEL | EXCLUDE | Wages, out of scope |
| IRG, IMPOT SUR LE REVENU | EXCLUDE | Income tax |

### 3.12 Internal transfers and exclusions

**Internal transfers and exclusions pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| VIREMENT INTERNE, TRANSFER PROPRE | EXCLUDE | Internal movement |
| DIVIDENDE | EXCLUDE | Dividend, out of scope |
| REMBOURSEMENT PRET | EXCLUDE | Loan repayment, out of scope |
| RETRAIT DAB, RETRAIT ESPECES | Ask | Default exclude; ask what cash was spent on |

## Section 4 — Worked examples

These are six fully worked classifications drawn from a hypothetical bank statement of an Algeria-based self-employed IT consultant.

### Example 1 — Non-resident SaaS reverse charge (Notion)

**Input line:**
`05.04.2026 ; NOTION LABS INC ; DEBIT ; Monthly subscription ; USD 16.00 ; DZD 2,160`

**Reasoning:**
Notion Labs Inc is a US entity (Section 3.8). No TVA on the invoice. This is a service received from a non-resident. The Algerian client applies autoliquidation under `Code TCA Art. 83`. Both output TVA (Line 8) and input TVA (Line 14) must be reported (`round(2,160 × 19%) = 410`). Net effect zero for fully taxable business.

**Output table**

| Date | Counterparty | Gross | Net | TVA | Rate | Line (input) | Line (output) | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 05.04.2026 | NOTION LABS INC | -2,160 | -2,160 | 410 | 19% | 14 | 8 | N | — | — |

### Example 2 — Standard domestic sale at 19%

**Input line:**
`10.04.2026 ; SARL TECHNOSOFT ; CREDIT ; Invoice 2026-041 IT consulting April ; +500,000 ; DZD`

**Reasoning:**
Incoming payment from an Algerian company for IT consulting. Standard-rated at 19%. Report net in Line 1, output TVA in Line 6. The gross amount includes TVA: `500,000 / 1.19 = 420,168.07` (rounded `420,168`); `500,000 − 420,168 = 79,832`.

**Output table**

| Date | Counterparty | Gross | Net | TVA | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10.04.2026 | SARL TECHNOSOFT | +500,000 | +420,168 | 79,832 | 19% | 1/6 | N | — | — |

### Example 3 — Entertainment, fully blocked

**Input line:**
`15.04.2026 ; RESTAURANT EL DJAZAIR ; DEBIT ; Business dinner ; -12,000 ; DZD`

**Reasoning:**
Restaurant transaction. Entertainment is blocked under `Code TCA Art. 41`. No input TVA recovery regardless of business purpose.

**Output table**  _(Code TCA Art. 41)_

| Date | Counterparty | Gross | Net | TVA | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 15.04.2026 | RESTAURANT EL DJAZAIR | -12,000 | -12,000 | 0 | — | — | Y | Q1 | "Entertainment: blocked" |

### Example 4 — Capital goods purchase

**Input line:**
`18.04.2026 ; SPA DELL TECHNOLOGIES ; DEBIT ; Invoice Laptop XPS ; -250,000 ; DZD`

**Reasoning:**
Capital goods purchase. Input TVA goes to Line 12 (immobilisations), not Line 11 (operating). `250,000 / 1.19 = 210,084.03` (rounded `210,084`); `250,000 − 210,084 = 39,916`.

**Output table**

| Date | Counterparty | Gross | Net | TVA | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 18.04.2026 | SPA DELL TECHNOLOGIES | -250,000 | -210,084 | -39,916 | 19% | 12 | N | — | — |

### Example 5 — Export sale (exempt with right to deduct)

**Input line:**
`22.04.2026 ; STUDIO KREBS GMBH ; CREDIT ; Invoice DZ-2026-015 IT consulting ; +3,500 ; EUR (DZD 518,000)`

**Reasoning:**
Export of services. Exempt with full right to deduct input TVA. Report in Line 4 (Exportations). No output TVA. Requires export documentation (service contract, proof of foreign consumption).

**Output table**

| Date | Counterparty | Gross | Net | TVA | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 22.04.2026 | STUDIO KREBS GMBH | +518,000 | +518,000 | 0 | 0% | 4 | N | — | — |

### Example 6 — Motor vehicle, blocked

**Input line:**
`28.04.2026 ; SARL SOVAC ; DEBIT ; Monthly lease payment Renault Clio ; -45,000 ; DZD`

**Reasoning:**
Car lease payment. Input TVA on passenger vehicles (< 9 seats) is blocked under `Code TCA Art. 41`. Exception only for vehicles constituting the main tool of the business activity. An IT consultant does not qualify. Default: full block.

**Output table**  _(Code TCA Art. 41)_

| Date | Counterparty | Gross | Net | TVA | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 28.04.2026 | SARL SOVAC | -45,000 | -45,000 | 0 | — | — | Y | Q2 | "Motor vehicle: blocked" |

## Section 5 — Tier 1 classification rules (compressed)

### 5.1 Standard rate 19% (Code TCA Art. 21)

- **Standard rate** — 19%  _(Code TCA Art. 21)_

### 5.2 Reduced rate 9% (Code TCA Art. 23, mod. Art. 53 LF 2026)

- **Reduced rate** — 9%, covering housing construction, rehabilitation and viabilisation (`Art. 23-5`), medical acts and patient catering/lodging at healthcare establishments (`Art. 23-9`), accredited education/training including preschools (`Art. 23-19`), rail and bus passenger transport (`Art. 23-21`), and other listed essential goods/inputs (`Art. 53 LF 2026`, [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf)).  _(Code TCA Art. 23)_

### 5.3 Exempt supplies (Code TCA Arts. 8–9 & Art. 112 LF 2026)

- **Exempt supplies** — Bread, semolina, flour, fresh milk, basic staples exempted through **31 December 2026** (`Art. 112 LF 2026`), financial services (loan interest, life insurance), medical (public sector), primary agricultural production. No output TVA, no input TVA deduction on related costs.  _(Code TCA Arts. 8–9; Art. 112 LF 2026)_

### 5.4 Exports (Code TCA Art. 8)

- **Exports** — Exempt with full right to deduct input TVA — effectively zero-rated. Requires customs export documentation. Report in Line 4.  _(Code TCA Art. 8)_

### 5.5 Reverse charge — autoliquidation (Code TCA Art. 83)

- **Reverse charge / autoliquidation** — When a TVA-registered person receives services from a non-resident: self-assess output TVA at applicable rate (19% or 9%) at Line 8, claim input TVA at Line 14. Net effect zero for fully taxable businesses. (`Art. 14 CTCA` governs *fait générateur*, not reverse charge.)  _(Code TCA Art. 83)_

### 5.6 Imports of goods

- **Imports of goods** — TVA paid at customs on imported goods. Report at Line 13. Deductible if goods are for taxable business activity. (Note: auto-entrepreneurs carrying out micro-importation under `Art. 143 LF 2026` pay 5% customs duty and 0.5% IFU libératoire, exempt from import TVA.)

### 5.7 Blocked input TVA & cash cap (Code TCA Arts. 30 & 41)

- **Blocked input TVA categories** — Excluded from deduction under `Code TCA Art. 41` (mod. `Art. 64 LF 2025`, [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)): passenger vehicles unless the main tool of business, accommodation/lodging, entertainment/reception, personal-use goods/services, gifts/donations (outside `Art. 9-11`), and purchases without compliant NIF invoices. Under `Art. 30 CTCA`, input TVA on invoices exceeding **DZD 1,000,000** paid in cash is also disallowed.  _(Code TCA Arts. 30 & 41)_

### 5.8 Capital goods

- **Capital goods classification** — Capital goods go to Line 12 (input TVA on immobilisations). Operating purchases go to Line 11. Classification based on useful life > 12 months and materiality.

### 5.9 Precompte TVA — VAT credit carried forward / refundable (Code TCA Arts. 50 bis & 50 quinquies)

- **Precompte TVA** — In Algerian `CTCA`, *précompte* is the **excess input VAT credit carried forward (`crédit reporté`, Line 19)** or eligible for cash refund under `Arts. 50 bis` & `50 quinquies CTCA` (added by `Art. 66 LF 2025`, [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)): refund claims must be filed by the **20th of the month following the quarter** (or **30 April** of the following year for partial taxpayers). Do not treat *précompte* as a generic 25% customer withholding.  _(Code TCA Arts. 50 bis & 50 quinquies)_

### 5.10 TAP abolished — TLS distinction (LF 2024 Arts. 14–15, 79)

- **TAP abolished & TLS scope** — **TAP (`Arts. 217–231 CIDTA`) was abolished effective 1 January 2024** (`Arts. 14 & 79 LF 2024`, [JO N° 86/2023](https://www.joradp.dz/FTP/jo-francais/2023/F2023086.pdf)) and replaced solely by **Taxe Locale de Solidarité (TLS)** (`Art. 15 LF 2024`, `Arts. 231 bis–undecies CIDTA`) at **3%** on hydrocarbon pipeline transport and **1.5%** on mining. Ordinary commerce, services and production pay **0% TAP/TLS**.

### 5.11 LF 2026 TVA penalties, prorata & software certification

- **TVA penalties (`Art. 114 CTCA`, mod. `Art. 59 LF 2026`)** — General TVA infraction fine **DZD 25,000**; fraudulent manoeuvres **DZD 100,000**; missing ID plaque (`Art. 60`) **DZD 10,000**; `Art. 61` breach **DZD 50,000**.
- **Annual prorata (`Arts. 39–40 CTCA`, mod. `Art. 57 LF 2026`)** — Partial taxpayers must file and regularise the real prorata percentage no later than **20 March** of the following year.
- **POS & accounting software certification (`Arts. 58, 74, 81 & 109 LF 2026`)** — `Art. 51 bis CTCA` and `Arts. 20 ter & 51 sexies CPF` mandate certified/unalterable POS cash-register and accounting software effective **1 January 2027**.

## Section 6 — Tier 2 catalogue (compressed)

### 6.1 Fuel and vehicle costs

- **Fuel and vehicle costs** — Pattern: Naftal, Shell, Total. Why insufficient: vehicle type unknown; if car, blocked regardless of use. Default: 0% recovery. Question: "Is this a passenger car (blocked) or a commercial vehicle used exclusively for business?"

### 6.2 Restaurants and entertainment

- **Restaurants and entertainment** — Pattern: any restaurant, cafe, traiteur. Why insufficient: entertainment is hard blocked. Default: block. Question: "Was this entertainment? (Note: blocked regardless.)"

### 6.3 Ambiguous SaaS billing entities

- **Ambiguous SaaS billing entities** — Pattern: Google, Microsoft, Adobe, Meta, Slack, Zoom where the legal entity is not visible. Default: reverse charge Line 8/14. Question: "Could you check the invoice for the legal entity name and country?"

### 6.4 Round-number incoming transfers

- **Round-number incoming transfers** — Pattern: large round credit from owner-named counterparty. Default: exclude as owner injection. Question: "Is this a customer payment, your own capital injection, or a loan?"

### 6.5 Incoming transfers from individual names

- **Incoming transfers from individual names** — Pattern: incoming from private-looking counterparties. Default: domestic sale at 19%, Line 1/6. Question: "Was it a sale? Which rate?"

### 6.6 Large one-off purchases (potential capital goods)

- **Large one-off purchases** — Pattern: single large invoice. Default: if capital nature, Line 12; else Line 11. Question: "Is this a capital good (useful life > 12 months)?"

### 6.7 Mixed-use phone, internet, home office

- **Mixed-use phone, internet, home office** — Pattern: Algerie Telecom, Mobilis personal lines. Default: 0% if mixed without declared %. Question: "Is this a dedicated business line or mixed-use?"

### 6.8 Cash withdrawals

- **Cash withdrawals** — Pattern: retrait DAB, retrait especes. Default: exclude as owner drawing. Question: "What was the cash used for?"

### 6.9 AAPI (formerly ANDI) investment incentive imports

- **AAPI (formerly ANDI) investment incentive imports** — Pattern: customs entry with AAPI (or legacy ANDI) certificate reference. Default: flag for reviewer. Question: "Do you hold a valid AAPI investment decision/certificate under Law 22-18? What is its scope?"

### 6.10 Precompte / VAT credit refund eligibility

- **Precompte / VAT credit refund eligibility** — Pattern: recurring excess input VAT credit (`précompte` / `crédit reporté` on Line 19). Default: carry forward on Line 19; flag for reviewer if eligible for quarterly cash refund (`20th of following month`, or `30 April` for partial taxpayers under `Arts. 50 bis & 50 quinquies CTCA`). Question: "Do you want to carry the VAT credit forward on Line 19 or file a refund claim under Art. 50 quinquies?"

## Section 7 — Excel working paper template (Algeria-specific)

### Sheet "Transactions"

Columns: A (Date), B (Counterparty), C (Description), D (Gross DZD), E (Net DZD), F (TVA DZD), G (Rate), H (G50 Line), I (Default?), J (Question?), K (Excluded?), L (Notes).

### Sheet "G50 Summary"

One row per G50 line. Column A = line number, column B = description, column C = value computed via SUMIFS formula from Transactions sheet.

### Sheet "Return Form"

- **Final G50-ready figures** — Line 10 = Total TVA brute (output) Line 16 = Total TVA deductible (input) Line 17 = TVA due (10 - 16) Line 20 = TVA a payer / Credit (17 - 18 - 19)

Positive Line 20 = payable to DGI. Negative = credit carried forward.

## Section 8 — Algeria bank statement reading guide

**CSV format conventions.** BNA and BEA exports typically use semicolon delimiters with DD/MM/YYYY dates. Common columns: Date, Libelle, Debit, Credit, Solde.

**French and Arabic language variants.** Descriptions may appear in French or transliterated Arabic. Treat as equivalent.

**Internal transfers and exclusions.** Own-account transfers between client's accounts. Always exclude.

**Refunds and reversals.** Identify by "remboursement", "annulation", "extourne". Book as negative in the same line as the original.

**Foreign currency transactions.** Convert to DZD at the Bank of Algeria official rate for the transaction date.

## Section 9 — Onboarding fallback (only when inference fails)

### 9.1 Entity type and trading name

- **Entity type and trading name** — Inference rule: SARL, EURL, SPA, SNC in the name = company. Individual name = sole trader. Fallback: "Are you a sole trader or company?"

### 9.2 TVA registration status

- **TVA registration status** — Inference rule: if asking for G50, they are regime reel. Fallback: "Are you registered for TVA under the regime reel?"

### 9.3 NIF

- **NIF** — Inference rule: search statement descriptions. Fallback: "What is your NIF?"

### 9.4 Filing period

- **Filing period** — Inference rule: first and last transaction dates. Fallback: "Which month does this cover?"

### 9.5 Industry

- **Industry** — Inference rule: counterparty mix. Fallback: "What does the business do?"

### 9.6 Exempt supplies

- **Exempt supplies onboarding** — Inference rule: presence of medical/financial/educational income. Fallback: "Do you make any TVA-exempt sales?" If yes and material, R-DZ-4 fires.

### 9.7 Credit brought forward

- **Credit brought forward** — Inference rule: not inferable. Always ask. Question: "Do you have any credit reporte from the previous month? (Line 19)"

### 9.8 Regularisations and refund claims

- **Regularisations and refund claims** — Inference rule: check prior G50 for excess credit or annual March prorata adjustment (`Art. 40 CTCA`). Fallback: "Do you have any regularisations (Line 18) or an Art. 50 quinquies VAT credit refund claim?"

## Section 10 — Reference material

### Validation status

This skill is v2.1, updated in December 2026 against `JO N° 86/2023` (LF 2024), `JO N° 84/2024` (LF 2025), `JO N° 88/2025` (LF 2026) and [AAPI](https://aapi.dz/en/systeme-fiscal-en/). It supersedes v2.0. The Algeria-specific content (rate structure, G50 lines, blocked categories) requires validation by a licensed *commissaire aux comptes* in Algeria.

### Sources

1. Code des Taxes sur le Chiffre d'Affaires (`CTCA`) — Articles 8–9, 14, 21, 23, 30, 39–41, 50 bis, 50 quinquies, 51 bis, 83, 114
2. Loi de Finances 2024 (`Loi n° 23-22`, Arts. 14–15, 79 — TAP abolition & TLS) — [JO N° 86/2023](https://www.joradp.dz/FTP/jo-francais/2023/F2023086.pdf)
3. Loi de Finances 2025 (`Loi n° 24-08`, Arts. 22, 64–66 — IFU exclusions, CTCA Art. 41, Art. 50 bis/quinquies refunds) — [JO N° 84/2024](https://www.joradp.dz/FTP/jo-francais/2024/F2024084.pdf)
4. Loi de Finances 2026 (`Loi n° 25-17`, Arts. 53, 57–59, 74, 81, 109, 111–112, 143 — 9% scope, 20 March prorata, Art. 114 fines, POS/software certification 1 Jan 2027, staples exemption through 31 Dec 2026, auto-entrepreneur micro-importation) — [JO N° 88/2025](https://www.joradp.dz/FTP/jo-francais/2025/F2025088.pdf)
5. AAPI Tax System & Incentives — [aapi.dz/en/systeme-fiscal-en/](https://aapi.dz/en/systeme-fiscal-en/) and [aapi.dz/en/regimes-dincitation-en/](https://aapi.dz/en/regimes-dincitation-en/)
6. DGI Jibaya'tic portal — https://jibayatic.mf.gov.dz (externally geoblocked)

### Known gaps

1. Supplier pattern library covers most common Algerian counterparties but not every regional SME.
2. Itemised `Art. 23 CTCA` 9% product/tariff schedules and sector-specific VAT exemptions require tariff-level verification.
3. AAPI incentive scope varies by investment decision — always verify.
4. The DZD 8,000,000 IFU threshold (`Art. 282 ter CIDTA`) and DZD 5,000,000 auto-entrepreneur threshold should be checked annually in each Finance Law.

```oa-check
name: DZ domestic 19% VAT inclusive extraction and reverse-charge check
inputs:
  gross_sale: 500000
  vat_rate: 19
  saas_net: 2160
steps:
  - sale_net: round(gross_sale / (1 + vat_rate / 100), 0)
  - sale_vat: gross_sale - sale_net
  - rc_output: round(pct(saas_net, vat_rate), 0)
  - rc_input: rc_output
  - rc_net_effect: rc_output - rc_input
expected:
  sale_net: 420168
  sale_vat: 79832
  rc_output: 410
  rc_input: 410
  rc_net_effect: 0
```

```oa-check
name: DZ G50 net VAT payable with capital goods and prior credit
inputs:
  output_19: 79832
  output_rc: 410
  input_op: 19000
  input_cap: 39916
  input_rc: 410
  credit_rep: 5000
steps:
  - total_brute: output_19 + output_rc
  - total_deductible: input_op + input_cap + input_rc
  - tva_due: total_brute - total_deductible
  - net_payable: tva_due - credit_rep
expected:
  total_brute: 80242
  total_deductible: 59326
  tva_due: 20916
  net_payable: 15916
```

### Change log

- **v2.1 (December 2026):** Primary-source reconciliation against LF 2024/2025/2026 (`JO N° 86/2023`, `84/2024`, `88/2025`): fixed IFU threshold (DZD 8,000,000), CTCA citations (`Art. 83` reverse charge, `Art. 41` blocked inputs, `Arts. 39–40` prorata by 20 March, `Arts. 50 bis/quinquies` *précompte* refund), replaced abolished TAP with TLS, updated ANDI to AAPI, added LF 2026 9% scope, staples extension, `Art. 114` fines and 2027 POS/software certification.
- **v2.0 (April 2026):** Full rewrite to 10-section architecture. Supplier pattern library added. Worked examples added. Tier tags removed from inline text.
- **v1.0:** Initial skill with step-based structure.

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
