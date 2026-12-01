---
name: sg-income-tax
description: Use this skill whenever asked about Singapore income tax for self-employed individuals. Trigger on phrases like "how much tax do I pay in Singapore", "Form B", "Form B1", "IRAS income tax", "trade income", "capital allowances Singapore", "personal reliefs", "tax residence 183 days", "Section 10(1)(a)", "CPF self-employed", "self-employed tax Singapore", "myTax Portal", "DBS Bank statement", "OCBC income", "PayNow transfer", "Stripe Singapore", or any question about filing or computing income tax for a Singapore sole proprietor or freelancer. This skill covers progressive rates (0--24%), trade income computation, capital allowances (Section 19/19A), approved deductions, personal reliefs, CPF MediSave, tax residence rules, filing deadlines, and penalties. ALWAYS read this skill before touching any Singapore income tax work.
version: 2.2
jurisdiction: SG
tax_year: 2027
tax_year_notes: "YA 2027, generally for income earned in 2026. Confirm the basis period for each trade."
last_updated: 2026-12-01
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# SG Income Tax

## Section 1 -- Quick Reference

**Quick Reference**

| Field | Value |
| --- | --- |
| Country | Singapore |
| Tax | Income Tax (progressive 0--24%) |
| Workpaper currency | SGD. Keep the original currency and exchange-rate evidence for foreign amounts. |
| Tax year basis | YA 2027 generally assesses 2026 income. Confirm the accounting basis period for trade income. YA 2026 and the dated examples below concern 2025 income. |
| Primary legislation | Income Tax Act 1947 (ITA) |
| Tax authority | Inland Revenue Authority of Singapore (IRAS) |
| Filing portal | myTax Portal (mytax.iras.gov.sg) via Singpass |
| Filing deadline | 18 April 2027 for the ordinary YA 2027 individual return. Confirm the notice and filing channel for the taxpayer. [IRAS 2027 calendar](https://www.iras.gov.sg/due-dates?dueYear=2027) |
| Contributor | Open Accountants Community |
| Validated by | Pending -- requires sign-off by an Accredited Tax Adviser (Singapore) |
| Skill version | 2.2 |

### Resident rates from YA 2024

These rates apply to YA 2026 and YA 2027. [IRAS resident income tax rates](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-residency-and-tax-rates/individual-income-tax-rates)

| Chargeable Income (SGD) | Rate | Gross Tax Payable (Cumulative) |
| --- | --- | --- |
| First 20,000 | 0% | 0 |
| Next 10,000 (20,001--30,000) | 2% | 200 |
| Next 10,000 (30,001--40,000) | 3.5% | 550 |
| Next 40,000 (40,001--80,000) | 7% | 3,350 |
| Next 40,000 (80,001--120,000) | 11.5% | 7,950 |
| Next 40,000 (120,001--160,000) | 15% | 13,950 |
| Next 40,000 (160,001--200,000) | 18% | 21,150 |
| Next 40,000 (200,001--240,000) | 19% | 28,750 |
| Next 40,000 (240,001--280,000) | 19.5% | 36,550 |
| Next 40,000 (280,001--320,000) | 20% | 44,550 |
| Next 180,000 (320,001--500,000) | 22% | 84,150 |
| Next 500,000 (500,001--1,000,000) | 23% | 199,150 |
| Above 1,000,000 | 24% | -- |

### Key Thresholds [T1]

**Key Thresholds [T1]**

| Item | Amount (SGD) |
| --- | --- |
| Personal relief cap | 80,000 per YA from YA 2018. [IRAS personal reliefs](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs) |
| GST registration threshold | Taxable turnover over 1,000,000 for the calendar year or reasonably expected to exceed 1,000,000 over the next 12 months. Check exceptions and the effective registration date separately. [IRAS GST registration](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/do-i-need-to-register-for-gst) |
| Section 19A(10A) low-value asset cap | 30,000 per YA in total. Each qualifying asset may cost up to 5,000. [IRAS capital allowances](https://www.iras.gov.sg/taxes/corporate-income-tax/income-deductions-for-companies/claiming-allowances/capital-allowances) |
| Ordinary filing tests | Follow an IRAS notice requiring filing. Check the assigned form or service. For resident individuals IRAS includes preceding-year total income over SGD 22,000 or net trade income over SGD 6,000 in its filing tests. [IRAS self-employed filing responsibilities](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/tax-obligations-of-self-employed-persons/filing-responsibilities-of-self-employed-persons-%28including-individual-partners%29) |
| CPF MediSave (self-employed) | Check contribution liability and the work-year table against age and relevant net trade income. [CPF Board MediSave rates](https://www.cpf.gov.sg/service/article/how-do-i-derive-my-medisave-contributions-amount-as-a-self-employed-person) |

Confirm residence for the actual YA before using the resident rate table. Where IRAS may recognise a multi-year stay or employment concession, establish its conditions and scope first. The 2-calendar-year employment concession excludes company directors, public entertainers and professionals. [IRAS individual tax residence](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-residency-and-tax-rates/working-out-my-tax-residency)

### Conservative Defaults [T1]

**Conservative Defaults [T1]**

| Ambiguity | Default |
| --- | --- |
| Tax residence unknown | STOP -- do not compute |
| GST status unknown | Hold the net trade amount and establish whether GST was collected |
| Vehicle type unknown | Hold capital allowances and running costs until the type and qualifying use are confirmed |
| Business vs capital expenditure unclear | Hold the deduction pending the expenditure records and applicable rule |
| Home office apportionment unknown | 0% deduction until confirmed |
| Personal relief amounts unknown | Apply only confirmed reliefs |

## Section 2 -- Required Inputs and Refusal Catalogue

### Required Inputs

**Minimum intake:** Records for the actual basis period, confirmation of tax residence and confirmation of GST registration. Use bank statements to reconcile the ledger and obtain missing invoices or evidence before filing.

**Recommended:** All client invoices, CPF contribution statements (for MediSave), SRS contribution statements, life insurance and other receipts for applicable reliefs.

**Ideal:** Capital asset register, prior year NOA (Notice of Assessment), Form IR8A (if also employed), GST returns (if GST-registered).

### Refusal Catalogue

- **R-SG-1 -- Non-residents.** Refer non-resident trade income for the applicable Singapore tax rules and rates. [IRAS tax rates by residence](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-residency-and-tax-rates/individual-income-tax-rates)
- **R-SG-2 -- Companies (Pte Ltd, Ltd)** — Use the separate company tax and return guidance.
- **R-SG-3 -- Partnerships** — Partnership income allocation determination is outside this skill scope. Escalate.
- **R-SG-4 -- Capital gains / property disposals** — Gains from property that are revenue in nature require specialist review. Escalate.
- **R-SG-5 -- GST computation** — GST registration, return filing, and input tax claims are outside this skill scope.

## Section 3 -- Transaction Pattern Library

Use these patterns to match bank entries to invoices, receipts and account records. Confirm what each entry represents before applying its tax treatment. Keep unresolved items pending and use the evidence rules in Section 5. [IRAS business expenses and source records](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

### 3.1 Income Patterns (Credits)

**3.1 Income Patterns (Credits)**

| Pattern | Tax Line | Treatment | Notes |
| --- | --- | --- | --- |
| FAST [client name] / FAST CREDIT | Trade income (Section 10(1)(a)) | Gross revenue | Local fast payment from business client |
| PayNow [sender name] / PAYNOW CREDIT | Trade income | Revenue | PayNow (linked to NRIC/UEN) -- electronic payment |
| GIRO CREDIT [client] | Trade income | Revenue | GIRO standing instruction payment from client |
| TT FROM [client] / TELEGRAPHIC TRANSFER | Possible trade receipt | Verify the invoice and source of income | Use the source and nature of the underlying payment. |
| STRIPE PAYOUT SG / STRIPE TRANSFER | Processor settlement | Reconcile separately to gross sales and fees | Check the payout report and any refunds or GST. |
| WISE TRANSFER IN / WISE CREDIT | Possible trade receipt or transfer | Trace to the invoice and account records | Identify the payment before classifying it. |
| PAYPAL SG TRANSFER / PAYPAL CREDIT | Processor settlement | Reconcile separately to gross sales and fees | Check the payout report and any refunds or GST. |
| SHOPEE PAY SETTLEMENT / SHOPEE PAYOUT | Marketplace settlement | Verify gross sales and deductions | Check the seller statement. |
| CAROUSELL PAYOUT / CAROUSELL SETTLEMENT | Marketplace settlement | Verify gross sales and deductions | Check the seller statement. |
| GRAB FOR BUSINESS / GRABPAY SETTLEMENT | Processor settlement | Verify gross sales and deductions | Check the settlement statement and any platform income records. |
| CHEQUE DEPOSIT / CHQ DEP [ref] | Trade income | Revenue | Client cheque |
| SALARY CREDIT [employer] | Employment income | NOT trade income | Separate head; Form IR8A / Form B1 |
| INTEREST CREDIT / INT EARNED [bank] | Interest income | NOT trade income | Bank interest -- may be exempt for individuals |
| DIVIDEND FROM [company] | Dividend income | NOT trade income | Singapore one-tier dividends are generally exempt |
| INCOME TAX REFUND / IRAS REFUND | EXCLUDE | Not income | Tax refund |
| LOAN DRAWDOWN / LOAN DISBURSEMENT | EXCLUDE | Not income | Loan proceeds |

### 3.2 Expense Patterns (Debits)

**3.2 Expense Patterns (Debits)**

| Pattern | Expense Category | Treatment | Notes |
| --- | --- | --- | --- |
| OFFICE RENT [landlord] / COMMERCIAL LEASE | Rent | Check eligible business rent | Confirm the lease, rental period and business use. |
| SERVICED OFFICE [WeWork/JustCo/The Work Project] | Rent | Check eligible business rent | Confirm the invoice and use of the workspace. |
| SP SERVICES / SP GROUP UTILITIES | Utilities | Check the documented eligible expense | Apply the mixed-use check in Section 6.1. |
| SINGTEL BROADBAND / STARHUB HOME / M1 FIBRE | Communications | Business portion deductible | Mixed use: apportion |
| SINGTEL MOBILE / STARHUB MOBILE / M1 MOBILE | Communications | Business portion deductible | Mixed use: apportion |
| GRAB [ride for business] / COMFORT TAXI | Travel | Deductible if business purpose | Keep receipts and log |
| SINGAPORE AIRLINES / SCOOT / JETSTAR | Travel | Deductible if business travel | Keep itinerary and business purpose |
| MRT / SBS TRANSIT / EZ-LINK | Travel | Deductible if business | Commuting to/from home is NOT deductible |
| GOOGLE ADS / META / LINKEDIN | Advertising | Fully deductible |  |
| AMAZON.SG [supplies] / CHALLENGER [office] | Office supplies | Fully deductible | Business purchases |
| ADOBE / MICROSOFT 365 / NOTION / SLACK | Software | Fully deductible (subscription) | Subscriptions expense in year; owned software may be capital |
| CPFB [CPF BOARD] MEDISAVE | CPF (personal relief) | Match the payment to its CPF contribution type | Calculate eligible relief under Section 5.4. |
| AIA / PRUDENTIAL / GREAT EASTERN / NTUC INCOME | Insurance | Check the policy and its purpose | Consider personal life insurance relief separately. |
| IRAS INCOME TAX / IRAS NOA | EXCLUDE | Tax payment | Not deductible |
| IRAS GST PAYMENT | GST settlement | Reconcile to the GST ledger | Check the accounting and the underlying transaction for income tax. |
| BANK CHARGES / ADMIN FEE [DBS/OCBC/UOB] | Bank charges | Fully deductible | Business account only |
| STRIPE FEE / PAYPAL FEE / WISE FEE | Transaction fees | Fully deductible | Payment processing costs |
| HIRE PURCHASE / VEHICLE LOAN [bank] | Capital repayment | NOT deductible | Principal repayment; interest portion may be deductible |
| PERSONAL WITHDRAWAL / OWN TRANSFER | EXCLUDE | Drawings | Not business expense |

### 3.3 Capital Allowance Qualifying Assets

**3.3 Capital Allowance Qualifying Assets**

| Asset Purchased | Section 19A Option | Notes |
| --- | --- | --- |
| Business computer or laptop | Section 19A(2) one-year write-off if eligible | Check the actual asset and business use. Apply section 19A(10A) only if using the separate low-value route. |
| Office phone, tablet, furniture or camera | Test the available allowances for qualifying plant and machinery | Check cost, business use, prescribed equipment and the working life. The low-value route is available at SGD 5,000 or less per qualifying asset, subject to the annual cap. |
| Ordinary private car | No capital allowances | Disallow ordinary private-car running costs, including business trips. Check the separate rules for private-hire driving and cars used exclusively for business outside Singapore. [IRAS business expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions) |
| Commercial van or lorry | Check section 19 or 19A | Confirm qualifying acquisition and business use. [IRAS capital allowances](https://www.iras.gov.sg/taxes/corporate-income-tax/income-deductions-for-companies/claiming-allowances/capital-allowances) |

## Section 4 -- Worked Examples

### Example 1 -- PayNow Business Receipt

**Input line (DBS Bank statement):**
`15 Mar 2025 | PayNow Credit ALPHA DESIGN PTE LTD | +8,500.00 | Balance 24,310.50`

**Reasoning:**
The invoice confirms payment for design services. If the supplier is GST-registered and the invoice shows SGD 8,500 inclusive of 9% GST for a standard-rated supply, the trade receipt is SGD 7,798.17 plus SGD 701.83 GST. If no GST is due on the supply and the whole payment is consideration for the service, the trade receipt is SGD 8,500. Confirm the invoice, transaction type and effective registration before choosing the treatment. [IRAS GST billing guidance](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/basics-of-gst/invoicing-price-display-and-record-keeping/invoicing-customers)

**Classification:** SGD 8,500 trade income for the verified no-GST case. SGD 7,798.17 for the verified GST-inclusive case.

### Example 2 -- Stripe Payout (Net of Stripe Fees)

**Input line (OCBC Bank statement):**
`22 Apr 2025 | STRIPE PAYOUT SG | +4,850.00 | Available Balance 31,200.00`

**Reasoning:**
The seller is unregistered for GST and is below both compulsory registration tests, so no GST is due on these sales. The invoices and payout report show SGD 5,000 of sales and SGD 150 of processing fees, including any irrecoverable GST. The payout is SGD 4,850. Record SGD 5,000 as gross trade income and SGD 150 as the expense when using actual allowable expenses. [IRAS GST registration](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-registration-deregistration/do-i-need-to-register-for-gst) · [IRAS self-employed expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

**Classification:** Gross trade income SGD 5,000. Processing fees SGD 150 under the actual-expense method.

### Example 3 -- CPF MediSave Payment

**Input line (UOB Bank statement):**
`01 May 2025 | CPFB MEDISAVE CONTRIBUTION | -3,600.00 | Balance 15,400.00`

**Reasoning:**
The CPF statement confirms a compulsory MediSave payment made in 2025. Include the SGD 3,600 paid when calculating YA 2026 personal relief, subject to the overall SGD 80,000 cap. Calculate contributions payable for each work year separately. [IRAS CPF relief for self-employed](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-%28cpf%29-relief-for-self-employed-employee-who-is-also-self-employed)

**Classification:** EXCLUDE from trade expenses. Record as CPF contribution relief (personal relief).

### Example 4 -- WeWork Office Subscription

**Input line (DBS Bank statement):**
`01 Jun 2025 | WEWORK SINGAPORE PTE LTD | -1,200.00 | Balance 28,750.00`

**Reasoning:**
The rental agreement and invoice show that the SGD 1,200 pays for one month of workspace used wholly for the trade. Deduct it under the actual-expense method, subject to section 14(1). [IRAS allowable rental expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

**Classification:** SGD 1,200 workspace rent under the actual-expense method.

### Example 5 -- Laptop Purchase

**Input line (OCBC Bank statement):**
`15 Jul 2025 | APPLE SINGAPORE PTE LTD | -2,899.00 | Balance 19,200.00`

**Reasoning:**
The invoice and asset register confirm a qualifying laptop costing SGD 2,899 and used in the business. If using section 19A(10A), verify the unused balance of the SGD 30,000 YA cap before claiming the cost in one year. Each qualifying asset may cost up to SGD 5,000. [IRAS capital allowances](https://www.iras.gov.sg/taxes/corporate-income-tax/income-deductions-for-companies/claiming-allowances/capital-allowances)

**Classification:** SGD 2,899 capital allowance if the section 19A(10A) conditions and remaining cap support that amount.

### Example 6 -- Private Car Expense

**Input line (UOB Bank statement):**
`10 Aug 2025 | SHELL SELECT QUEENSTOWN | -120.00 | Balance 22,100.00`

**Reasoning:**
The SGD 120 pays for petrol for an ordinary private car. Running costs for such a car are disallowed even if it is used on business trips. [IRAS business expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

**Classification:** Motor vehicle expense, no deduction for the ordinary private car in this example.

## Section 5 -- Tier 1 Rules (When Data Is Clear)

### 5.1 Trade Income Computation

- Take allowable revenue expenses from gross trade revenue. Apply capital allowances and any qualifying balancing allowance or charge separately. Include other statutory income where applicable and then deduct approved donations to get assessable income. Apply personal reliefs subject to the SGD 80,000 cap, then use the resident rate table and any applicable rebate. [IRAS self-employed expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions) · [IRAS donation calculation](https://www.iras.gov.sg/taxes/other-taxes/charities/donations-tax-deductions)
- Confirm that IRAS has published a general personal income tax rebate for the applicable YA before applying one. The published rebates on this page apply to YA 2024 and YA 2025. [IRAS personal income tax rebate](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/personal-income-tax-rebate)

### 5.2 Capital Allowances

**Capital Allowances methods**  _(ITA Sections 19, 19A, 19A(10A))_

| Method | Details |
| --- | --- |
| Section 19 | Compute any initial allowance and annual allowance over the qualifying working life. |
| Section 19A(2) | One-year write-off for computers and prescribed automation equipment where eligible. |
| Section 19A(1) | One third of qualifying cost in each of 3 claim years. |
| Section 19A(10A) | One-year write-off for qualifying assets costing no more than SGD 5,000 each, capped at SGD 30,000 in total per YA. |

Check eligibility, any deferral, the residual value on disposal and treatment of the purchase price before selecting the method. Ordinary private cars used in Singapore fall outside the capital allowance claim. [Income Tax Act 1947, section 19A](https://sso.agc.gov.sg/Act/ITA1947?ProvIds=pr19A-) · [IRAS capital allowances](https://www.iras.gov.sg/taxes/corporate-income-tax/income-deductions-for-companies/claiming-allowances/capital-allowances)

### 5.3 Allowable Business Expenses

- **Test for deductibility.** Check business premises rent, indemnity insurance, business accounting fees, supplies, software subscriptions, marketing, bank charges, travel and entertainment against their business purpose and the underlying records. Section 14 governs revenue deductions and section 15 limits them. [IRAS allowable business expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)
- **NOT deductible items** — NOT deductible (Section 15): domestic/private expenses, capital expenditure (unless through CA), income tax itself, fines/penalties, drawings.  _(ITA Section 15)_

From YA 2027, a self-employed individual can use the broad-based 20% fixed expense deduction ratio where allowable business expenses were incurred and annual gross income per nature of business is SGD 50,000 or less. Exclude partnership income and income subject to an industry-specific ratio. Aggregate businesses with the same nature and use one expense method for that group. IRAS applies the ratio automatically when a qualifying individual e-files, with an option to claim actual allowable expenses. [IRAS fixed expense deduction ratio](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions/fixed-expense-deduction-ratio-for-self-employed-persons-and-platform-workers) · [Finance (Income Taxes) Act 2026, section 13](https://sso.agc.gov.sg/Acts-Supp/23-2026/Published/20261104?DocDate=20261104)

For YA 2027, suppose 2 qualifying businesses reported under the same nature earn SGD 28,000 and SGD 22,000, with allowable expenses incurred. Their combined gross income is exactly SGD 50,000 and the 20% ratio yields SGD 10,000 in deemed expenses. At SGD 50,001 of combined income for that nature, use actual allowable expenses. [IRAS eligibility and same-nature examples](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions/fixed-expense-deduction-ratio-for-self-employed-persons-and-platform-workers)

```oa-check
name: Singapore YA 2027 gross income at the broad-based FEDR boundary
inputs:
  trade_one: 28000
  trade_two: 22000
steps:
  - combined: trade_one + trade_two
  - deemed_expenses: combined * 0.20
expected:
  combined: 50000
  deemed_expenses: 10000
```

### 5.4 Personal Reliefs

**Personal Reliefs**  _(ITA Sections 36--40; cap SGD 80,000 per YA)_

| Relief | Amount (SGD) |
| --- | --- |
| Earned income relief | Lower of taxable earned income and the cap of 1,000 below age 55, 6,000 at ages 55 to 59 or 8,000 from age 60. Use age on 31 December of the preceding year and check disability rules separately. [IRAS Earned Income Relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/earned-income-relief) |
| CPF relief (self-employed) | From YA 2026, the compulsory MediSave amount actually paid in the preceding year qualifies in full under the CPF relief rule, subject to the overall personal relief cap. Check separate limits for voluntary contributions. [IRAS CPF relief for self-employed](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-%28cpf%29-relief-for-self-employed-employee-who-is-also-self-employed) |
| CPF cash top-up | Up to SGD 8,000 for own qualifying top-ups and SGD 8,000 for qualifying family top-ups. Apply the account and recipient conditions. Exclude top-ups attracting the Matched Retirement Savings Scheme grant from YA 2026 or the Matched MediSave Scheme grant from YA 2027. [IRAS CPF cash top-up relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/central-provident-fund-%28cpf%29-cash-top-up-relief) |
| SRS relief | Check eligible contributions actually paid in the preceding year. The ordinary annual contribution limits are 15,300 for citizens and permanent residents and 35,700 for foreigners. Check a status change with the SRS operator. [IRAS SRS contributions](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/special-tax-schemes/srs-contributions) |
| Spouse relief | Up to 2,000 for ordinary relief. From YA 2025, ordinary relief uses preceding-year spouse income of no more than 8,000. Check the separate disability and maintenance rules. [IRAS Spouse Relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/spouse-relief-spouse-relief-%28disability%29) |
| Qualifying Child Relief and Child Relief (Disability) | Up to 4,000 or 7,500 per qualifying child respectively. Verify eligibility and any shared claim. [IRAS family reliefs](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-savings-for-married-couples-and-families) |
| Parent relief | Up to 2 qualifying dependants. Ordinary relief is 9,000 when living together or 5,500 otherwise. Disability relief is 14,000 or 10,000 respectively. Apply the support, residence, income and sharing rules. [IRAS Parent Relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/parent-relief-parent-relief-%28disability%29) |
| Life insurance | Verify taxpayer and policy eligibility and calculate the amount after applying the relevant CPF conditions. [IRAS Life Insurance Relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/life-insurance-relief) |
| Course fees | Relief ended after YA 2025. [IRAS Course Fees Relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/course-fees-relief) |

For YA 2027, deduct 250% of a qualifying 2026 donation to an approved Institution of a Public Character or the Singapore Government from total statutory income before calculating assessable income. Check the amount in the IRAS assessment. The personal relief cap applies in the next step. [IRAS donations and tax deductions](https://www.iras.gov.sg/taxes/other-taxes/charities/donations-tax-deductions)

### 5.5 Filing Deadlines

**Filing Deadlines**

| Item | Deadline |
| --- | --- |
| Ordinary YA 2027 individual return | 18 April 2027. Check IRAS instructions for the assessment year, notice and any alternate filing channel. [IRAS 2027 calendar](https://www.iras.gov.sg/due-dates?dueYear=2027) |
| Tax payment | Generally within 1 month of the notice of assessment, including an estimated notice. An approved instalment plan follows its payment terms. [IRAS payments and penalties](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/receive-tax-bill-pay-tax-check-refunds/late-payment-or-non-payment-of-individual-income-tax) |

For e-filing, enter sole-trade income in the trade section of the service assigned by IRAS. In paper Form B, use section 2. In paper Form B1, enter total self-employment income in Section A, item 3, and give the trade details in Appendix 1, item 1. Prepare the 2-line statement for gross revenue of SGD 200,000 or less and the 4-line statement above that amount. For annual business revenue of SGD 500,000 or more, attach the certified accounts signed by the self-employed individual when e-filing. Retain complete business records for at least 5 years. [IRAS filing responsibilities and records](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/tax-obligations-of-self-employed-persons/filing-responsibilities-of-self-employed-persons-%28including-individual-partners%29)

### 5.6 Penalties

**Penalties**

| Issue | Treatment |
| --- | --- |
| Late or missing return | IRAS may issue an estimated assessment, offer composition or take court action. Pay an estimated assessment by its due date and submit the overdue return and documents promptly. [IRAS late filing](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/understanding-my-income-tax-filing/late-filing-or-non-filing-of-individual-income-tax-returns-form-b1-b-p-m/) |
| Late payment | IRAS applies an initial 5% penalty to overdue tax. Check the payment notice, approved instalment plan and further penalty periods. [IRAS late payment](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/receive-tax-bill-pay-tax-check-refunds/late-payment-or-non-payment-of-individual-income-tax) |

## Section 6 -- Tier 2 Catalogue (Reviewer Judgement Required)

### 6.1 Home Office Deduction

For work from home, identify documented costs incurred to earn trade income and keep household and private costs separate. Hold any mixed rent or utility claim until the allowable business share and supporting basis are established. [IRAS self-employed business expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

### 6.2 Private Car Business Use

Ordinary private-car running costs are disallowed even for business use. Confirm vehicle type before classifying running costs. Check the standalone rules for private-hire drivers, commercial vehicles and travel by purchased transport. [IRAS business expenses](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

### 6.3 Capital vs Revenue Expenditure

Test capital items separately for capital allowances or a specific deduction. Apply section 14N to qualifying renovation and refurbishment. Confirm the YA, premises, scope of the works, three-year claim period and any available one-year option before using it. [IRAS self-employed section 14N guidance](https://www.iras.gov.sg/taxes/individual-income-tax/self-employed-and-partnerships/business-expenses-and-deductions)

### 6.4 CPF MediSave Contributions

Use the CPF Board's notice or calculator for the relevant work year. The 2026 tables use age on 1 January and relevant net trade income. Exclude platform earnings that operators have declared to CPF Board from the self-employed work-year basis from 2025. Reconcile contributions actually paid before claiming income tax relief. [CPF Board MediSave rules](https://www.cpf.gov.sg/service/article/how-do-i-derive-my-medisave-contributions-amount-as-a-self-employed-person)

### 6.5 Working Mother's Child Relief (WMCR)

Apply IRAS's conditions for the working mother and qualifying Singaporean child. From YA 2025, the fixed amounts for qualifying children born or adopted on or after 1 January 2024 are SGD 8,000 for the first child, SGD 10,000 for the second and SGD 12,000 from the third child. For earlier birth or adoption dates, check the 15%, 20% and 25% earned-income rates and the citizenship-date rules. The combined limit for Qualifying Child Relief or Child Relief (Disability) and WMCR is SGD 50,000 for each child. [IRAS Working Mother's Child Relief](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/tax-reliefs-rebates-and-deductions/tax-reliefs/working-mother%27s-child-relief-%28wmcr%29)

## Section 7 -- Excel Working Paper Template

```
SINGAPORE INCOME TAX WORKING PAPER
Taxpayer: _______________  NRIC/FIN: ___________
Year of Assessment: YA 2027     Trade basis period: ___________
GST registered: Yes / No [circle one]

A. GROSS TRADE REVENUE
  A1. Total receipts from clients             ___________
  A2. Less: GST collected (if GST-registered) ___________
  A3. Net trade revenue                       ___________

B. ALLOWABLE BUSINESS EXPENSES
  Expense method for this nature: actual expenses / eligible FEDR
  B1. Rent / co-working space                 ___________
  B2. Utilities (business %)                  ___________
  B3. Communications (business %)             ___________
  B4. Travel (business)                       ___________
  B5. Advertising / marketing                 ___________
  B6. Professional fees (accounting, legal)   ___________
  B7. Software / subscriptions                ___________
  B8. Office supplies                         ___________
  B9. Business entertainment                  ___________
  B10. Bank / transaction fees                ___________
  B11. Other allowable expenses               ___________
  B12. Allowable expenses by chosen method    ___________

C. CAPITAL ALLOWANCES
  C1. Section 19A(10A) low-value assets       ___________
  C2. Section 19A one-year / three-year       ___________
  C3. Section 19 standard annual allowance    ___________
  C4. Total capital allowances                ___________

D. STATUTORY INCOME
  D1. Trade income before balancing
      adjustments (A3 - B12 - C4)            ___________
  D2. Balancing charges less allowances        ___________
  D3. Other statutory income                  ___________
  D4. Total statutory income (D1 + D2 + D3)   ___________

E. APPROVED DONATIONS (x 250%)               ___________

F. ASSESSABLE INCOME (D4 - E)                 ___________

G. PERSONAL RELIEFS
  G1. Earned income relief                    ___________
  G2. CPF MediSave contribution               ___________
  G3. SRS contribution                        ___________
  G4. Spouse relief                           ___________
  G5. Child reliefs (QCR / WMCR)             ___________
  G6. Parent relief                           ___________
  G7. Other reliefs                           ___________
  G8. Total reliefs (cap: SGD 80,000)         ___________

H. CHARGEABLE INCOME (F - G8)                 ___________

I. GROSS TAX (apply rate table)               ___________

J. LESS: TAX REBATES                          ___________

K. NET TAX PAYABLE (I - J)                    ___________

REVIEWER FLAGS:
  [ ] Verified the applicable residence conditions?
  [ ] GST status confirmed?
  [ ] Capital vs revenue expenditure reviewed?
  [ ] Check whether vehicle running costs and capital allowances qualify.
  [ ] Personal relief cap SGD 80,000 checked?
  [ ] Deducted approved donations from statutory income to calculate assessable income?
```

## Section 8 -- Bank Statement Reading Guide

### Singapore Bank Statement Formats

**Singapore Bank Statement Formats**

| Bank | Format | Key Fields |
| --- | --- | --- |
| DBS / POSB | CSV / PDF | Date, Reference, Debit, Credit, Balance |
| OCBC | CSV | Transaction Date, Description, Withdrawals (SGD), Deposits (SGD), Balance (SGD) |
| UOB | CSV / PDF | Trans. Date, Description, Debit, Credit, Available Balance |
| Standard Chartered SG | CSV | Date, Description, Debit, Credit, Running Balance |
| Citibank SG | CSV | Date, Description, Debit Amount, Credit Amount |
| Wise SG | CSV | Date, Description, Amount, Currency, Running Balance |

### Key Singapore Banking Narrations

**Key Singapore Banking Narrations**

| Narration | Meaning | Classification Hint |
| --- | --- | --- |
| FAST / FAST CREDIT [name] | Funds transfer via FAST | Potential income from client |
| PayNow Credit [name/UEN] | PayNow receipt | Match to a sale, transfer or other documented event |
| GIRO Credit / GIRO Debit | Standing instruction | Regular income or recurring expense |
| IBG / INTERBANK GIRO | Interbank GIRO | Income or expense transfer |
| TT FROM [bank/name] | Telegraphic transfer in | Obtain the remittance evidence and identify its source |
| PAYNOW QR | PayNow QR code payment | Match to the invoice or other source record |
| ATM WITHDRAWAL | Cash withdrawal | Personal -- investigate |
| INTEREST CREDIT | Bank interest | Other income (may be exempt) |
| IRAS GIRO | IRAS tax payment | Tax payment -- exclude |
| CPFB | CPF Board payment | Confirm the contribution type and amount paid before applying relief |

## Section 9 -- Onboarding Fallback

If the client provides a bank statement but cannot answer onboarding questions immediately:

1. Classify all FAST/PayNow/GIRO credits from non-personal sources as potential trade income
2. Match CPF Board payments to the contribution statement before determining personal relief.
3. Hold GST treatment, mixed expenses and asset claims until the registrations, use and purchase records are established.
4. Flag possible capital purchases at any amount and verify asset eligibility before choosing a method.
5. Mark the unverified totals as pending in the workpaper.

Present these questions:

```
ONBOARDING QUESTIONS -- SINGAPORE INCOME TAX
1. Are you a Singapore citizen, PR, or foreigner (and if foreigner, how many days in Singapore)?
2. Are you GST-registered?
3. Which form or service has IRAS assigned, and were you both employed and self-employed?
4. What is your main business / profession?
5. Do you have an office outside your home, or do you work from home?
6. Do you use a vehicle for work? If so, is it a private car (S-plate) or commercial vehicle?
7. CPF: what MediSave contributions did you make this year?
8. SRS: did you make Supplementary Retirement Scheme contributions?
9. Do you have qualifying children or dependent parents?
10. Any approved donations to IPCs this year?
```

## Section 10 -- Reference Material

### Key Legislation

**Key Legislation**

| Topic | Section |
| --- | --- |
| Trade income | ITA Section 10(1)(a) |
| Allowable expenses | ITA Section 14 |
| Prohibited deductions | ITA Section 15 |
| Capital allowances (standard) | ITA Section 19 |
| Capital allowances (accelerated) | ITA Section 19A |
| Low-value asset write-off | ITA Section 19A(10A) |
| Renovation/refurbishment | ITA Section 14N |
| Personal reliefs | ITA Sections 36--40 |
| Record keeping | ITA Section 67 |

### Known Gaps / Out of Scope

- Non-resident income tax
- GST computation and returns
- Corporate income tax (Pte Ltd, etc.)
- Partnership income allocation
- Property gains / capital gains
- The last Not Ordinarily Resident status expired in YA 2024. [IRAS scheme history](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/special-tax-schemes/not-ordinarily-resident-%28nor%29-scheme)

### Changelog

**Changelog**

| Version | Date | Change |
| --- | --- | --- |
| 2.2 | December 2026 | Updated YA 2027 filing, expense methods, capital allowances and personal reliefs. |
| 2.1 | November 2026 | WMCR: fixed-amount relief for children born or adopted on or after 1 January 2024 (YA 2025 onwards) |
| 2.0 | April 2026 | Full rewrite to v2.0 structure; Singapore bank formats; local platform patterns (PayNow, Stripe SG, Shopee); worked examples |
| 1.0 | 2025 | Initial version |

### Self-Check

- [ ] Confirmed the actual basis period for YA 2027?
- [ ] GST excluded from trade income for GST-registered taxpayers?
- [ ] Personal relief cap SGD 80,000 applied?
- [ ] Deducted approved donations from statutory income before calculating personal reliefs?
- [ ] Excluded ordinary private-car running costs and capital allowances.
- [ ] Verified the section 19 or 19A method, asset eligibility and annual cap?

## PROHIBITIONS

- Confirm the applicable conditions for residence before using resident rates.
- NEVER include GST collected on sales as trade income for GST-registered taxpayers
- Check the type and use of a vehicle before applying any allowance.
- NEVER allow income tax itself as a deductible expense
- NEVER allow personal or domestic expenses as business deductions
- NEVER allow personal reliefs to exceed SGD 80,000 (note: approved donations are NOT subject to this cap)
- Confirm the Year of Assessment and each trade's basis period separately.
- NEVER present tax calculations as definitive -- always label as estimated and direct client to their Accredited Tax Adviser for confirmation

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as an Accredited Tax Adviser, Chartered Accountant, or equivalent licensed practitioner in Singapore) before filing or acting upon.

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
