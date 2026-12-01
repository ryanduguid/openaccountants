---
name: singapore-gst
description: Use this skill whenever asked to prepare, review, or classify transactions for a Singapore GST return (GST F5 form) for any client. Trigger on phrases like "prepare GST return", "do the GST", "fill in GST F5", "create the return", "Singapore GST", "IRAS filing", or any request involving Singapore GST filing. Also trigger when classifying transactions for GST purposes from bank statements, invoices, or other source data. This skill covers Singapore only and only standard GST-registered persons filing GST F5. Group registrations, partial exemption with non-de-minimis exempt supplies, Approved 3rd Party Logistics schemes, and Major Exporter Scheme applications are all in the refusal catalogue. MUST be loaded alongside vat-workflow-base v0.1 or later (for workflow architecture). ALWAYS read this skill before touching any Singapore GST work.
version: 2.2
jurisdiction: SG
category: international
tax_year: 2026
tax_year_notes: "2026 GST accounting periods, including returns due in early 2027."
last_updated: 2026-12-01
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Singapore GST

## Singapore GST Return Skill (GST F5) v2.2

## Section 1 — Quick reference

**Read this whole section before classifying anything. The workflow runbook is in `vat-workflow-base` Section 1 — follow that runbook with this skill providing the country-specific content.**

**Quick reference field table**

