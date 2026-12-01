---
name: za-vat-return
description: Use this skill whenever asked about South African VAT returns for self-employed individuals or small businesses. Trigger on "South Africa VAT", "VAT201", "SARS VAT", "15% VAT", "eFiling VAT", "zero-rated SA", "VAT vendor" or questions about South African VAT filing, computation or registration. Covers ordinary VAT201 preparation, supporting records and SARS eFiling.
version: 2.3
jurisdiction: ZA
tax_year: 2026
last_updated: 2026-12-01
reviewed_by: Werner Britz
review_status: pending_review
depends_on:
  - vat-workflow-base
category: international
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# ZA VAT Return

## South Africa VAT Return (VAT201) -- Self-Employed Skill v2.3

> **Accountant review history.** **Werner Britz** reviewed the earlier rates and thresholds on 2026-06-12. The filing, registration and return-field changes in v2.3 await practitioner review.

## Section 1 -- Quick Reference

**Section 1 Quick Reference table**

| Field | Value |
| --- | --- |
| Country | South Africa |
| Tax | Value-Added Tax (VAT) at 15% |
| Currency | ZAR only |
| Primary legislation | Value-Added Tax Act 89 of 1991 (VAT Act) |
| Supporting legislation | Tax Administration Act 28 of 2011 (TAA); SARS interpretation notes |
| Tax authority | South African Revenue Service (SARS) |
| Filing portal | [SARS eFiling](https://www.sarsefiling.co.za/) |
| Ordinary filing frequency | Every 2 months for Category A or B. Confirm the assigned category and period in eFiling. |
| Filing and payment deadlines | See [section 5.3](#53-filing-deadlines) for the submission and payment channels. |
| Contributor | Open Accountants Community |
| Validated by | Werner Britz CA(SA), Spurwing CFO |
| Validation date | May 2026 |
| Skill version | 2.3 |

### Rate Table

**Rate Table**

| Rate | Application |
| --- | --- |
| 15% | Standard rate since 1 April 2018. Act 3 of 2026, s 13, prevented the proposed change from taking effect on 1 May 2025. [SARS VAT201 guide](https://www.sars.gov.za/guide-to-completing-the-value-added-tax-vat201-return/) · [Act 3 of 2026](https://www.parliament.gov.za/storage/app/media/Acts/2026/Act_3_of_2026_Rates_and_Monetary_Amounts_and_Amendment_of_Revenue_Laws_Act.pdf#page=10) |
| 0% | Exports of goods (s 11(1)(a), with the Export Regulation documents), services to a non-resident outside SA (s 11(2)(l)), basic foodstuffs (Schedule 2), petrol/diesel (s 11(1)(h)), international transport, agricultural inputs, going concern (s 11(1)(e)), gold to SARB/bank, illuminating paraffin |
| Exempt | Financial services in the narrow s 2 sense (interest, exchange margins, life insurance, dealing in securities; fee-based services are STANDARD-RATED under the proviso to s 2(1)), residential rental (s 12(c)), public road and rail transport of fare-paying passengers (s 12(g)), educational services by recognised institutions, childcare, donated goods sold by associations not for gain |

### Tax Fraction

- **Tax fraction** — For VAT-inclusive amounts at 15%: 15/115.

### Key Thresholds

**Key Thresholds table**

| Item | Amount (ZAR) |
| --- | --- |
| Compulsory registration | Under SARS practice from 1 April 2026, check whether taxable supplies exceed or are likely to exceed R2,300,000 in any consecutive 12-month period. Separately check whether a written contractual obligation will take taxable supplies above R2,300,000 in a 12-month period. |
| Voluntary registration | Under SARS practice from 1 April 2026, the ordinary past-supplies test is taxable supplies exceeding R120,000 in the previous 12 months. Other routes have separate conditions. |
| Payments basis eligibility | A natural person or a partnership made up only of natural persons can apply if taxable supplies have not exceeded R2,500,000 in the past 12 months and are unlikely to exceed it in the next 12 months. See section 5.4. |
| Full tax invoice threshold | Supplies above R5,000 (VAT inclusive): full tax invoice under s 20(4) |
| Abridged tax invoice | Supplies of more than R50 up to R5,000: abridged invoice acceptable (s 20(5)) |
| No invoice required | Supplies of R50 or less (s 20(6)); a till slip or sales docket is still needed to support the input claim |

SARS applies the registration amounts above for applications from 1 April 2026. Clause 21 of Bill B34–2026 proposes retrospective commencement on that date. Check the applicable instrument, qualifying exceptions and the 21-business-day application window. The written-contract test in VAT Act s 23(1)(b) took effect on 1 April 2014. Where a forecast without a written contract drives the result, confirm the statutory trigger and registration date with SARS. [SARS registration guidance](https://www.sars.gov.za/types-of-tax/value-added-tax/register-for-vat/) · [Act 31 of 2013, s 178](https://www.gov.za/sites/default/files/gcis_document/201409/37158act31of2013taxationlawsamend12dec.pdf#page=126) · [Parliament B34–2026 status](https://www.parliament.gov.za/bill/2335584) · [Bill cl 21](https://www.parliament.gov.za/storage/app/media/Bills/2026/B34-2026_Rates_and_Monetary_Amounts.pdf#page=13)

Keep the ordinary invoice or alternative prescribed evidence for the applicable consideration band. [SARS tax invoices](https://www.sars.gov.za/businesses-and-employers/government/tax-invoices/)

### Conservative Defaults

**Conservative Defaults table**

| Ambiguity | Default |
| --- | --- |
| Registration status unknown | STOP -- do not compute |
| Accounting basis unknown | Confirm the SARS basis before finalising. Invoice basis is the ordinary statutory basis. |
| Supply classification unknown | Flag for evidence and keep the line out of the final return calculation until resolved. |
| Private use proportion unknown | Hold the mixed-use input claim until the taxable-use share is supported. |
| Second-hand goods claim | Not claimable until documentation confirmed |

### Required Inputs

**For initial triage:** Bank transactions and the VAT period. Confirm vendor registration, the assigned period and the accounting basis before preparing the return. Reconcile to the sales and purchase records and check the documentary basis for input tax under VAT Act ss 16 and 20. [SARS VAT201 guide](https://www.sars.gov.za/guide-to-completing-the-value-added-tax-vat201-return/)

**Recommended:** Sales invoices, purchase invoices with VAT shown, prior period VAT201.

**Ideal:** Complete invoice register, filing category confirmation, prior year VAT reconciliation.

### Refusal Catalogue

- **R-ZA-1. Registration unresolved.** If the client has no active vendor registration, check both compulsory tests and any voluntary application. Refer a possible late registration or cancellation to a practitioner. A fall in taxable supplies does not automatically cancel registration. [SARS registration guidance](https://www.sars.gov.za/types-of-tax/value-added-tax/register-for-vat/) · [SARS Budget 2026 FAQ](https://www.sars.gov.za/about/sars-tax-and-customs-system/budget/budget-2026-frequently-asked-questions/)
- **R-ZA-2: Cross-border services** — Complex cross-border service transactions and customs VAT require specialist review. Escalate.
- **R-ZA-3 -- VAT grouping** — South Africa has no VAT group registration of the UK kind. The nearest equivalents, separate registration of a vendor's branches under s 50 and a single registration for a foreign group's branches under s 23(2A), are outside this skill's scope. Escalate.  _(VAT Act s 50, s 23(2A))_
- **R-ZA-4: Large complex transactions** — Transactions involving property, construction, or financial instruments require specialist review. Escalate.

### 3.1 Income Patterns (Credits)

Use bank narrations to find transactions for review. Determine the VAT category and any deductible input from the actual supply, invoice and supporting records.

**Income Patterns table**

| Pattern | Tax Line | Treatment | Notes |
| --- | --- | --- | --- |
| EFT FROM [client] / EFT CREDIT | Receipt review | Trace to source records | Check the invoice, payment record or non-sales explanation. |
| INSTANT MONEY / CASH DEPOSIT | Receipt review | Trace to cash records | Reconcile to the cash book or point-of-sale records. |
| PAYFAST PAYOUT / PAYFAST SETTLEMENT | Settlement | Reconcile the gross receipts | Check the sales records, refunds and separately documented fees. |
| YOCO SETTLEMENT / YOCO PAYOUT | Settlement | Reconcile the gross receipts | Check the sales records, refunds and separately documented fees. |
| SNAPSCAN PAYOUT | Settlement | Reconcile the gross receipts | Check the sales records, refunds and separately documented fees. |
| ZAPPER SETTLEMENT | Settlement | Reconcile the gross receipts | Check the sales records, refunds and separately documented fees. |
| CAPITEC / FNB / ABSA / NEDBANK / STD BANK CREDIT | Potential taxable supply | Classify by the character of the receipt | A bank credit is not a VAT classifier: the same credit can be a taxable sale (output VAT), rent of a dwelling (exempt), a loan drawdown or a capital injection (outside VAT). Trace it to the invoice or agreement |
| SWIFT / FOREIGN CURRENCY CREDIT | Possible cross-border supply | Verify the supply and zero-rating conditions | Check the goods export documents or the service conditions in s 11(2)(l). Use Field 2A for qualifying exported goods and Field 2 for qualifying services. [SARS VAT 404](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=63) |
| INSURANCE PAYOUT / CLAIM SETTLEMENT | Possible deemed supply | Check VAT Act s 8(8) | Check the policy, what the payment covers and the underlying taxable use. |
| INTEREST / INT EARNED | Exempt | NOT taxable | Bank interest -- financial service (s 12(a) read with s 2(1)(f)) |
| SARS REFUND | EXCLUDE | Not income | Tax refund |
| LOAN DRAWDOWN | EXCLUDE | Not income | Loan proceeds |

### 3.2 Expense Patterns (Debits)

**Expense Patterns table**

| Pattern | Expense Category | Treatment | Notes |
| --- | --- | --- | --- |
| OFFICE RENT / COMMERCIAL LEASE | Rent | Input VAT claimable only where the landlord is VAT-registered and issues a tax invoice | Many individual landlords are below the threshold and charge no VAT, in which case there is no input to claim. Residential rent is exempt whatever the landlord's status (s 12(c)) |
| ESKOM / CITY POWER / CITY OF CAPE TOWN | Utilities | Check the invoice breakdown and taxable use | The separate municipal property rates charge is zero-rated under s 11(2)(w). A combined flat charge with standard-rated utilities is subject to the standard rate. [SARS VAT 404, ch 6](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=64) |
| TELKOM / VODACOM / MTN / CELL C / RAIN | Communications | Business portion claimable | Mixed use: apportion |
| ENGEN / SHELL / CALTEX / SASOL | Fuel | ZERO-RATED (s 11(1)(h)) -- no VAT on fuel | Lubricants, car-wash, shop purchases at fuel stations are 15% |
| TAKEALOT / MAKRO / GAME | Purchases | Review the invoice and use | Separate goods by actual item, taxable use and eligibility. |
| GOOGLE ADS / META / LINKEDIN | Advertising | Review the invoice and use | Check the actual supplier and South African VAT shown. Apply section 6.2 to a possible imported service. |
| SANTAM / HOLLARD / OUTSURANCE / DISCOVERY INSURE (premiums) | Insurance | Input VAT claimable | Short-term premiums (asset, business interruption, public liability, fleet) are standard-rated and the insurer issues a tax invoice; a claim payout is a deemed supply with output VAT under s 8(8). Life and income-protection premiums are exempt financial services with no input |
| UBER SA / BOLT SA / TAXI | Travel | EXEMPT (s 12(g)) -- fare is exempt; no input VAT claimable | Only the small booking fee (if separately shown) may carry input VAT |
| SARS INCOME TAX / SARS PAYE | EXCLUDE | Tax payment | Not deductible |
| SARS VAT PAYMENT | EXCLUDE | VAT payment | Not input tax |
| BANK CHARGES / FNB FEE / ABSA FEE | Input 15% | Input VAT claimable | Fee-based services are standard-rated per s 2(1) proviso; banks issue monthly VAT tax invoices |
| MOTOR CAR PURCHASE / LEASE / RENTAL (AVIS, EUROPCAR, HERTZ, BIDVEST) | BLOCKED | Input tax blocked under s 17(2)(c) | "Motor car" includes sedans, SUVs, double-cab bakkies, minibuses. Running costs (fuel, repairs) ARE claimable |
| CLIENT LUNCHES / ENTERTAINMENT / CORPORATE GIFTS | BLOCKED | Input tax blocked under s 17(2)(a) | Unless vendor is in the business of providing entertainment |
| CHECKERS / SHOPRITE / PICK N PAY / WOOLWORTHS / SPAR | Office supplies | Input VAT claimable if for resale | For office consumption (tea, coffee, staff fridge), input tax is BLOCKED under s 17(2)(a) entertainment block regardless of whether items are zero-rated or standard-rated. Only claimable where items are for resale |
| OWN TRANSFER / PERSONAL | EXCLUDE | Drawings | Not business |

### 3.3 Zero-Rated Supply Indicators

**Zero-Rated Supply Indicators table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| EXPORT / INTERNATIONAL SHIPMENT | Zero-rated output | Goods exported from SA |
| BROWN BREAD / MAIZE MEAL / RICE / EGGS / MILK | Zero-rated | Basic foodstuffs |
| FUEL LEVY / PETROL / DIESEL | Zero-rated | Fuel levy applies instead |

### 3.4 Transport Patterns

**Transport Patterns table**

| Pattern | Expense Category | Treatment | Notes |
| --- | --- | --- | --- |
| FLYSAFAIR / LIFT / CEMAIR | Domestic flights | Input VAT claimable | Domestic air travel is standard-rated at 15% |
| SA AIRLINK | Domestic flights | Input VAT claimable | Standard-rated |
| UBER SA / BOLT SA / TAXI | Local transport | EXEMPT (s 12(g)) | Fare is exempt; no input VAT. Only the booking fee (if separately shown) may carry input VAT |
| GREYHOUND / INTERCAPE | Long-distance bus | EXEMPT (s 12(g)) | Public road transport of fare-paying passengers |

### 3.5 Payment Processor Fees

**Payment Processor Fees table**

| Pattern | Expense Category | Treatment | Notes |
| --- | --- | --- | --- |
| PAYFAST FEE / PAYFAST CHARGE | Payment processing | Input 15% | Standard-rated -- fee-based processing is not a financial service per s 2(1) proviso |
| YOCO FEE / YOCO CHARGE | Payment processing | Input 15% | Standard-rated -- fee-based processing is not a financial service per s 2(1) proviso |
| PEACH PAYMENTS FEE | Payment processing | Input 15% | Standard-rated -- fee-based processing is not a financial service per s 2(1) proviso |

### Example 1 -- Standard Bimonthly Return

**Input:** Standard-rated supplies R500,000 (VAT-exclusive, from the sales invoices). Purchases R200,000 (VAT-exclusive, all standard-rated, valid tax invoices held).

**Reasoning:**
Output VAT: R500,000 x 15% = R75,000. Input VAT: R200,000 x 15% = R30,000. VAT payable: R75,000 - R30,000 = R45,000. VAT-inclusive supply total: R575,000 (Field 1); output VAT R75,000 (Field 4). VAT-inclusive purchase total: R230,000; input VAT R30,000 (Field 15).

Use the VAT amounts and basis shown on the invoices. If R500,000 and R200,000 are VAT-inclusive for the same confirmed and fully eligible supplies, output VAT is R65,217.39, input VAT is R26,086.96 and VAT payable is R39,130.43.

**Classification:** VAT payable R45,000 (Field 20) on the VAT-exclusive facts.

### Example 2 -- Exporter in Refund Position

**Input:** Zero-rated exports R800,000. Purchases R300,000 (standard-rated).

**Reasoning:**
Output VAT is R0. With the prescribed export evidence and valid input documents, input VAT is R300,000 x 15% = R45,000 and the return shows a R45,000 refund. SARS may withhold payment during verification under TAA s 190. [SARS VAT 404 on exports](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=115) · [TAA s 190 amendment](https://www.sars.gov.za/wp-content/uploads/Legal/AmendActs/LPrim-AA-2020-03-Tax-Administration-Laws-Amendment-Act-24-of-2020-GG44082-20-January-2021.pdf#page=30)

**Classification:** VAT refund R45,000; flag the export documents for the reviewer.

### Example 3 -- Second-Hand Goods Purchase

**Input:** A vendor buys qualifying second-hand goods in South Africa for taxable resale. The qualifying resident seller charges no VAT. The vendor receives the goods and pays R50,000 in the same period. The open market value is at least R50,000 and all required evidence is available.

**Reasoning:**
For the fully paid eligible stock purchase, notional input tax is R50,000 x 15/115 = R6,521.74. The limit is the tax fraction of the lower of the open market value and the consideration, subject to the amount paid and the evidence requirements. Keep the VAT264 or prescribed records, seller particulars and proof of payment. Use Field 15 for this noncapital purchase. [SARS VAT 404, ch 8](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=75) · [SARS VAT201 guide](https://www.sars.gov.za/guide-to-completing-the-value-added-tax-vat201-return/)

**Classification:** Input tax R6,521.74 (Field 15). Flag for reviewer on documentation.

### Example 4 -- Bad Debt Relief

**Input:** An invoice-basis vendor previously accounted for VAT on a R23,000 standard-rated invoice, including VAT. The whole debt is irrecoverable and the vendor has written it off.

**Reasoning:**
VAT Act s 22(1) allows an ordinary invoice-basis vendor a deduction for the VAT on an irrecoverable taxable debt written off after accounting for the output VAT. Include R23,000 x 15/115 = R3,000 in Field 17. If the vendor later recovers the debt, account for the applicable output VAT on the amount recovered. Check the special rules before claiming for a transferred debt or a connected-party debt. [SARS VAT201 guide](https://www.sars.gov.za/guide-to-completing-the-value-added-tax-vat201-return/) · [Tax Court VAT 2060, s 22](https://www.sars.gov.za/wp-content/uploads/Legal/Judgments/TC/DRJ-TC-2021-18-SARSTC-VAT-2060-VAT-2021-DBN-8-October-2021.pdf#page=12)

**Classification:** Input tax deduction R3,000.

### Example 5 -- Advertising and Imported Services

**Input:** A vendor purchases advertising for R50,000. Check the actual supplier, invoice and use of the services.

**Reasoning:**
If a registered supplier charges 15% South African VAT, R50,000 is VAT-inclusive and the vendor holds a valid tax invoice for wholly taxable use, Field 15 input VAT is R6,521.74. If a foreign supplier charges no South African VAT and the statutory imported-services test is met on the 40% exempt-use share, assume the consideration is the taxable value and no exemption applies. Using those facts, Field 12 is R50,000 x 40% x 15% = R3,000. [SARS VAT 404, ch 12](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=128)

**Classification:** Use the documented facts of the applicable example. Hold the classification if supplier registration, place of use, valuation or an exemption needs confirmation.

### 5.1 VAT201 Return Fields

**VAT201 Return Fields table**

These fields follow the SARS VAT201 guide effective 12 May 2025. Check the current eFiling return for the actual tax period. [SARS VAT201 return guide](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-ELEC-04-G01-Guide-for-completing-the-Value-Added-Tax-VAT201-Declaration-External-Guide.pdf#page=17)

| Field | Description |
| --- | --- |
| 1 | Standard-rated supplies (VAT-inclusive, excluding capital goods) |
| 1A | Standard-rated capital goods supplied (VAT-inclusive) |
| 2 | Zero-rated supplies (excluding exports) |
| 2A | Zero-rated exported goods |
| 3 | Exempt and non-supplies |
| 4 | Output VAT on Field 1 (Field 1 x 15/115) |
| 4A | Output VAT on Field 1A (Field 1A x 15/115) |
| 5 | VAT-exclusive all-inclusive charge for qualifying commercial accommodation supplied for a continuous period exceeding 28 days |
| 6 | Field 5 x 60% |
| 7 | VAT-exclusive amount for commercial accommodation supplied for 28 days or less |
| 8 | Field 6 plus Field 7 |
| 9 | Output VAT on commercial accommodation (Field 8 x 15%) |
| 10 | Change-in-use / second-hand goods exported (consideration) |
| 11 | Field 10 x 15/115 |
| 12 | Other output adjustments and imported services |
| 13 | Total output tax (4 + 4A + 9 + 11 + 12) |
| 14 | Input VAT on capital goods |
| 14A | Input VAT on imported capital goods |
| 15 | Input VAT on other goods/services |
| 15A | Input VAT on imported other goods/services |
| 16 | Change-in-use input adjustment |
| 17 | Bad debts (s 22 relief) |
| 18 | Other input adjustments |
| 19 | Total input tax (14 + 14A + 15 + 15A + 16 + 17 + 18) |
| 20 | Net VAT payable / refundable (13 - 19) |

A longer accommodation charge that does not qualify for the all-inclusive treatment goes in Field 1 at its VAT-inclusive value when standard-rated. Refer mixed or disputed accommodation to a practitioner. [SARS VAT201 guide](https://www.sars.gov.za/guide-to-completing-the-value-added-tax-vat201-return/)

### 5.2 Filing Categories

**Filing Categories table**

| Category | Frequency | Who |
| --- | --- | --- |
| A | Every 2 months | Assigned periods end in January, March, May, July, September or November |
| B | Every 2 months | Assigned periods end in February, April, June, August, October or December |
| C | Monthly | Includes vendors that exceed or are likely to exceed R30,000,000 of taxable supplies in a consecutive 12-month period. SARS also lists application and repeated noncompliance routes. |
| D | Every 6 months | Confirm SARS allocation and eligibility for the farming or registered micro-business route. |
| E | Annual | Confirm SARS allocation and the conditions for qualifying connected-party supplies by a company or trust. |

Category F ended on 1 July 2015. Use the assigned category and tax period in eFiling. [SARS tax periods](https://www.sars.gov.za/types-of-tax/value-added-tax/tax-periods-for-vat-vendors/) · [Act 44 of 2014, s 28](https://www.sars.gov.za/wp-content/uploads/Legal/AmendActs/LAPD-LPrim-AA-2014-03-Tax-Administration-Laws-Amendment-Act-44-of-2014-GG-38406.pdf#page=40)

### 5.3 Filing Deadlines

**Filing Deadlines table**

| Route | VAT201 due | VAT payment due |
| --- | --- | --- |
| Return and payment through SARS eFiling | Last business day | Last business day |
| Return through SARS eFiling, payment by internet-banking EFT | Last business day | Last business day |
| Permitted manual submission with EFT or payment at an accepted bank | 25th | 25th |

Apply these dates in the month following the end of the tax period. Use the preceding business day when the 25th falls on a weekend or public holiday. Check the due date shown on the return and allow for bank processing so that SARS receives the payment by that date. Confirm any different notice or payment route with SARS. [SARS vendor obligations](https://www.sars.gov.za/types-of-tax/value-added-tax/obligations-of-a-vat-vendor/) · [SARS VAT 404, s 10.4](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=104)

### 5.4 Payments Basis (s 15)

Use invoice basis unless SARS confirms that the vendor qualifies for payments basis. For an ordinary natural person or a partnership of natural persons, check the past and expected 12-month taxable-supply tests in section 1 and obtain SARS approval. On payments basis, generally account for VAT when payment is received or made. Keep documentary support for each input claim. [SARS Tax Guide for Small Businesses](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-Gen09-Tax-Guide-for-Small-Businesses.pdf#page=80) · [SARS VAT Connect on s 15](https://www.sars.gov.za/businesses-and-employers/my-business-and-tax/newsletters/vat-connect-issue-10-march-2020/)

Under VAT Act s 15(2A), a payments-basis vendor generally accounts for a supply of goods or services on invoice basis when the consideration in money is R100,000 or more. Fixed property follows its own rule. The section also excepts public authorities, municipalities and municipal entities for the listed utility and waste services. Check the separate timing rule for instalment credit agreements. The current wording of s 15(2A) took effect on 1 April 2017. [Act 15 of 2016, s 85](https://www.parliament.gov.za/storage/app/media/Acts/2016/Act_15_of_2016_Taxation_Laws_Amendment_Act.pdf#page=92) · [SARS VAT 404, s 4.5](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=45)

### 5.5 Penalties (TAA Chapter 15)

**Penalties table**

| Offence | Penalty |
| --- | --- |
| Late payment | 10% of VAT unpaid by the due date under VAT Act s 39 and TAA s 213. [SARS VAT 404, ch 10](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=108) |
| Late return, tax paid on time | Check the SARS notice and any administrative penalty separately from the late-payment penalty. |
| Interest | SARS Table 1 shows 10.25% a year from 1 March to 31 August 2026 and 10.50% a year from 1 September 2026 until the next prescribed change. For late VAT, apply the VAT Act s 39 timing and verify the rates for the actual months concerned. [SARS Table 1](https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-01-Interest-Rates-Table-1.pdf#page=4) · [SARS Interpretation Note 68](https://www.sars.gov.za/wp-content/uploads/Legal/Notes/LAPD-IntR-IN-2013-01-IN68-Provisions-Tax-Administration-Act-Not-Commenced.pdf) |
| Understatement | 10% to 200% of the shortfall depending on behaviour (TAA ss 222 to 224) |

### 6.1 Mixed Supplies Apportionment

- Allocate directly attributable VAT before apportioning mixed-use input. For a mixed-use purchase, check the applicable version of BGR 16, the vendor's ruling if any and the s 17(1) conditions, including any de minimis rule. Hold the mixed-use claim if the method or inputs are unresolved. [SARS VAT Connect, apportionment and rulings](https://www.sars.gov.za/businesses-and-employers/my-business-and-tax/newsletters/vat-connect-issue-18-november-2024/)

### 6.2 Imported Services (Reverse Charge, s 7(1)(c))

- Under VAT Act ss 1, 7(1)(c) and 14, check the supplier, the recipient's residence and the use of the service in South Africa. Imported-services VAT applies to the qualifying non-taxable-use portion, subject to the statutory exceptions. A vendor declares applicable imported-services VAT in Field 12 and pays it with the VAT for that period. SARS tells a person outside the VAT system to retain the VAT215 record and pay through eFiling. For electronic services on which a registered supplier charges South African VAT, apply the ordinary input conditions and verify taxable use and documentation. [SARS VAT 404, ch 12](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=128)

### 6.3 Second-Hand Goods Input Tax (s 16(3)(a)(ii))

- Check the statutory second-hand supply, residency, location, payment and records before quantifying notional input tax. Apply the limit to the VAT amount as in Example 3. Refer instalments, part payments, capital assets and connected-party cases for review. [SARS VAT 404, ch 8](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/Legal-Pub-Guide-VAT404-VAT-404-Guide-for-Vendors.pdf#page=75)

### 6.4 Change from Payments to Invoice Basis

When a natural person or partnership no longer meets the payments-basis conditions above, confirm the effective date and transitional adjustments with SARS before changing basis. [SARS VAT Connect on s 15](https://www.sars.gov.za/businesses-and-employers/my-business-and-tax/newsletters/vat-connect-issue-10-march-2020/)

### 6.5 Motor vehicle -- is it a "motor car" as defined?

- **Motor vehicle test** — What it shows: Vehicle purchase, lease, rental, or maintenance payment. What's missing: Whether the vehicle is a "motor car" as defined in s 1 (objective test per IN 82 -- passenger area vs loading area). Conservative default: BLOCKED -- no input tax on supply of motor car. Question: "Is this a passenger vehicle (sedan, SUV, hatchback, double-cab bakkie, minibus)? If yes: input on purchase/lease/rental is blocked under s 17(2)(c). Running costs (fuel, repairs, insurance) are claimable for business use." Exception: vendor who continuously supplies motor cars in ordinary course (dealers, rental companies).

### 6.6 Entertainment -- which exception applies?

- **Entertainment sub-cases** — Input tax on entertainment (meals, beverages, accommodation, social functions, prizes, hampers, corporate gifts, golf days, year-end functions) is blocked under s 17(2)(a). Default: blocked. Exceptions to test: the vendor is in the business of supplying entertainment (restaurants, hotels, venues); subsistence for an employee away from the usual place of work for at least one night; an employee canteen that charges at least cost; bona fide promotional gifts within the BGR conditions; and long-distance road transport operators' meals for their personnel. Question: "Is the vendor in the entertainment trade, or does one of the listed exceptions apply?"  _(VAT Act s 17(2)(a); BGR 16; SARS IN 70)_

### 6.7 Fringe benefits -- output VAT on employee benefits (s 18(3))

- **Deemed supplies to employees** — A VAT-registered employer who grants a Seventh Schedule fringe benefit makes a deemed taxable supply under s 18(3) and pays output VAT on the cash equivalent in the tax period in which the benefit accrues (s 9(7), s 10(13)). Common items: the right of use of a company vehicle, free or cheap services, and assets given below market value, where the underlying supply would be taxable. Excluded by the proviso to s 18(3): a benefit that is an exempt supply (a low-interest loan is an exempt financial service under s 12(a); residential accommodation is exempt under s 12(c)), a zero-rated supply, or a supply of entertainment (the proviso names exempt supplies, zero-rated supplies and entertainment; it does not exclude the use of a motor car whose input tax was denied under s 17(2)(c), which is a deemed supply valued at the prescribed 0.3% below). No output VAT arises on the excluded benefits. For the use of a vehicle the consideration is not the Seventh Schedule's income-tax value (3.5% of the determined value a month, or 3.25% with a maintenance plan, which drives PAYE only): s 10(13) deems it to be the amount the Minister prescribes, 0.3% of the determined value a month where the vehicle is a motor car whose input tax was denied under s 17(2)(c) and 0.6% a month for any other vehicle (the regulation reduces that 0.6% consideration by any amount the employee pays for the right of use, up to the consideration itself), and the output tax is the tax fraction (15/115) of that amount.  _(VAT Act s 10(13) and the regulation under it; SARS VAT 404 Guide for Vendors, fringe benefits)_ Question: "Do you employ staff and grant any of these benefits?"  _(VAT Act s 18(3), s 9(7), s 10(13); Income Tax Act Seventh Schedule)_

### 6.8 Tax invoice compliance (s 20)

- For consideration above R5,000, check the full tax invoice requirements in VAT Act s 20(4) and the SARS checklist. Above R50 and up to R5,000, an abridged invoice may qualify. At R50 or less, retain a till slip or other accepted document showing the VAT if claiming a deduction. [SARS tax invoices](https://www.sars.gov.za/businesses-and-employers/government/tax-invoices/)

### 6.9 Diesel refund

- **Out of scope** — Vendors in mining, farming, electricity generation, rail, foreign-going ships and offshore operations complete the diesel refund schedule (Fields 21 to 38) on the VAT201. Refer to a specialist.  _(Customs and Excise Act Schedule 6 Part 3; VAT Act s 75)_

## Section 7 -- Working Paper Template

```
SOUTH AFRICA VAT WORKING PAPER (VAT201)
Vendor: _______________  VAT Number: ___________
Period: ___________  SARS-assigned category: ___________
Basis: Invoice / Payments

A. OUTPUT (SALES)
  A1. Standard-rated supplies, VAT-inclusive, excl. capital goods -> Field 1   ___________
  A2. Standard-rated capital goods supplied, VAT-inclusive -> Field 1A         ___________
  A3. Output VAT: A1 x 15/115 -> Field 4; A2 x 15/115 -> Field 4A             ___________
  A4. Zero-rated supplies -> Field 2 (excl. exports) / Field 2A (exported goods) ___________
  A5. Exempt supplies -> Field 3                                                ___________
  A6. Commercial accommodation, qualifying long and short stays -> Fields 5 to 9 ___________
  A7. Change-in-use and second-hand goods exported -> Field 10 / Field 11       ___________
  A8. Other output adjustments and imported services -> Field 12                ___________
  A9. Total output tax (4 + 4A + 9 + 11 + 12) -> Field 13                       ___________

B. INPUT (PURCHASES)
  B1. Input VAT on capital goods -> Field 14 (imported: Field 14A)              ___________
  B2. Input VAT on other goods and services -> Field 15 (imported: Field 15A)   ___________
  B3. Change-in-use input adjustment -> Field 16                                ___________
  B4. Bad debts (s 22) -> Field 17                                              ___________
  B5. Other input adjustments -> Field 18                                       ___________
  B6. Blocked input (entertainment, motor cars): excluded, no field             ___________
  B7. Total input tax (14 + 14A + 15 + 15A + 16 + 17 + 18) -> Field 19         ___________

C. NET VAT
  C1. Net VAT payable / (refundable): Field 13 - Field 19 -> Field 20           ___________
  C2. Prior period credit carried forward (per the SARS statement of account)   ___________

REVIEWER FLAGS:
  [ ] Registration and vendor number confirmed?
  [ ] Filing category confirmed?
  [ ] Accounting basis confirmed?
  [ ] Tax invoices held for all input claims (full, abridged or till slip by value band)?
  [ ] Second-hand goods documentation complete (VAT264, identity, proof of payment)?
  [ ] Zero-rated vs exempt correctly distinguished; export documents held?
  [ ] Motor car and entertainment inputs blocked?
  [ ] Output VAT on fringe benefits (s 18(3)) and change-in-use adjustments (s 18) included?
```

### South African Bank Statement Formats

**Bank Statement Formats table**

| Bank | Format | Key Fields |
| --- | --- | --- |
| FNB | CSV / PDF | Date, Description, Amount, Balance |
| ABSA | CSV | Date, Description, Debit, Credit, Balance |
| Standard Bank | CSV | Date, Description, Debit, Credit, Balance |
| Nedbank | CSV | Date, Description, Debit, Credit, Balance |
| Capitec | CSV | Date, Description, Debit, Credit, Balance |
| Investec | CSV | Date, Description, Debit, Credit, Balance |

### Key SA Banking Narrations

**Key SA Banking Narrations table**

| Narration | Meaning | Classification Hint |
| --- | --- | --- |
| EFT CREDIT / INWARD PAYMENT | Bank transfer in | Potential income |
| DEBIT ORDER / DEBI CHECK | Direct debit | Regular expense |
| POS / CARD PURCHASE | Point of sale | Expense |
| CASH DEPOSIT | Cash received | Income |
| SARS / RECEIVER OF REVENUE | Tax payment or refund | Exclude |
| BANK CHARGES / SERVICE FEE | Bank fee | Standard-rated 15% -- input claimable (s 2(1) proviso) |

## Section 9 -- Onboarding Fallback

If only bank transactions are available, prepare a reconciliation and list the unsupported classifications. Verify the registration, SARS-assigned period and accounting basis before preparing the return. Reconcile each tax amount to the invoices or other prescribed evidence. Flag possible capital purchases separately. [SARS VAT201 guide](https://www.sars.gov.za/guide-to-completing-the-value-added-tax-vat201-return/)

Present these questions:

```
ONBOARDING QUESTIONS -- SOUTH AFRICA VAT
1. Are you registered as a VAT vendor? What is your VAT number?
2. Which tax period and category does SARS show in eFiling?
3. Are you on invoice basis or payments basis?
4. What types of goods or services do you sell?
5. Do you make any zero-rated supplies (exports, basic foodstuffs)?
6. Do you make any exempt supplies (financial, residential rent, education)? Do you buy anything used for both taxable and exempt supplies (mixed-use input)?
7. Do you purchase second-hand goods from non-vendors?
8. Do you import services from non-resident suppliers, and do their invoices show SA VAT?
9. Do you have any motor cars (including double cabs, station wagons, SUVs, minibuses) in the business? Have you claimed input tax on the purchase, lease or rental of any vehicle?
10. Do you employ staff and grant any fringe benefits (company car, low-interest loan, assets below market value, free or cheap services, accommodation)?
11. Do you incur entertainment, meals, accommodation or social functions for clients or staff?
12. Do all your supplier tax invoices meet the s 20 requirements? Has SARS queried any?
```

### Key Legislation

**Key Legislation table**

| Topic | Section |
| --- | --- |
| Definitions ("motor car", "entertainment", "tax fraction") | VAT Act s 1 |
| Financial services and the fee-based proviso | VAT Act s 2 |
| Imposition of VAT; imported services | VAT Act s 7, s 14 |
| Deemed supplies (insurance payouts, fringe benefits) | VAT Act s 8(8), s 18(3) |
| Time and value of supply | VAT Act s 9, s 10 |
| Zero-rated supplies | VAT Act s 11 |
| Exempt supplies | VAT Act s 12 |
| Accounting basis | VAT Act s 15 |
| Input tax; blocked input; apportionment | VAT Act s 16, s 17 |
| Change-in-use adjustments | VAT Act s 18 |
| Tax invoices | VAT Act s 20 |
| Bad debts | VAT Act s 22 |
| Registration | VAT Act s 23 |
| Filing | VAT Act s 27, 28 |
| Agents and principals | VAT Act s 54 |
| Late-payment interest and penalty | VAT Act s 39. The penalty follows TAA s 213. |
| Administrative and understatement penalties | TAA s 210 and ss 222 to 224 |

### Known Gaps / Out of Scope

- Cross-border services (complex)
- Customs VAT on imports
- VAT grouping
- Large-value property transactions

### Changelog

**Changelog table**

| Version | Date | Change |
| --- | --- | --- |
| 2.3 | December 2026 | Checked the registration guidance, filing periods, payment cutoffs, accommodation fields and bad-debt example. |
| 2.2 | November 2026 | Interest rate updated to SARS Table 1 (10.50% from 1 September 2026) |
| 2.1 | May 2026 | Validated by Werner Britz CA(SA); corrected R2.3m registration threshold; corrected bank charges and payment processor fees to standard-rated; corrected VAT201 field structure; added motor car block; corrected Uber/Bolt to exempt; corrected fuel to zero-rated; added entertainment block; removed Kulula (ceased 2022) |
| 2.0 | April 2026 | Full rewrite to v2.0 structure; SA bank formats; local payment patterns (PayFast, Yoco, SnapScan); worked examples |
| 1.0 | 2025 | Initial version |

### Self-Check

- [ ] Registration and vendor number confirmed?
- [ ] Filing category and accounting basis confirmed?
- [ ] Tax fraction 15/115 used consistently?
- [ ] Zero-rated vs exempt correctly distinguished?
- [ ] Second-hand goods claims properly documented?
- [ ] Has the vendor accounted for VAT and written off the debt as irrecoverable under s 22?
- [ ] Motor car inputs blocked (s 17(2)(c)) and entertainment inputs blocked (s 17(2)(a))?
- [ ] Output VAT on fringe benefits (s 18(3)) and change-in-use adjustments (s 18) included?

## PROHIBITIONS

- **NEVER claim input tax on exempt supplies** — only taxable (including zero-rated) supplies qualify
- **NEVER charge VAT if not registered as a vendor** — 
- **NEVER use a rate other than 15% for standard-rated supplies** — 
- **NEVER confuse zero-rated (input tax claimable) with exempt (input tax NOT claimable)** — 
- **NEVER claim input tax without a valid tax invoice (for supplies over R50)** — 
- Confirm the actual VAT201 period, submission deadline and payment deadline before finalising.
- **NEVER apply payments basis without SARS approval** — 
- **NEVER claim notional input on second-hand goods without proper documentation and declarations** — 
- **NEVER claim input on the supply (purchase, lease, rental) of a motor car as defined, unless within an exception under s 17(2)(c)** — 
- **NEVER claim input on entertainment, accommodation, or food and beverages unless the vendor is in the business of providing entertainment or the supply is to an employee away from usual place of work** — 
- **NEVER exclude bank service fees as exempt -- they are standard-rated and input claimable (s 2(1) proviso)** — 
- **NEVER omit output VAT on Seventh Schedule fringe benefits granted to employees under s 18(3)** — 
- **NEVER present calculations as definitive -- always label as estimated and direct client to a SARS-registered tax practitioner** — 

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a registered tax practitioner, chartered accountant (CA(SA)), or equivalent licensed practitioner in South Africa) before filing or acting upon.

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
