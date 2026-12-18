---
name: mozambique-vat
description: "Mozambique VAT (IVA) and ISPC guide for 2026 under CIVA (Law 32/2007, Law 22/2022, Law 10/2025), Decree 72/2026, Law 9/2025 (ISPC) and RGIT Decree 46/2002. Pending practitioner review."
version: 2.2
jurisdiction: MZ
category: international
tax_year: 2026
last_updated: 2026-12-15
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mozambique VAT (IVA) and ISPC

> **Tier 2 (primary-source verified) — pending local Mozambican practitioner sign-off.** Verified against [BR I Série n.º 248, Supl. n.º 1 (Laws 9–12/2025)](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FLEI%2FBR_248_I_SERIE_SUPLEMENTO_2025.pdf), [Law 22/2022](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20ADUANEIRA%2FLEI%2FLei%2022%20IVA%202022.pdf), [Law 13/2016 CIVA](https://fracessoriasa.co.mz/wp-content/uploads/2021/03/22-Lei-13.2016-Alteracao-e-Republicacao-do-CIVA.pdf), [Decree 72/2026 (RCIVA)](https://mooremz.co.mz/wp-content/uploads/2026/11/Regulamento_IVA_Moore_2026.pdf), [AT Comunicado N.º 9/2026](https://www.at.gov.mz/api/webdav?path=%2FINFORMA%C3%87%C3%95ES%2FCOMUNICADO%20DE%20IMPRENSA%2FCUMPRIMENTO%20DAS%20OBRIGA%C3%87%C3%95ES%20DECLARATIVAS%20E%20DE%20PAGAMENTO%20DO%20ISPC.pdf), [RGIT Decree 46/2002](https://www.at.gov.mz/api/webdav?path=%2FLEGISLA%C3%87%C3%83O%2FLEGISLA%C3%87%C3%83O%20FISCAL%2FDECRETO%2FDecreto%2046%202002%20de%2026%20Dezembro%20codigo%20RGIT.pdf) and [Banco de Moçambique MIMO](https://www.bancomoc.mz/pt/media/noticias/taxa-mimo-mantida-em-9-25-30-novembro-2026/).

## Section 1 -- Quick reference

**Quick reference**

| Field | Value |
| --- | --- |
| Country | Mozambique (República de Moçambique) |
| Currency | Metical (MZN / MT) |
| Authority | Autoridade Tributária de Moçambique (AT) — [at.gov.mz](https://www.at.gov.mz/) |
| Portals | [Portal do Contribuinte](https://portaldocontribuinte.at.gov.mz/) (VAT) and [eDeclaração](https://edeclaracao.at.gov.mz/) |
| Standard VAT rate | **16%** (`CIVA Art. 17(1)`, `Law 22/2022`) |
| Reduced VAT rate | **5%** (private medical/sanitary, private education, private vocational training, personal tutoring — `CIVA Art. 17-A`; input VAT non-deductible under `Art. 19(2)`) |
| Zero rate | **0%** (exports and qualifying international supplies — `CIVA Art. 13`) |
| VAT filing frequency (2026+) | **Monthly** for all VAT taxpayers (`CIVA Art. 32(1)`, `Law 10/2025` eff. 1 Jan 2026) |
| VAT deadlines (2026+) | **Last day** of following month (payable `Modelo A`); **15th** (credit or nil-activity `Modelo A`); **10th** (`Art. 26(4)` digital `Modelo C`) |
| Legacy VAT regimes | Former VAT exemption and simplified regimes **repealed** from 1 Jan 2026 (`Law 10/2025 Arts. 3 & 53`) |
| ISPC (separate simplified tax) | Optional up to **MZN 4,000,000/year** (`Law 9/2025` eff. 1 Jan 2026): **3%/4%/5%** goods, **12%** general services, **15%** liberal professions, **20%** excess; `Art. 7` exemption repealed |
| Primary legislation | CIVA (`Law 32/2007`, repub. `Law 13/2016`, amended `Law 22/2022` & `Law 10/2025`); RCIVA (`Decree 72/2026`); ISPC (`Law 9/2025`); RGIT (`Decree 46/2002`) |
| Validated by | Pending local Mozambican practitioner review |

## Section 2 -- Required inputs and refusal catalogue

**Minimum viable** -- bank statement and tax-regime confirmation (ordinary VAT vs ISPC under `Law 9/2025`). Acceptable from BCI (Banco Comercial e de Investimentos), Millennium bim, Standard Bank Moçambique, Absa Moçambique, or any licensed Mozambican bank.

- **R-MZ-1 -- Megaproject** — Trigger: LNG, Sasol, mining concessions or Investment Law special fiscal regimes. Message: "Megaproject fiscal regimes are negotiated individually. Escalate."
- **R-MZ-2 -- Mixed ISPC and VAT invoices** — Trigger: taxpayer opted into ISPC (`Law 9/2025`) but issued invoices charging 16% VAT. Message: "ISPC invoices must not include VAT (`Law 9/2025 Art. 12(6)`). Escalate immediately to regularise."

## Section 3 -- Supplier pattern library

**Supplier pattern library**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| BCI, BANCO COMERCIAL | EXCLUDE | Financial/banking services exempt (`CIVA Art. 9(4)`) |
| MILLENNIUM BIM | EXCLUDE | Same |
| STANDARD BANK MZ | EXCLUDE | Same |
| AT, AUTORIDADE TRIBUTARIA | EXCLUDE | Tax remittance |
| ALFANDEGAS, CUSTOMS | Check for import IVA | Paid at customs clearance (`Decree 72/2026 Art. 6(4)`) |
| INSS | EXCLUDE | Social security |
| EDM, ELECTRICIDADE | Domestic 16% | Electricity |
| FIPAG | Domestic 16% | Water |
| VODACOM MZ, TMCEL, MOVITEL | Domestic 16% | Telecoms (only fixed-line in taxpayer's name is deductible, `Art. 20(1)(e)`) |
| GOOGLE, MICROSOFT, AWS | Autoliquidação 16% | Non-resident digital supplies (`CIVA Arts. 6(7)(k), 26(4), 32(1)(c)`, `Modelo C` by 10th) |

## Section 4 -- Worked examples

### Example 1 -- Standard sale and deductible purchase

MZN 1,000,000.00 net standard sale at 16%: output IVA = `1,000,000.00 × 16% = 160,000.00 MZN`.
Deductible business purchase MZN 500,000.00 net + 16% IVA (`80,000.00 MZN`), plus commercial diesel (*gasóleo*) invoice MZN 20,000.00 net (`3,200.00 MZN` VAT, 50% deductible under `CIVA Art. 20(1)(b)` = `1,600.00 MZN`).
Total deductible input VAT = `80,000.00 + 1,600.00 = 81,600.00 MZN`.
Net IVA payable by the last day of the following month (`CIVA Art. 32(1)(b)`) = `160,000.00 − 81,600.00 = 78,400.00 MZN`.

### Example 2 -- ISPC taxpayer in 2026 (`Law 9/2025`)

- **Retail/goods trader** with annual turnover MZN 1,600,000.00 (`> 1,000,000` and `≤ 2,500,000` band → **4%** rate under `Law 9/2025 Art. 8(1)(a)(ii)`). Quarterly sales MZN 400,000.00 → ISPC = `400,000.00 × 4% = 16,000.00 MZN` (no IVA charged; no input VAT recovery; filed via **Modelo B – Geral** per AT `Comunicado N.º 9/2026`).
- **Liberal profession consultant** (`Art. 8(1)(c)`, **15%** rate, max 5-year stay per `Art. 9-A`) with quarterly billing MZN 300,000.00 → ISPC = `300,000.00 × 15% = 45,000.00 MZN`.

## Section 5 -- Classification rules

- **VAT rates (`CIVA Arts. 13, 17, 17-A`, `Law 22/2022`)** — **16%** standard rate (`Art. 17(1)`). **5%** reduced rate (`Art. 17-A`: private medical/sanitary services, private school/higher education, private vocational training, personal tutoring — input VAT on `Art. 17-A` supplies is **non-deductible** under `Art. 19(2)`). **0%** exports (`Art. 13`). Exempt (`Art. 9`): basic staples listed in `Art. 9(10)` (maize, maize flour, rice, bread, iodised salt, etc.), stamp-taxed banking/insurance (`Art. 9(4), (6)`), public health/education (`Art. 9(1), (3)`), residential rental (`Art. 9(5)`), public passenger transport (`Art. 9(12)(j)`).
- **2026 repeal of VAT exemption & simplified regimes (`Law 10/2025 Arts. 3 & 53`)** — Effective 1 January 2026, the former MZN 2,500,000 VAT exemption and simplified regimes are repealed; former taxpayers under those regimes must comply with ordinary monthly VAT rules (unless they validly opt into the separate ISPC under `Law 9/2025`).
- **ISPC rates & rules (`Law 9/2025`, eff. 1 Jan 2026; [AT Comunicado N.º 9/2026](https://www.at.gov.mz/api/webdav?path=%2FINFORMA%C3%87%C3%95ES%2FCOMUNICADO%20DE%20IMPRENSA%2FCUMPRIMENTO%20DAS%20OBRIGA%C3%87%C3%95ES%20DECLARATIVAS%20E%20DE%20PAGAMENTO%20DO%20ISPC.pdf))** — Optional for qualifying small businesses with annual turnover `≤ MZN 4,000,000.00` (`Arts. 2(2), 4(1)(a)`), provided they are not required to keep organised accounting (`Art. 4(1)(b)`), have no multi-establishment operations or corporate shareholdings (`Art. 3(2)`), and (for liberal professions) do not serve one client for `> 183 days/year` (`Art. 3(2)(e)`). The prior `Art. 7` exemption (`36×` highest minimum wage) is **repealed**.

| ISPC category (`Law 9/2025 Art. 8(1)`) | Annual turnover / scope | Rate | Notes |
| --- | --- | --- | --- |
| Goods, agriculture, fishing, forestry, industry, commerce (`Art. 8(1)(a)(i)`) | `≤ MZN 1,000,000.00` | **3%** | Quarterly base (`Art. 9`) |
| Goods, agriculture, fishing, forestry, industry, commerce (`Art. 8(1)(a)(ii)`) | `> MZN 1,000,000.00` to `≤ MZN 2,500,000.00` | **4%** | Replaces old fixed MZN 75,000 option |
| Goods, agriculture, fishing, forestry, industry, commerce (`Art. 8(1)(a)(iii)`) | `> MZN 2,500,000.00` to `≤ MZN 4,000,000.00` | **5%** | Ceiling MZN 4,000,000 |
| General services (`Art. 8(1)(b)`) | Plumbing, carpentry, mechanics, barbering, etc. | **12%** | Highest rate governs mixed activities (`Art. 8(2)`) |
| Liberal professions (`Art. 8(1)(c)`) | Lawyers, accountants, engineers, consultants, etc. | **15%** | Maximum 5 years in ISPC (`Art. 9-A`) |
| Turnover above ceiling (`Art. 8(1)(d)`) | Excess over MZN 4,000,000.00 | **20%** | Applied to excess during period |

## Section 6 -- IVA return forms

Under `Decree 72/2026 Art. 7(1)`:
- **Modelo A** — Monthly periodic VAT return (and replacement returns): Output lines (16% sales, 5% sales, exempt, zero-rated exports, reverse-charge `autoliquidação`, adjustments), Input lines (local 16%, imports, reverse-charge input, capital goods, excluded/prorata deductions), Net payable or credit carried forward.
- **Modelo B / Modelo B1** — Isolated domestic operations (`Art. 33(1)` / `Modelo B`) and non-digital non-resident supplies (`Art. 33(2)` / `Modelo B1`).
- **Modelo C** — Monthly digital-economy VAT withholding return (`CIVA Art. 26(4)`, `Decree 72/2026 Art. 37`).
- **ISPC interim form** — **Modelo B – Geral** (`AT Comunicado N.º 9/2026`) until AT enables the dedicated ISPC system module.

## Section 7 -- Reverse charge (autoliquidação)

- **Non-resident services and digital supplies (`CIVA Arts. 6(7), 23(2), 26(3)–(4), 33(2)`; `Decree 72/2026 Arts. 36–37`)** — Where a non-resident without a local tax representative supplies taxable services or digital goods/services (`Art. 6(7)(k)`) to a Mozambican taxable person, the buyer must self-assess output VAT at 16% (or 5% if qualifying). For `Art. 26(4)` digital supplies, the buyer or payment intermediary must withhold and remit VAT on **Modelo C** by the **10th** of the following month (`CIVA Art. 32(1)(c)`). Reverse charge is **not net zero** if the buyer makes exempt supplies, `5%` reduced-rate supplies (`Art. 19(2)`), or blocked purchases (`Art. 20(1)`).

## Section 8 -- Deductibility, blocked input, prorata and refunds

- **Excluded 5% supplies (`CIVA Art. 19(2)`, `Law 10/2025`)** — No right to deduct input VAT on supplies taxed at the **5% reduced rate** under `Art. 17-A` (private health, education, vocational training, tutoring), nor on `Art. 15(6)(c)` margin operations.
- **Blocked input VAT (`CIVA Art. 20(1)`, `Law 13/2016` & `Law 22/2022`)** — Blocked: passenger vehicles up to 9 seats including driver (*viaturas de turismo*), recreational boats/aircraft/motorcycles; fuels **except `gasóleo` (diesel), which is 50% deductible** (100% deductible for heavy passenger vehicles, licensed public transport, non-road diesel machinery, and agricultural tractors, `Art. 20(1)(b)`); travel/transport; accommodation, meals, drinks, tobacco, and reception (`Art. 20(1)(d)`); non-fixed telephone communications (`Art. 20(1)(e)`); entertainment and luxury (`Art. 20(1)(f)`); and invoices lacking valid NUIT or statutory invoice fields (`Art. 18(2)`, `Art. 27`).
- **Prorata deduction (`CIVA Art. 22`)** — Mixed taxable and exempt/non-deductible operations use turnover-based prorata (rounded up to next hundredth, adjusted in the final period of the year) or real-allocation (*afectação real*) on prior notice (`Art. 22(1)–(8)`).
- **Deduction timing & refunds (`CIVA Art. 21`, `Law 10/2025`)** — Input VAT must be deducted within **90 days** of invoice issuance (`Art. 21(4)`). Refunds may be requested if a month's credit exceeds `MZN 500,000.00` (`Art. 21(7)(a)`) or persists above `MZN 100,000.00` after 4 months (`Art. 21(6)`). Under `Law 10/2025 Art. 21(10)`, AT's refund processing deadline is **150 days** (extended from 30 days under `Law 22/2022`), with a **10-year** prescription (`Art. 21(15)`).

## Section 9 -- Filing, deadlines, and penalties

- **Monthly VAT deadlines (`CIVA Art. 32(1)`, `Decree 72/2026 Art. 7(2)`)**:
  - **Last day** of following month: `Modelo A` return with VAT payable.
  - **15th day** of following month: `Modelo A` return with VAT credit or nil operations.
  - **10th day** of following month: `Modelo C` digital reverse-charge/withholding (`Art. 26(4)`).
- **ISPC quarterly deadlines (`Law 9/2025 Arts. 6, 10-A, 11`; `AT Comunicado N.º 9/2026`)**: Returns and payments due quarterly in **January** (for Q4 of prior year), **April**, **July** and **October**; quarterly tax `< MZN 500.00` is waived from payment, though the quarterly return remains mandatory (`Art. 10-A(2)`).
- **RGIT fines (`Decree 46/2002`, converted from pre-2006 MT at ÷1,000 to MZN)**:
  - Missing or late tax returns (`Art. 25`): **MZN 3,000.00 – MZN 65,000.00** (doubled to **MZN 6,000.00 – MZN 130,000.00** for legal persons under `Art. 13(4)`).
  - Non-remittance / under-liquidation / failure to issue or pay VAT (`Art. 24(1), (4)(a)`): **1× to 2×** the unpaid tax (up to statutory cap).
  - Voluntary disclosure before audit/notice (`Arts. 16–18`): **50% of minimum** within 30 days (**5%** individuals / **10%** companies where proportional to tax); **100% of minimum** after 30 days.
- **Compensatory / default interest (`Decree 72/2026 Art. 14` → `Decree 70/2026 Art. 25(1)`)**: Daily compensatory interest at the national policy rate (*taxa de juro directora* — `taxa MIMO` **9.25%** at 30 Nov 2026) **+ 2 percentage points** (`11.25%` p.a. at Nov 2026 MIMO, replacing the prior `12-month MAIBOR + 2 p.p.` rule) until *certidão de relaxe*, then statutory default interest (*juros de mora*, `Diploma Legislativo 57/72` / `Decree 1/96`). (Note: `2%/month` is INSS social security `Decree 51/2017 Art. 98(1)`, NOT VAT.)

## Section 10 -- Edge cases, test suite, and escalation

- **Test 1:** Standard domestic sale MZN 1,000,000.00 net → output IVA `160,000.00 MZN`.
- **Test 2:** Deductible purchase MZN 500,000.00 net + IVA `80,000.00 MZN`; diesel (*gasóleo*) MZN 20,000.00 net (IVA `3,200.00 MZN` × 50% = `1,600.00 MZN` deductible). Net payable = `78,400.00 MZN`.
- **Test 3:** Private clinic billing MZN 500,000.00 at 5% reduced rate (`Art. 17-A`) → output IVA `25,000.00 MZN`; input VAT on related purchases is **non-deductible** (`Art. 19(2)`).
- **Test 4:** Non-resident SaaS invoice MZN 100,000.00 net (`Art. 6(7)(k)`) → buyer withholds/self-assesses 16% (`16,000.00 MZN`) on **Modelo C** by the **10th** of the next month (`Art. 32(1)(c)`). Input credit allowed only if buyer makes taxable (16% / 0%) supplies (`Art. 19`).
- **Test 5:** Export MZN 50,000,000.00 → 0% zero-rated (`Art. 13`); input VAT recoverable (`Art. 19(1)(b)(i)`), refund within 150 days (`Art. 21(10)`).
- **Test 6:** Entertainment MZN 50,000.00 → input VAT blocked (`Art. 20(1)(d), (f)`).
- **Test 7:** ISPC 2026 goods trader (annual turnover MZN 1,600,000.00 → 4% rate), quarterly sales MZN 400,000.00 → ISPC = `16,000.00 MZN` (`Law 9/2025 Art. 8(1)(a)(ii)`).
- **Test 8:** Context taxes (separate guides): IRPC 32%, IRPS progressive 10%–32% (above MZN 225,000 floor), INSS 4% employer + 3% employee = 7%.

```oa-check
name: MZ VAT standard sale with 50% gasoleo diesel recovery (2026)
inputs:
  net_sale: 1000000
  vat_rate: 16
  goods_purchase: 500000
  diesel_net: 20000
  diesel_deduct_pct: 50
steps:
  - output_vat: pct(net_sale, vat_rate)
  - goods_input_vat: pct(goods_purchase, vat_rate)
  - diesel_vat_total: pct(diesel_net, vat_rate)
  - diesel_input_vat: pct(diesel_vat_total, diesel_deduct_pct)
  - total_input_vat: goods_input_vat + diesel_input_vat
  - net_vat_payable: output_vat - total_input_vat
expected:
  output_vat: 160000
  goods_input_vat: 80000
  diesel_input_vat: 1600
  total_input_vat: 81600
  net_vat_payable: 78400
```

```oa-check
name: MZ ISPC 2026 quarterly goods and liberal profession tax (Law 9/2025)
inputs:
  q_goods_mid: 400000
  goods_mid_rate: 4
  q_liberal: 300000
  liberal_rate: 15
steps:
  - ispc_goods: pct(q_goods_mid, goods_mid_rate)
  - ispc_liberal: pct(q_liberal, liberal_rate)
expected:
  ispc_goods: 16000
  ispc_liberal: 45000
```

### Prohibitions

- NEVER confuse IVA with ISPC or treat ISPC as abolished in 2026 (`Law 9/2025` continues and expands ISPC to MZN 4,000,000).
- NEVER allow ISPC taxpayers to charge IVA (`Law 9/2025 Art. 12(6)`).
- NEVER allow input VAT deduction on `Art. 17-A` 5% reduced-rate supplies (`CIVA Art. 19(2)`).
- NEVER cite repealed quarterly or MZN 2,500,000 simplified VAT rules for 2026 periods (`Law 10/2025`).
- NEVER apply the INSS `2%/month` rate to VAT arrears (`Decree 72/2026 Art. 14` & `RGIT Decree 46/2002` govern).
- NEVER accept invoices without a valid NUIT (`CIVA Art. 18(2)`).

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before filing or acting upon.

The most up-to-date, verified version of this skill is maintained at [openaccountants.com](https://openaccountants.com).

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