| Field | Value |
| --- | --- |
| Country | Singapore (Republic of Singapore) |
| Standard rate | 9% (from 1 January 2024) |
| Prior rate | 8% for 2023. Check the historical rate and transition rules where a transaction spans rate periods. [IRAS current GST rate](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/basics-of-gst/current-gst-rates) |
| Zero rate | 0% for qualifying exports and international services under section 21 |
| Exempt supplies | Financial services (Fourth Schedule Part I), residential property (Part II), investment precious metals (Part III), digital payment tokens (Part IV) |
| Return form | GST F5 (standard quarterly return) |
| Filing portal | https://mytax.iras.gov.sg (myTax Portal) — electronic only, no paper filing |
| Authority | Inland Revenue Authority of Singapore (IRAS) |
| Currency | SGD only |
| Filing frequency | Quarterly (standard); Monthly (by special arrangement with IRAS, typically major exporters) |
| Deadline | File and pay within one month after the prescribed accounting period. Check the filing acknowledgement for the payment schedule under an approved GIRO arrangement. The ordinary period ending 31 December 2026 is due 31 January 2027. [IRAS due dates and GIRO](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/gst-filing-due-dates-and-requests-for-extension) · [IRAS 2027 calendar](https://www.iras.gov.sg/due-dates?dueYear=2027) |
| Temporary filing extension | IRAS extends GST F5 and F8 filing deadlines originally between 22 December 2026 and 3 January 2027 to 9 January 2027 and will notify the affected businesses. Check the payment date separately. [IRAS portal service notice](https://www.iras.gov.sg/digital-services/others/service-downtime-for-mytax-portal-enhancement) |
| Companion skill (Tier 1, workflow) | **vat-workflow-base v0.1 or later — MUST be loaded** |
| Contributor | Open Accounting Skills Registry |
| Validated by | Deep research verification, April 2026 |
| Validation date | April 2026 |

**Key GST F5 boxes (the boxes you will use most):**

**GST F5 box table**

| Box | Meaning |
| --- | --- |
| 1 | Total value of standard-rated supplies before GST, including applicable deemed supplies and covered reverse-charge imports |
| 2 | Total value of zero-rated supplies (exports, international services) |
| 3 | Total value of exempt supplies |
| 4 | Total value of supplies (derived: 1 + 2 + 3) |
| 5 | Value of taxable purchases before GST, including covered reverse-charge imports |
| 6 | Output tax from the transaction records and applicable adjustments, including any GST to be accounted for under reverse charge |
| 7 | Eligible input tax from supporting records and any qualifying adjustments or refunds |
| 8 | Net GST to be paid to / (refunded by) IRAS (derived: 6 − 7) |
| 9 | Total value of goods imported under MES / Approved 3PL / other import GST suspension schemes |
| 10 | Tourist Refund Scheme claims (Yes/No) |
| 11 | Bad debt relief / reverse charge refund claims (Yes/No) |
| 12 | Pre-registration input tax claims (Yes/No) |
| 13 | Revenue from the financial accounts for the GST reporting period |
| 14 | Value of imported services and low-value goods subject to reverse charge |

Track the amounts for Boxes 6 and 7 separately from the supply and purchase values in Boxes 1 and 5. Classify from the transaction and its evidence before reconciling the totals. [IRAS GST F5 instructions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/completing-gst-returns)

**Conservative defaults table**

| Ambiguity | Default |
| --- | --- |
| Unknown rate on a sale | Verify the supply and relevant period before classifying it for the return |
| Unknown VAT status of a purchase | Not claimable |
| Unknown counterparty location | Domestic Singapore |
| Unknown whether customer "belongs" overseas (for zero-rating) | Belongs in Singapore, charge 9% |
| Unknown business-use proportion (vehicle, phone, home office) | 0% recovery |
| Unknown SaaS billing entity | Check the actual supplier and the recipient’s reverse-charge position |
| Unknown blocked-input status (motor car, club, entertainment) | Blocked |
| Unknown whether transaction is in scope | In scope |

**Red flag thresholds table**

| Threshold | Value |
| --- | --- |
| HIGH single-transaction size | SGD 5,000 |
| HIGH tax-delta on a single conservative default | SGD 300 |
| MEDIUM counterparty concentration | >40% of output OR input |
| MEDIUM conservative-default count | >4 across the return |
| LOW absolute net GST position | SGD 10,000 |

## Section 2 — Required inputs and refusal catalogue

### Required inputs

Confirm GST registration, entity, prescribed accounting period and accounting basis. Obtain sales and purchase records, supporting invoices and import permits where relevant, and the prior return. Reconcile bank or ledger movements to the underlying transactions.

Check each input tax item against IRAS documentation and eligibility rules. Use a valid tax invoice, import permit or other evidence IRAS accepts for the claim. Resolve any missing proof before including it in the return. [IRAS conditions for claiming input tax](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

Before claiming input tax on a domestic purchase or import, make and record reasonable checks for missing trader fraud. Claim only when the evidence supports a reasonable conclusion that the goods or services were outside such an arrangement. The knowledge principle applies from 1 January 2021. [IRAS input-tax condition 8](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax) · [IRAS missing trader fraud guidance](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/getting-it-right/gst-audits-by-iras/audits-and-investigations-on-missing-trader-fraud)

For nil periods, ensure there were no reportable supplies, purchases or adjustments and file a nil return. Carry forward only balances supported by the prior returns and records.

Use bank records to reconcile work and identify missing evidence. Hold affected figures until the taxable event, amount, period and recovery conditions can be established from the supporting records.

### Singapore-specific refusal catalogue

- **R-SG-1** — When there are exempt supplies, check the period’s de minimis rule using the value of those supplies. Both limits apply. Average monthly exempt supplies must be at or below SGD 40,000 and the period’s exempt supplies at or below 5% of the relevant total supplies. Check excluded denominator amounts and the longer-period adjustment. Refer a mixed-supply case requiring apportionment before claiming input tax. [IRAS exempt supplies guidance](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/claiming-input-tax-incurred-to-make-exempt-supplies)
- **R-SG-2** — Trigger: client is part of a GST group registration. Message: "GST group registrations require consolidation across all group members and disregard of intra-group supplies. This skill covers single-entity GST F5 returns only. Please engage a GST-registered tax agent."
- **R-SG-3** — Trigger: client is approved under MES or Approved 3PL scheme and is claiming import GST suspension. Message: "MES and Approved 3PL schemes have specific reporting and compliance requirements that go beyond standard GST F5 filing. This skill covers standard filing only. Please engage a GST-registered tax agent."
- **R-SG-4** — Refer transactions covered by customer accounting for prescribed goods. Check the goods, consideration and buyer status under the applicable rule before preparing the alternative entries. [IRAS customer accounting](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/when-to-charge-goods-and-services-tax-%28gst%29/customer-accounting-for-prescribed-goods)
- **R-SG-5** — Trigger: client deals in second-hand goods under the gross margin scheme. Message: "Margin scheme transactions require transaction-level margin computation. Out of scope."
- **R-SG-6** — Refer past-return errors requiring GST F7, including errors in pre-registration input tax. Assess both IRAS concession tests before adjusting a prior error in the next F5. [IRAS error corrections](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/correcting-errors-made-in-gst-return-%28filing-gst-f7%29)

## Section 3 — Supplier patterns

Use the counterparty and description to find the invoice, permit, agreement or other source record. Confirm the supply and tax treatment before entering return amounts. Hold the item when the evidence is incomplete.

### 3.1 Banks and finance

| Pattern | Evidence to check | Treatment |
| --- | --- | --- |
| Bank interest or credit facility | Bank statement and loan or deposit agreement | Identify interest from a qualifying exempt financial service and distinguish interest earned from interest paid. |
| Bank and payment service charges | Fee statement, invoice and service description | Apply the Fourth Schedule or ordinary purchase rules to the actual fee. |
| Loan payment or drawdown | Loan schedule and remittance | Keep principal movements out of the supplies and purchase totals. |

[IRAS interest and financial services](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/common-scenarios---do-i-charge-gst/interest-relating-to-bank-deposit-loan-trade-debt)

### 3.2 Government agencies

| Pattern | Evidence to check | Treatment |
| --- | --- | --- |
| IRAS GST payment or refund | Tax account and prior return | Reconcile the settlement separately from supplies and purchases. |
| Singapore Customs entry | Import permit, importer and purchase evidence | Apply Sections 5.7 and 7 for eligible import GST or an approved scheme. |
| Registration, licence, administration or other agency fee | Fee notice or tax invoice and the actual charge | Check whether the agency charged GST on the supply before classifying the fee. |

### 3.3 Telecoms and utilities

Confirm the billed customer, supplier registration, GST and business use from the invoice. Use the supported business share if the bill also covers private use. [IRAS input-tax conditions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 3.4 Insurance

Check the policy, nature of cover, insurer's invoice and input-tax restrictions. Qualifying life insurance is an exempt financial service. For general, medical, accident or motor cover, establish the policy's actual treatment and applicable recovery rules. [IRAS exempt supplies and input-tax recovery](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/claiming-input-tax-incurred-to-make-exempt-supplies) · [IRAS blocked input tax](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 3.5 Domestic transport

Match taxi, ride, public transport, fuel, parking and rental entries to the actual trip, invoice and vehicle. Apply the ordinary input conditions and the prescribed motor-car restriction where applicable. [IRAS input-tax conditions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 3.6 Air travel and international transport

Match the invoice and itinerary to the precise supply. Check the applicable zero-rating provision for the transport, related services and any separate fees. [IRAS travel guidance](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/specific-business-sectors/travel)

### 3.7 Food, retail and entertainment

Confirm the goods or services, business purpose, eligible supplier and supporting tax invoice. Business entertainment can qualify for input tax when the applicable conditions are met. Staff meals require the employee-benefit conditions and supporting records. Hold a claim where the purchases or business use remain unclear. [IRAS entertainment and staff meals](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 3.8 Software and overseas suppliers

Check the invoice for the actual supplier, buyer, supply and GST charged. If the invoice supports a domestic standard-rated purchase, apply the ordinary input-tax tests. For a service supplied from overseas, establish the recipient’s reverse-charge position under Section 5.5. Provide the business GST registration number to an overseas vendor registered for overseas vendor GST on a business purchase and resolve any GST charged under that regime before taking a credit. [IRAS local businesses and overseas suppliers](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-and-digital-economy/local-businesses)

### 3.9 Payment processors

**3.9 Payment processors table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| Payment processor settlement | Reconcile gross sales, refunds and deductions separately | Use the settlement report and invoices to find supporting evidence for each item. |
| Processing fee or subscription | Check the invoiced service and supplier | Apply the financial services, ordinary input-tax or reverse-charge rules as supported. |

### 3.10 Retail and supermarkets (Singapore)

Check the actual bill and business purpose for retail purchases. Use the input-tax conditions for stock and other business expenses. Hold a claim where the tax invoice or explanation of business use is missing. [IRAS input-tax conditions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 3.11 Professional services (Singapore)

For legal, accounting, audit or secretarial fees, verify supplier GST registration, the billed service and the link to the business. Where the invoice includes filing fees or other disbursements, check each amount separately. [IRAS business expenses and invoice evidence](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 3.12 Payroll and statutory contributions (exclude entirely)

**3.12 Payroll table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| CPF, CENTRAL PROVIDENT FUND | EXCLUDE | Statutory CPF contributions |
| SALARY, WAGES, PAYROLL | EXCLUDE | Employment, out of scope |
| SDL, SKILLS DEVELOPMENT LEVY | EXCLUDE | Statutory levy |
| FWL, FOREIGN WORKER LEVY | EXCLUDE | Government levy |
| BONUS, COMMISSION (to employees) | EXCLUDE | Employment, out of scope |

### 3.13 Property and rent

**3.13 Property and rent table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| Commercial, office or industrial rent | Check the GST invoice and tenancy | Confirm business use and recovery before entering any credit. |
| Residential rent | Check the premises and agreement | Qualifying residential rent is exempt. Identify furniture, fittings and any separately taxable charges. |
| Short-stay accommodation or mixed property | Check the agreement, property and services | Hold the classification until the facts support the applicable treatment. |

[IRAS real estate GST treatment](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/specific-business-sectors/real-estate)

### 3.14 Internal transfers and exclusions

**3.14 Internal transfers table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| OWN TRANSFER, INTERNAL, ACCOUNT TRANSFER | EXCLUDE | Internal movement |
| DIVIDEND, DIV PAYMENT | EXCLUDE | Dividend, out of scope |
| LOAN REPAYMENT, REPAYMENT | EXCLUDE | Loan principal, out of scope |
| CASH WITHDRAWAL, ATM | TIER 2 — ask | Default exclude; ask what cash was spent on |
| DIRECTOR FEE (paid to director as employee) | EXCLUDE | Employment relationship, out of scope |

## Section 4 — Worked examples

These examples use hypothetical 2026 transactions and the supporting records stated in each case.

### Example 1 — Reverse charge on an imported subscription

On 3 April 2026, an overseas supplier invoices SGD 120 for a covered subscription without Singapore GST. The Singapore recipient makes exempt supplies, is subject to reverse charge and has a reviewed calculation supporting SGD 6.48 of input tax. Add SGD 120 to each of Boxes 1, 5 and 14. Add SGD 10.80 of output tax to Box 6 and SGD 6.48 to Box 7. This increases net GST in Box 8 by SGD 4.32. [IRAS GST return instructions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/completing-gst-returns)

```oa-check
name: Singapore GST reverse charge with restricted recovery
inputs:
  covered_value: 120
  eligible_input: 6.48
steps:
  - output_gst: covered_value * 0.09
  - net_gst: output_gst - eligible_input
expected:
  output_gst: 10.80
  net_gst: 4.32
```

### Example 2 — Zero-rated international service sale

`10.04.2026 ; TECHCORP PTY LTD ; CREDIT ; Invoice SG-2026-018 IT consultancy March ; +5,000.00 ; SGD`

The signed consultancy contract and delivery records show that the contractual customer belongs overseas, receives the direct benefit overseas and is outside Singapore when the services are performed. The work has no direct connection with Singapore land or goods. On these stated facts the supply qualifies under section 21(3)(j). Report SGD 5,000 in Box 2. Hold the classification if the customer’s belonging status, the direct beneficiary or the connection with land or goods is unresolved. [IRAS international services](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/when-to-charge-0-gst-%28zero-rate%29/providing-international-services)

**Example 2 output table**

| Date | Counterparty | Gross | Net | GST | Rate | Box | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10.04.2026 | TECHCORP PTY LTD | +5,000.00 | +5,000.00 | 0 | 0% | 2 | N | — | — |

### Example 3 — Petrol for a prescribed motor car

`15.04.2026 ; SHELL SINGAPORE ; DEBIT ; Petrol ; -120.00 ; SGD`

The fuel receipt and vehicle records identify the petrol as a running cost of a prescribed motor car under the GST (General) Regulations. No exception applies in this example, so there is no input tax credit. [IRAS disallowed input tax](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

**Example 3 output table**

| Date | Counterparty | Gross | Net | GST | Rate | Box | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 15.04.2026 | SHELL SINGAPORE | -120.00 | — | — | — | — | N | — | Prescribed motor-car running cost |

### Example 4 — Domestic standard-rated purchase (office equipment)

`18.04.2026 ; COURTS SINGAPORE ; DEBIT ; Invoice CT-2026-441 Office desk ; -856.00 ; SGD`

The qualifying tax invoice and asset record show a desk used for the taxable business, costing SGD 856 inclusive of 9% GST. The purchase value is SGD 785.32 and the input tax is SGD 70.68. The claim meets the applicable conditions. Add the purchase value to Box 5 and the eligible tax to Box 7. [IRAS input-tax conditions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

**Example 4 output table**

| Date | Counterparty | Gross | Net | GST | Rate | Box (purchase) | Box (input) | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 18.04.2026 | COURTS SINGAPORE | -856.00 | -785.32 | -70.68 | 9% | 5 | 7 | N | — | — |

### Example 5 — Club subscription

`22.04.2026 ; SINGAPORE RECREATION CLUB ; DEBIT ; Annual subscription ; -3,200.00 ; SGD`

The invoice confirms a recreation club membership subscription covered by regulation 27(1)(a). There is no eligible input tax on the subscription. [IRAS disallowed input tax](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

**Example 5 output table**

| Date | Counterparty | Gross | Net | GST | Rate | Box | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 22.04.2026 | SINGAPORE RECREATION CLUB | -3,200.00 | — | — | — | — | N | — | Club subscription |

### Example 6 — Exempt bank loan interest

`28.04.2026 ; DBS BANK ; DEBIT ; Loan interest ; -15.00 ; SGD`

The bank loan statement identifies SGD 15 as interest on the qualifying loan. The borrower incurred no GST on the interest. Keep the payment out of the taxable purchases and input tax totals. [IRAS interest and financial services](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/common-scenarios---do-i-charge-gst/interest-relating-to-bank-deposit-loan-trade-debt)

**Example 6 output table**

| Date | Counterparty | Gross | Net | GST | Rate | Box | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 28.04.2026 | DBS BANK | -15.00 | — | — | — | — | N | — | "Exempt financial service" |

## Section 5 — Tier 1 classification rules (compressed)

Each rule states the legal source and the box mapping. Apply silently if the data is unambiguous.

### 5.1 Standard rate 9% (GST Act Section 7, Section 16)

- **Standard rate rule** — Default rate for any taxable supply in Singapore unless zero-rated or exempt. Sales go to Box 1. Output tax goes to Box 6. Purchases go to Box 5. Input tax goes to Box 7.  _(GST Act Section 7, Section 16)_

### 5.2 Zero-rated supplies

- **Zero-rated supplies.** Use Box 2 for supported qualifying exports and international services under section 21. Apply the applicable export or services evidence requirements. The normal conditions apply when claiming input tax on related costs. [IRAS exports and international services](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/when-to-charge-0-gst-%28zero-rate%29)

### 5.3 Exempt supplies (Fourth Schedule)

- **Exempt supplies.** Check Fourth Schedule coverage for the actual financial, residential property, investment precious metals or digital payment token transaction. Report the exempt value in Box 3. Check direct attribution, the prescribed rules and the de minimis tests before taking any input credit. [IRAS exempt-supply input tax](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/claiming-input-tax-incurred-to-make-exempt-supplies)

### 5.4 Out of scope

- **Outside the scope of GST.** Keep wages, CPF contributions, loan principal and genuine transfers between own accounts separate from supplies and taxable purchases. Check the actual terms of grants, reimbursements and business transfers before classifying them. Reconcile Box 13 revenue separately from the supplies boxes. [IRAS GST return instructions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/completing-gst-returns)

### 5.5 Reverse charge

- **When it applies.** A GST-registered business belonging in Singapore with restricted input tax recovery due to exempt supplies or non-business receipts applies reverse charge to covered imported services from 1 January 2020 and covered low-value goods from 1 January 2023. Check whether the service would be exempt or zero-rated if supplied by a taxable person belonging in Singapore, or falls within the foreign public-agency exclusion. Direct attribution to taxable supplies can exclude services or low-value goods. Check the exception for businesses with fixed recovery rates or a special formula for all input tax claims. [IRAS reverse-charge guide, paragraphs 4.1–4.3](https://www.iras.gov.sg/media/docs/default-source/e-tax/gst-taxing-imported-services-by-way-of-reverse-charge-%282nd-edition%29.pdf)
- **Low-value goods.** At the point of sale, the goods must be outside Singapore for delivery to Singapore by air or post. They must be taxable and either non-dutiable or covered by a duty waiver under section 11 of the Customs Act. Apply the SGD 400 ceiling to the import value of each item under section 18 of the GST Act. Check freight, insurance and other components of that value and any direct-attribution exclusion. [IRAS reverse-charge guide, paragraphs 4.3.1–4.3.4](https://www.iras.gov.sg/media/docs/default-source/e-tax/gst-taxing-imported-services-by-way-of-reverse-charge-%282nd-edition%29.pdf)
- **Reverse-charge elections.** A fully recovering business can elect under paragraph 4.1.7 to apply reverse charge to imports already within its scope. A separate election under paragraphs 4.5.1–4.5.4 applies it to all imported services and low-value goods, including those otherwise excluded under the scope rules. For either election, complete and keep the declaration each year within one month after the end of the first period for which the election applies. Apply it consistently for one year and check the normal input-tax recovery conditions. [IRAS reverse-charge guide, paragraphs 4.1.7 and 4.5](https://www.iras.gov.sg/media/docs/default-source/e-tax/gst-taxing-imported-services-by-way-of-reverse-charge-%282nd-edition%29.pdf)
- **Return entries.** Include the covered value in Boxes 1, 5 and 14 and the reverse-charge output tax in Box 6. Enter the eligible input tax in Box 7, subject to the recovery rules. Check Box 11 separately for any qualifying refund or bad-debt claim already reflected in Box 7. [IRAS GST return instructions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/completing-gst-returns)

### 5.6 Domestic purchases — standard rated

- **Domestic purchases.** Confirm the supplier’s registration and invoice, the purchaser and business use, and all applicable IRAS input-tax conditions before recording the eligible credit. Use a valid tax invoice or simplified tax invoice where allowed. Report the relevant taxable purchase value in Box 5 and the eligible input tax in Box 7. [IRAS input-tax conditions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 5.7 Import of goods

- **Imported goods.** Confirm the import permit names the business as importer and retain the supplier documents. Report the qualifying purchase and eligible import GST in Boxes 5 and 7. Use the separate reporting and eligibility rules for import schemes and GST deferred or suspended at importation. [IRAS importing goods](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/importing-of-goods)

### 5.8 Blocked input tax (GST (General) Regulations, Reg 26-27)

- **Blocked input tax.** Apply regulations 26 and 27 to the actual expense, including prescribed motor cars and running costs, club subscriptions, relevant employee or family benefits and medical or accident costs. Check the motor-car definition and applicable legal or collective-agreement exceptions before taking a credit. Hold an unresolved claim. [IRAS disallowed input tax](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/claiming-gst-%28input-tax%29/conditions-for-claiming-input-tax)

### 5.9 Deemed supplies

- **Business gifts.** Report the open market value in Box 1 and the output tax in Box 6 if the gifts to one recipient for the same occasion cost more than SGD 200 before GST and the business claimed input tax on purchase or import. Use the period in which the gifts were given. Check trade samples and private use of business assets separately. [IRAS gifts and samples](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/common-scenarios---do-i-charge-gst/gifts-and-samples)

### 5.10 Transitional rate rules (8% to 9%, 1 January 2024)

- **Transitional rate.** The rate rose from 8% to 9% on 1 January 2024. For transactions spanning the change, establish invoice, payment and delivery or performance dates before selecting the rate. Check the original supply when accounting for adjustments. [IRAS rate-change guidance](https://www.iras.gov.sg/docs/default-source/e-tax/etaxguide_2024-gst-rate-change---a-guide-for-gst-registered-businesses_1st-edition.pdf#page=4)

### 5.11 Sales — domestic standard

- **Domestic standard-rated sales.** For an ordinary standard-rated sale in the 2026 accounting period, report the value excluding GST in Box 1 and the associated GST at 9% in Box 6. [IRAS GST return instructions](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/completing-gst-returns)

### 5.12 Sales — zero-rated export of goods

- **Zero-rated exports.** Confirm the export route and retain the commercial, transport and export records within the applicable time limit. Report qualifying exports in Box 2 when the evidence supports zero-rating. [IRAS exporting goods](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/when-to-charge-0-gst-%28zero-rate%29/exporting-of-goods)

### 5.13 Sales — zero-rated international services

- **Zero-rated international services.** Identify the applicable limb of section 21(3). Under section 21(3)(j), the contractual customer must belong overseas and the direct beneficiary must either belong overseas and be outside Singapore when the service is performed, or be GST-registered and belong in Singapore. Check the land and goods restrictions and exceptions in subsections 21(4B) and (4C). Report confirmed qualifying supplies in Box 2. [Goods and Services Tax Act 1993, section 21](https://sso.agc.gov.sg/Act/GSTA1993?ProvIds=pr21-) · [IRAS international services, item 13](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/when-to-charge-0-gst-%28zero-rate%29/providing-international-services)

### 5.14 Credit notes and adjustments

- **Credit notes and adjustments rule** — Check credit notes in the applicable period and distinguish them from corrections to a prior return. From 1 January 2024 the IRAS next-F5 concession requires net GST in error of no more than SGD 3,000 across all affected periods. The other-box errors, excluding Boxes 6, 7 and 12, must also be no more than 5% of declared total supplies in each affected period, or 5% of taxable purchases where there were no supplies. Correct pre-registration input tax errors on F7. Use F7 if either test fails or IRAS requires the separate return. [IRAS error corrections](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/filing-gst/correcting-errors-made-in-gst-return-%28filing-gst-f7%29) · [IRAS commencement note](https://www.iras.gov.sg/who-we-are/what-we-do/annual-reports-and-publications/taxbytes-iras/gst/need-to-correct-errors-in-past-gst-f5-submissions)

## Section 6 — Items to verify before filing

| Item | Evidence and decision |
| --- | --- |
| Vehicle costs | Identify the vehicle, use and receipt. Apply the motor-car definition and input-tax restrictions, including any applicable exception. |
| Entertainment or meals | Identify the people served, business purpose and invoice. Apply the entertainment or employee-benefit rules in Section 3.7. |
| Software with unclear billing | Confirm the actual supplier and GST treatment on the invoice and the buyer's reverse-charge position under Section 5.5. |
| Incoming transfers | Match the payment to the invoice, refund, loan or owner funding. Verify the nature of the supply before using a GST rate. |
| Foreign customer or currency | Check the contract, belonging status, direct beneficiary and evidence for the applicable zero-rating provision. |
| Medical costs and insurance | Identify the actual expense and any statutory or collective-agreement exception. Apply Section 5.8 before claiming input tax. |
| Mixed-use utilities and communications | Record the supported business share and evidence. Hold an unsupported share. |
| Outgoing transfers and cash withdrawals | Match each payment or cash expense to the receipt, invoice, wage record, refund or other evidence. |
| Rent and insurance | Use the lease, policy and invoice to check the supply and any recovery restrictions. Apply Sections 3.4 and 3.13. |

## Section 7 — Excel working paper template (Singapore-specific)

The base specification is in `vat-workflow-base` Section 3. This section provides the Singapore-specific overlay.

### Sheet "Transactions"

Keep columns A–L from the base for the source transaction, classification and evidence. Use column H to identify a transaction's primary category or use `RC` for covered reverse-charge imports. Add explicit reporting columns M–S to carry the amounts for Boxes 1, 2, 3, 5, 6, 7 and 14 respectively. Enter ordinary purchase and supply amounts as positive report values, with negative values for supported reductions. Keep unresolved transactions out of the return totals until they have been reviewed.

For a covered reverse-charge row, enter the value once in each of columns M, P and S. Enter output tax in Q and only the eligible input tax in R. For other rows, carry output tax and eligible input tax from the supporting invoices, permits and adjustments. Keep the original transaction precision and check the filing form's formatting separately.

### Sheet "Box Summary"

One row per box. Column A is the box number, column B is the description, column C is the value computed via formula. Mandatory rows:

```
Supply boxes:
| 1  | Standard-rated supplies | =SUM(Transactions!M:M) |
| 2  | Zero-rated supplies | =SUM(Transactions!N:N) |
| 3  | Exempt supplies | =SUM(Transactions!O:O) |
| 4  | Total supplies | =Box_1+Box_2+Box_3 |

Purchase box:
| 5  | Total taxable purchases | =SUM(Transactions!P:P) |

Tax boxes:
| 6  | Output tax due | =SUM(Transactions!Q:Q) |
| 7  | Input tax claimed | =SUM(Transactions!R:R) |
| 8  | Net GST | =Box_6-Box_7 |

Reporting boxes:
| 14 | Reverse charge value | =SUM(Transactions!S:S) |
```

Name the summary cells used in those formulas `Box_1`, `Box_2`, `Box_3`, `Box_6` and `Box_7`. Reconcile Box 13 to the accounts for the reporting period and complete any applicable conditional boxes using their supporting records and the form instructions.

To check the totals, combine the reverse-charge example with a SGD 1,000 standard-rated sale carrying SGD 90 GST and a SGD 200 taxable purchase carrying SGD 18 of eligible input tax. Box 1 is SGD 1,120, Box 5 is SGD 320 and Box 14 is SGD 120. Boxes 6 and 7 are SGD 100.80 and SGD 24.48, giving SGD 76.32 in Box 8.

```oa-check
name: Singapore GST F5 with one covered reverse-charge purchase
inputs:
  sale: 1000
  sale_tax: 90
  purchase: 200
  purchase_input: 18
  imported: 120
  eligible_import_input: 6.48
steps:
  - box_1: sale + imported
  - box_5: purchase + imported
  - box_6: sale_tax + imported * 0.09
  - box_7: purchase_input + eligible_import_input
  - box_8: box_6 - box_7
  - box_14: imported
expected:
  box_1: 1120
  box_5: 320
  box_6: 100.80
  box_7: 24.48
  box_8: 76.32
  box_14: 120
```

### Sheet "Return Form"

Final GST F5-ready figures. The bottom-line cell is Box 8:
```
Box 8 = Box 6 - Box 7

IF Box 8 > 0:
  GST payable to IRAS
ELSE IF Box 8 < 0:
  GST refundable by IRAS
ELSE:
  Nil net GST
```

### Color and formatting conventions

Per the xlsx skill: blue for hardcoded values from the bank statement (column D of Transactions), black for formulas (everything in Box Summary and Return Form), green for cross-sheet references (Return Form referencing Box Summary), yellow background for any row in Sheet "Transactions" where Default? = "Y".

### Mandatory recalc step

After building the workbook, run:

```bash
python /mnt/skills/public/xlsx/scripts/recalc.py /mnt/user-data/outputs/singapore-gst-<period>-working-paper.xlsx
```

Check the JSON output. If `status` is `errors_found`, fix the formulas and re-run. If `status` is `success`, present via `present_files`.

## Section 8 — Singapore bank statement reading guide

Follow the universal exclusion rules in `vat-workflow-base` Step 6, plus these Singapore-specific patterns.

**DBS / POSB statement format.** DBS Business banking exports typically use CSV with DD/MM/YYYY or YYYY-MM-DD dates. Common columns: Transaction Date, Reference, Debit Amount, Credit Amount, Transaction Ref1, Transaction Ref2. The description field is often split across Ref1 and Ref2 — concatenate them for counterparty identification. DBS ibanking exports may use "CR" and "DR" labels. POSB business accounts follow the same format as DBS.

**OCBC statement format.** OCBC Velocity exports use CSV with columns: Transaction date, Value date, Description, Withdrawals, Deposits, Balance. Description field contains the counterparty name and reference. Cheque numbers appear as separate entries. FAST/PayNow transfers show as "FAST PAYMENT" or "PAYNOW" with the recipient name in the description.

**UOB statement format.** UOB BIBPlus exports use CSV with columns: Transaction Date, Transaction Description, Withdrawal, Deposit, Balance. The description field is a single concatenated field. GIRO payments appear as "GIRO" with the beneficiary name.

**Revolut / Wise Business.** Check the dates, original currency and counterparty against the actual statement format. Match any separate fee to the billed service and apply Section 3.1 or 3.9.

**Internal transfers.** Match both sides of an own-account transfer and keep confirmed transfers outside the supply and purchase totals.

**Sole proprietor drawings.** Reconcile confirmed personal drawings and keep them outside the supply and input-tax totals. Check the purpose of other payments with similar bank labels.

**Refunds and reversals.** Match the amount to the relevant original supply or purchase and credit note. Confirm whether it is a current-period adjustment or a prior-period return error under Section 5.14 before entering the amount.

**PayNow and FAST transfers.** PayNow transfers appear as "PAYNOW-" followed by mobile number or UEN. FAST transfers show "FAST" or "FAST PAYMENT". The counterparty name may be truncated — if unidentifiable, ask the client.

**Foreign currency transactions.** For taxable sales use the Singapore-dollar invoice amounts calculated from an IRAS-approved rate. For purchases use the Singapore-dollar GST on the valid invoice, and for imports use the Singapore-dollar GST on the permit. Record the amounts and conversion basis. Report the absolute value of the period’s relevant net realised exchange gains or losses in Box 3. [IRAS foreign currency and exchange gains](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/charging-gst-%28output-tax%29/foreign-currency-transactions)

**CPF, SDL and FWL entries.** Confirm the statutory contribution or levy from the payroll records and keep it outside the supply and taxable purchase totals.

**GIRO entries.** GIRO debits for recurring payments (rent, utilities, insurance). The description usually contains the beneficiary name. Map to the appropriate category using Section 3.

## Section 9 — Onboarding fallback (only when inference fails)

The workflow in `vat-workflow-base` Section 1 mandates inferring the client profile from the data first and only confirming with the client in Step 4. The questionnaire below is a fallback.

### 9.1 Entity type and trading name

- **Entity type and trading name** — Inference rule: sole proprietor names often match the account holder name; company names include "Pte Ltd", "Pte. Ltd.", "LLP". Fallback question: "Are you a sole proprietor, a private limited company (Pte Ltd), or a partnership/LLP?"

### 9.2 GST registration status

- **GST registration status.** Confirm the entity's registration number, effective dates and accounting period from the notice or portal before preparing the return.

### 9.3 Filing period

- **Filing period.** Use the exact prescribed accounting period on the return or portal. Check that the transaction and supporting records cover that entire period.

### 9.4 Industry and sector

- **Industry and sector** — Inference rule: counterparty mix, sales description patterns. IT, consultancy, F&B, retail, logistics are recognisable. Fallback question: "In one sentence, what does the business do?"

### 9.5 Employees

- **Employees** — Inference rule: CPF, salary, SDL, FWL outgoing transfers. Fallback question: "Do you have employees? If so, how many?"

### 9.6 Exempt supplies

- **Exempt supplies** — Inference rule: presence of financial service income, residential rental income, precious metals trading. Fallback question: "Do you make any GST-exempt sales (financial services, residential property, investment precious metals)?" If yes and non-de-minimis, R-SG-1 refuses.

### 9.7 International customers

- **International customers** — Inference rule: foreign bank credits, foreign currency, overseas company names. Fallback question: "Do you have customers outside Singapore? Are they businesses or consumers? Do any of them have an establishment in Singapore?"

### 9.8 Prior return and refund

- **Prior return and refund.** Reconcile a prior refund or outstanding payment to the IRAS GST account separately. Follow Section 5.14 when correcting an error in a filed return.

## Section 10 — Reference material

### Validation status

Version 2.2 gives the ordinary F5 workflow for 2026 accounting periods.

### Sources

**Primary legislation:**
1. Goods and Services Tax Act 1993, including the First Schedule for registration, the Fourth Schedule for exempt supplies, and section 21 for zero-rating. [Singapore Statutes Online](https://sso.agc.gov.sg/Act/GSTA1993?ProvIds=pr21-)
2. GST (General) Regulations — Regulations 26-29 (blocked input tax, apportionment), 29A (de minimis), 40 (pre-registration claims), 46 (returns)
3. GST (Amendment) Act 2022 (rate change to 8% and 9%)

**IRAS guidance:**
4. IRAS e-Tax Guide "GST: General Guide for Businesses"
5. IRAS e-Tax Guide "GST: Guide on Imports"
6. IRAS e-Tax Guide "GST: Reverse Charge"
7. IRAS e-Tax Guide "GST: Rate Change (2024)"
8. IRAS e-Tax Guide "GST: Voluntary Disclosure of Errors"

**Other:**
9. myTax Portal — https://mytax.iras.gov.sg
10. MAS exchange rates — https://www.mas.gov.sg/statistics/exchange-rates

### Known gaps

1. Verify actual invoices, permits and contracts where the supplier or supply is unclear.
2. Refer industry-specific F&B, retail, e-commerce and construction cases when a special rule applies.
3. Refer longer-period partial exemption adjustments and denominator exclusions where the provisional recovery changes.
4. Confirm applicable InvoiceNow requirements for the registrant and period separately.
5. Refer prescribed-goods customer accounting to the applicable workflow.
6. Use the separate overseas vendor rules where the business files as an overseas vendor.

### Change log

- **v2.2 (December 2026).** Updated ordinary filing, source evidence, reverse charge, gifts, zero-rating and the working paper.
- **v2.1 (4 October 2026):** Reverse charge rule restated at the prevailing rate (9% since 1 January 2024).
- **v2.0 (April 2026):** Full rewrite to align with Malta v2.0 structure. Quick reference moved to top (Section 1). Supplier pattern library restructured as literal lookup tables (Section 3) with Singapore-specific vendors (DBS, OCBC, UOB, Singtel, StarHub, M1, NTUC FairPrice, Grab, ComfortDelGro, GovTech, IRAS). Six worked examples added (Section 4). Tier 1 rules compressed (Section 5). Tier 2 catalogue restructured (Section 6). Excel working paper specification added (Section 7). Singapore bank statement reading guide added with DBS/OCBC format details (Section 8). Onboarding moved to fallback role (Section 9). Reference material moved to bottom (Section 10). Companion skill reference updated to vat-workflow-base v0.1.
- **v1.0 (April 2026):** Initial skill. Standalone document covering GST Act, box mappings, reverse charge, blocked categories, registration, filing deadlines, and penalties.

### Self-check

- Confirm the GST registration, prescribed period, filing and payment dates.
- Reconcile the supplies, purchase and tax totals to the supporting records.
- Check each reverse-charge value and eligible input amount separately.
- Reconcile conditional boxes and revenue to their respective records.
- Resolve material uncertainties and keep any required F7 or specialist work separate.

## End of Singapore GST Return Skill v2.2

This skill is incomplete without the companion file loaded alongside it: `vat-workflow-base` v0.1 or later (Tier 1, workflow architecture). Do not attempt to produce a GST F5 without both files loaded.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, accredited tax agent, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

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
