---
name: in-return-assembly
description: "Assemble the reviewer package for FY 2025-26 Indian sole proprietors using validated GST, individual income tax, advance tax and TDS results. Reconcile credits, payments and filing actions for the confirmed period and scope."
version: 0.3
jurisdiction: IN
category: orchestrator
tax_year: 2025
last_updated: 2026-12-04
reviewed_by: Mayur Deokar
review_status: pending_review
tier: 1
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# IN Return Assembly

**Assembly preconditions.** Confirm the requested period, preparation scope and consent. Honour each producer’s evidence requirements, refusal triggers and required outputs. If a dependency, refusal definition or required input is unavailable, identify it and hold the affected result. Keep a reason and supporting evidence for each inapplicable component.

## India Return Assembly Skill v0.3

**Historical practitioner review.** The record below describes the earlier version. Its section references and sign-off apply to that version. These amendments await review.

> **Accountant-reviewed.** Rates and thresholds reviewed against the cited authorities by **Mayur Deokar** on 2026-06-06; the sign-off is recorded in the frontmatter (`reviewed_by`) and on the roster in `PARTNERS.md`. The figures the review covered — both regimes' slabs, the surcharge tiers and cess, the standard deductions, the s 87A rebate, the s 44AD and s 44ADA presumptive limits and the ITR deadlines — are those of the content guides this capstone consumes: `in-income-tax` states them with their sources, and this file repeats only what its own checks apply (the s 87A threshold and the surcharge tiers in Section 6, the ITR deadlines in the client action list). The separate "Verified rates & thresholds" list that restated them here was removed on 2026-09-29. Items the review flagged for clarification are excluded from that sign-off and remain marked in the text.

## Work from the confirmed intake

Reuse confirmed facts. Reopen an answer if evidence changes, conflicts or belongs to another period. Treat nulls, illustrative values and flags from `in-freelance-intake` as unresolved unless a supported exclusion explains them. Never turn a missing payment into zero or infer a tax election from a template. Group questions about the outstanding facts.

Read `open_flags` before using a blank or null. For mixed rates keep each base, rate and amount in `client_breakdown`. Reconcile the total to the supporting schedule. If a producer requires a single rate or cannot accept a missing value, hold that result until it can use the evidence. Keep elections, TCS and self-assessment allocation evidence with the computation.

Prepare all supported outputs in section 4. Keep each source, effective period and calculation with its working paper and cite the authority in the review brief. Use redacted references throughout. The taxpayer or authorised practitioner retains personal identifiers, credentials, payment information and portal access.

Stop dependent calculations on a refusal, failed check or missing evidence. Explain the reason, the output affected and what would clear it. After correction, rerun every affected check. Save partial work with its limits and withhold the complete package until all required outputs pass. Obtain practitioner sign-off before filing.

## What this file is

Reconcile the applicable Indian producer results in one working paper. Give the practitioner a review brief and the taxpayer a matching action list. The authorised person handles filing, verification and payments.

## Section 1 -- Scope

Prepare the FY 2025-26 review package for an individual who is resident and ordinarily resident in India, meets the full-year scope of the producers and works independently or as a sole proprietor. Confirm other income, residence history and legal structure before accepting the case. Apply the exclusions in section 9. Route a case outside these conditions to a practitioner.

Cover the applicable GST returns and reconciliation, ITR-3 or ITR-4, advance tax, credit evidence and settlement. Record why a component falls outside scope. A required component with missing evidence blocks the complete package.

## Period and filing sources

- **Period and form.** For income in FY 2025-26 use AY 2026-27 and the Income-tax Act, 1961. Verify the ITR-3 or optional ITR-4 criteria separately from the income method, including the latter form's income ceiling and exclusions. Income from 1 April 2026 belongs to the new tax year under the 2025 Act. Hold complete assembly for that year pending verified forms and producer outputs. [Income Tax Department return transition](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns) · [Business and profession return guidance for AY 2026-27](https://www.incometax.gov.in/iec/foportal/help/individual-business-profession).
- **ITR-3 accounts for AY 2026-27.** Establish the section 44AA books requirement and the records actually kept. With regular books, obtain the applicable trading, profit and loss, proprietor and balance sheet accounts. Reconcile Part A-BS at 31 March 2026 to the books, profit and loss account, capital movements and asset schedules. Check audit separately and reconcile any required audited figures. Hold the complete package if required particulars are missing. [Notified ITR-3, Part A-BS](https://www.incometaxindia.gov.in/documents/d/guest/notification-no-47-2026-pdf#page=5) and [Department validation, category D rule 9, applying section 139(9), Explanation (d), with section 44AA](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-06/CBDT_e-filing_ITR-3_Validation%20Rules_V1.0_AY%2026-27.pdf#page=65).
- **ITR-3 without regular books.** Where this route applies for AY 2026-27, obtain the applicable profit and loss figures and their basis. Complete Part A-BS item 6 with total debtors, creditors, stock in trade and cash at 31 March 2026. A failure to keep required books needs separate review. For a positive sum of the section 44AD, 44ADA and 44AE entries at Schedule BP item 35(i)–(iii), rule 283 requires the appropriate regular books or no accounts particulars. Check the actual route even for presumptive income. [Part A-BS item 6](https://www.incometaxindia.gov.in/documents/d/guest/notification-no-47-2026-pdf#page=7), [profit and loss particulars](https://www.incometaxindia.gov.in/documents/d/guest/notification-no-47-2026-pdf#page=12) and [validation rule 283](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-06/CBDT_e-filing_ITR-3_Validation%20Rules_V1.0_AY%2026-27.pdf#page=19).
- **Ordinary and belated returns.** For AY 2026-27, the statutory date for an ordinary business or professional individual outside section 92E whose accounts require no audit under any law is 31 August 2026. Apply any valid extension. If the filing date has passed, check section 139(4). An eligible belated return is due by 31 December 2026 or before assessment completes, whichever is earlier. Check late fees, interest and any lost elections. [Section 139 amendment](https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=31) · [Department return guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns).
- **Audit cases.** For AY 2026-27, check section 44AB, any other audit requirement and the report form. For item 2 of the table under Explanation 2 to section 139(1), CBDT extended the audit report date from 30 September to 21 October 2026 and the return date from 31 October to 21 November 2026. Confirm later orders and the actual filing route. Refer section 92E cases for separate reporting and deadline checks. [Income-tax Act, 1961, section 44AB](https://www.incometaxindia.gov.in/documents/20117/11892059/Section%2B-%2B44AB_en_8cf1cc.pdf/2d0c4085-9682-5576-ee00-23985588b899?t=1765997029192&version=1.0) · [Filing classes](https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=30) · [CBDT extension announcement](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2316050&lang=1&reg=3).
- **Revised return.** For AY 2026-27, if a taxpayer discovers an omission or error in a return furnished under section 139(1) or (4), check revision under section 139(5) by 31 March 2027 or before assessment completes, whichever is earlier. Retain the original acknowledgement, corrected figures and reason. The revision window requires a prior qualifying return. [Amended section 139(5)](https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=31).
- **Revision fee hold.** For AY 2026-27, the Department’s published ITR-3 and ITR-4 validation rules apply a section 234-I fee to a section 139(5) revision after 31 December 2026. They specify INR 1,000 for total income up to INR 5 lakh and INR 5,000 above it. The enacted section counts its 9 and 12 months from the end of the relevant assessment year. That wording conflicts with the validation dates and the revision window. Check any correction, the applicable utility and the practitioner’s conclusion. Hold the affected fee, settlement and payment instruction until resolved. [Finance Act 2026, insertion of section 234-I](https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=34) · [ITR-3 checks 990–991](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-06/CBDT_e-filing_ITR-3_Validation%20Rules_V1.0_AY%2026-27.pdf#page=59) · [ITR-4 validation](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/CBDT_e-Filing_ITR%204_Validation%20Rules_AY%202026-27.pdf#page=22).
- **Presumptive professional income.** For FY 2025-26, section 44ADA for a qualifying specified profession uses 50% of gross receipts or higher profit claimed, with its separate books and audit test for a lower actual claim and total income above the exemption amount. Any 5-assessment-year restriction needs the separate section 44AD(4) conditions. [Income-tax Act, 1961, section 44ADA](https://www.incometaxindia.gov.in/hi/w/section-44ada-8) · [Section 44AD(4)](https://wm.incometaxindia.gov.in/w/section-44ad-31).
- **Rebate, surcharge and cess.** For AY 2026-27 an eligible resident individual in the default regime with total income up to INR 12 lakh can claim up to INR 60,000 under section 87A, subject to tax computed at applicable section 115BAC rates. Check marginal relief, special-rate income, the actual surcharge cap and 4% cess with the producer. A salary standard deduction applies only to qualifying income and does not reduce sole-trade profit. [Finance Act, 2025, section 20](https://wmstatic-prd.incometaxindia.gov.in/web/guest/w/section-20-111) · [Department AY 2026-27 return and rate guidance](https://www.incometax.gov.in/iec/foportal/help/individual-business-profession).
- **Advance tax periods.** For FY 2025-26, where advance tax is due, section 211 ordinarily requires cumulative payments of at least 15%, 45%, 75% and 100% by 15 June, 15 September, 15 December 2025 and 15 March 2026 respectively. A taxpayer declaring under section 44AD(1) or 44ADA(1) pays the full amount by 15 March 2026. An advance payment by 31 March counts for the year. Check instalment interest separately. For Tax Year 2026-27, use section 408 of the 2025 Act for planning. The ordinary cumulative targets fall on the same days and months in that tax year. The single March instalment covers qualifying section 58(2) table item 1 or 3 declarations. [Section 211](https://www.incometaxindia.gov.in/hi/w/section-211-63) · [Income-tax Act, 2025, sections 403–408](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=511).
- **Verification date.** For AY 2026-27, ordinarily e-verify or submit ITR-V within 30 days of upload. For paper ITR-V use the date the processing centre receives it. Timely verification preserves the upload date. If a timely upload is verified late, check the later furnishing date, late consequences and any accepted relief. An unverified return is invalid. Retain the acknowledgement and final status. [Department ITR-V FAQ and Notification 2/2024 guidance](https://www.incometax.gov.in/iec/foportal/itr-v-faqs).
- **Credits.** For AY 2026-27, reconcile TDS and TCS by income period and entitlement using Form 26AS, supporting records and the actual return. Reconcile advance tax and self-assessment payments separately. Flag discrepancies with AIS for resolution. [Department AIS FAQ](https://www.incometax.gov.in/iec/foportal/ais-faq).
- **Short self-assessment payment.** For AY 2026-27, if the section 140A payment falls short of tax, interest and fees together, apply it first to fees, then to interest and finally to tax. Reconcile the actual allocation and any later interest before quoting the balance. [Section 140A(1), explanation](https://www.incometaxindia.gov.in/hi/w/section-140a-60).
- **Payment before filing.** For AY 2026-27 the taxpayer must pay the applicable self-assessment tax, interest and fees under section 140A(1) before furnishing the return. Retain proof and reconcile the allocation to the return. A part payment leaves the unpaid amount outstanding. Keep the filing on hold until any disputed fee and the amount due are resolved and the required payment is evidenced. [Section 140A(1) and its explanation](https://www.incometaxindia.gov.in/hi/w/section-140a-60).
- **GST reporting and reconciliation.** For FY 2025-26 use actual registration, period, return scheme and extension evidence under the GST rules. A qualifying export of services requires satisfaction of the IGST Act definition and zero-rating provisions. Document adjustments between GST and income-tax amounts before deciding if the reconciliation passes. [GST Portal GSTR-3B FAQ](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) · [Integrated GST Act, sections 2(6) and 16](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00043_201713_1517807328116&filename=a2017-13.pdf&type=actfile).

Keep the filing status, audit status, verification and payment as separate checks. A prepared return or an upload alone cannot close all four.

## Section 2 -- Execution order and dependency chain

- **Check the period of each input.** For FY 2025-26, record the supply period for GST, the deduction event and credit year for TDS, and the instalment and payment dates for advance tax. AY 2026-27 identifies this return. Tax Year 2026-27 covers later income. Hold any required result supported only by a later rate, form or interest calculation. [Income Tax Department return transition](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns).

The 4 December 2026 copies of `india-gst`, `in-tds-freelance` and `in-advance-tax` cover 2026-27 procedures. Check the scope of each earlier rule before relying on it. If the producer cannot substantiate the result for the requested period, record Needs Input, identify the missing evidence and hold the complete package.

Use the following order. Document the eligibility and period for each producer. Return to the draft computation after the credit and interest checks.

0. **india-gst step** Validate the applicable filing scheme, periods, outward supplies, input credit, paid GST and reverse charge. Produce a reconciliation from the returns and books, or an evidenced reason if this obligation is inapplicable.
0. **in-income-tax step** Use the confirmed gross receipts, reconcile them with the GST and books evidence, and validate the income method, return eligibility, documented actual expenses and capital schedules as applicable. Output the period-specific form decision and computation. Include the applicable financial particulars. For ITR-3 reconcile Part A-BS with the profit and loss, proprietor capital and depreciation schedules or complete the supported no accounts particulars.
0. **in-advance-tax step** Prepare the instalment schedule from the draft return, evidenced payments and supported credits. Check the applicable assessed tax, instalment triggers, exceptions and interest periods. Keep any amount that depends on unconfirmed credits open until reconciliation. The required outputs are the payment schedule, shortfall calculation and interest calculation.
0. **in-tds-freelance step** Reconcile Form 26AS, the underlying records, the draft return and the period of entitlement. Explain differences in both directions. Obtain the validated credit summary and mismatch schedule. Apply the final credits and repeat every affected computation under the reconciliation checks below.

- **Upstream failure handling** — If an upstream skill is missing, refused, returned Needs Input or failed validation, record its disposition and missing evidence. Hold every calculation, form line, payment instruction and filing total that depends on that result; do not substitute zero or an estimate. Independent supported preparation may continue, but withhold the complete filing package until its required upstream results and checks pass.

## Section 3 -- Cross-skill reconciliation

### Cross-check 1: GST turnover and income-tax gross receipts

Reconcile like periods and supplies. Bridge supported differences between books and the filed or required GST and income-tax figures, including invoice or receipt timing, GST amounts, credit notes, other GST inclusions and qualifying exports. Show the original amounts, each evidenced adjustment and the residual. Check the residual against the supported amounts and document any rounding. An unexplained material residual fails the cross-check. Where GST reporting is inapplicable, record the evidence and reason and reconcile income-tax receipts to the books and other records.

### Cross-check 2: Presumptive income and expenses

For an applicable presumptive method, check the eligibility, activity, evidence and percentage against the producer's period-specific computation. Verify the treatment of actual expenses and depreciation under the applicable provision. Keep any deduction against other income separate and check its regime and income-category conditions. Use the distinct income method and form decisions when recording the conclusion.

### Cross-check 3: Validated credits and interest reconcile to final settlement

| Component | Source | Rule |
| --- | --- | --- |
| Advance tax paid | Validated advance-tax reconciliation and payment evidence | Tax payments accepted by the producer for the confirmed period |
| TDS credits | Validated `in-tds-freelance` reconciliation | Eligible TDS credit after the producer's evidence and allocation checks |
| TCS credits, if applicable | Validated applicable upstream credit reconciliation | Separate eligible TCS credit; a statement entry alone does not establish entitlement or allocation |
| Self-assessment tax paid | Evidenced payment allocation | Deduct only the tax component here. Record fee and interest allocations against their own charges. |
| Total tax liability | ITR computation | Tax on total income + surcharge + cess |
| Tax balance before interest | Tax liability minus (advance tax + TDS + TCS + self-assessment tax) | Each validated tax credit or payment appears once |
| Interest balance | Validated interest schedules and allocations | Include applicable late filing and advance interest. Deduct payments allocated to interest once. |
| Fee balance | Verified filing route, charges and allocations | Deduct payments allocated to fees once. Hold an unresolved charge. |
| Final settlement | Tax balance plus interest and fee balances plus other validated net adjustments | A positive amount is payable. Show the magnitude of a negative result as an expected refund, subject to assessment. A supported zero is nil. |

- **Allocation example.** For AY 2026-27, assume INR 100,000 tax including cess, INR 40,000 advance tax, INR 30,000 eligible TDS and INR 5,000 eligible TCS. This leaves INR 25,000 tax. Assume a separately validated INR 1,000 fee and INR 2,000 interest, with no other adjustments or later accrual. A payment of INR 10,000 clears the fee and interest and pays INR 7,000 of tax. Show INR 18,000 payable at that date. Never deduct the full payment again. [Section 140A(1), explanation](https://www.incometaxindia.gov.in/hi/w/section-140a-60).

Use the same final settlement in the workbook, IN-A4, executive summary and client payment instructions. Validate the eligibility, period and allocation of each required credit, payment and charge through its applicable producer and checks. If TCS validation, an interest-payment allocation or another required settlement component is unsupported or unresolved, return Needs Input and hold dependent settlement, payment instructions and the complete filing package. Do not substitute zero for missing validation.

- **Interest reconciliation** - Reconcile s.234B and s.234C dispositions and amounts to the validated `in-advance-tax` output, including its assessed-tax definition, TDS treatment, applicable quarterly triggers, interest periods and exceptions. Retain the producer's interest schedule and supporting inputs in the reviewer package.
- **Final credit propagation** - Complete the validated `in-tds-freelance` reconciliation and required validation of any applicable TCS credit. If a final income, credit or payment input changes one used by `in-income-tax` or `in-advance-tax`, rerun each affected producer and its checks before accepting dependent interest or settlement results. Unresolved evidence or validation returns Needs Input and holds affected interest, settlement and the complete filing package; do not substitute zero.

**Ordinary FY 2025-26 schedule under [section 211](https://www.incometaxindia.gov.in/hi/w/section-211-63).** Apply the single March route above where required. The first 3 dates below fall in 2025 and the last in 2026.

| Quarter | Due date | Cumulative % required |
| --- | --- | --- |
| Q1 | 15 June | 15% |
| Q2 | 15 September | 45% |
| Q3 | 15 December | 75% |
| Q4 | 15 March | 100% |

- **Schedule applicability** - Reconcile the cumulative targets above and any eligible section 44AD or 44ADA single instalment for FY 2025-26 to the validated `in-advance-tax` output for the confirmed scope. Cumulative payment targets alone do not establish s.234C interest triggers or periods.

### Cross-check 4: Form 26AS TDS vs ITR income declaration

| Check | Rule |
| --- | --- |
| Applicable Form 26AS TDS entries | Reconcile the relevant periods, credited income and actual entitlement, including timing or allocation differences |
| TDS credit claimed in ITR | Match the accepted producer amount and explain any required rounding. Hold an unexplained difference. |
| Mismatch entries | Identify the evidence needed to determine the cause. Hold the affected credit and settlement. |
| Applicable TCS entries | Reconcile the separately validated eligible credit to settlement; unresolved entitlement or allocation holds dependent results |

**If mismatch:** Consider remittance or reporting timing, identifier discrepancies and income or credit allocation to another period. Give the reviewer redacted references and hold unresolved credits.

## Section 4 -- Final reviewer package contents

### Documents

1. **Executive summary** -- one-page overview: filing status, income, tax liability, GST position, advance tax, separate TDS/TCS credits, tax balance before interest, validated interest and final settlement
2. **GST reconciliation worksheet** -- GSTR-3B vs books, GSTR-1 vs invoices, ITC reconciliation
3. **ITR computation worksheet** Include the applicable ITR-3 or ITR-4 income schedules, deductions and computation. For ITR-3 link the applicable Part A-BS and profit and loss figures to the supporting records. Explain the books and audit decisions.
4. **Depreciation schedule** -- asset register with block, cost, date, rate, annual allowance, WDV (ITR-3 only)
5. **Advance tax reconciliation** -- payments against the applicable schedule and sections 234B and 234C calculations
6. **TDS credit reconciliation** -- Form 26AS vs ITR, mismatches flagged
7. **Cross-skill reconciliation summary** -- all four cross-checks with pass/fail and notes
8. **Reviewer brief** -- comprehensive narrative with positions, citations, flags, self-check results
9. **Client action list** -- what the client needs to do, with dates and amounts

### Reviewer brief contents

```markdown
# Complete Return Package: [stable redacted client reference] -- FY 2025-26 (AY 2026-27)

## Executive Summary
- Filing status: [Individual -- Resident]
- Age category: [Below 60 / Senior / Super Senior]
- Business: Self-employed professional / sole proprietor
- Tax regime: [New regime / Old regime]
- Presumptive: [44ADA / 44AD / Actual profit (ITR-3)]
- ITR form: [ITR-3 / ITR-4]
- GST registration: [Regular / Composition / Unregistered]
- Gross receipts: INR X
- Applicable presumptive or actual profit: INR X
- Total income: INR X
- Tax liability (including surcharge + cess): INR X
- Advance tax paid: INR X
- TDS credits: INR X
- Validated TCS credits (if applicable): INR X
- Self-assessment payments allocated to tax: INR X
- Tax balance before interest: INR X
- Validated s.234B interest charge (if any): INR X
- Validated s.234C interest charge (if any): INR X
- Other validated interest, including any late filing interest: INR X
- Payments allocated to interest: INR X
- Outstanding interest balance: INR X
- Fees charged, amount allocated and unpaid balance in INR
- Other required validated net adjustments and reasons in INR, or evidence of inapplicability
- Final settlement payable / refund, matching the workbook and action list: INR X
- GST annual position: Output INR X, ITC INR X, cash paid INR X

## GST Returns
[Content from india-gst output]
- Registration type and state
- Monthly/quarterly GSTR-3B summary
- GSTR-1 outward supply reconciliation
- ITC claimed vs GSTR-2B auto-populated
- Reverse charge liability
- Zero-rated exports reconciliation
- Annual aggregate turnover

## Income Tax Return (ITR-3 / ITR-4)
[Content from in-income-tax output]
- Gross receipts from profession/business
- Validated presumptive computation or actual profit and loss
- For ITR-3, the applicable Part A-BS figures, the basis for the regular books or no accounts route, the reconciliation to profit, capital and asset schedules where applicable, and any unresolved differences
- Validated depreciation schedule where applicable
- Income under other heads (interest, capital gains, etc.)
- Eligible deductions by regime and income category
- Total income
- Tax at applicable slab rates
- Applicable surcharge tiers, income-specific caps and marginal relief
- Health and education cess (4%)
- Validated section 87A rebate and applicable limits
- Total tax liability

## Advance Tax Reconciliation
[Content from in-advance-tax output]
- Advance tax payments made (dates and amounts)
- Applicable section 211 schedule, including the single instalment where eligible
- Shortfall at each applicable due date
- Validated section 234B test, base, periods and interest, or evidenced exclusion
- Validated section 234C schedule, exceptions and interest, or evidenced exclusion
- Total interest payable

## TDS Credit Reconciliation
[Validated output from in-tds-freelance; hold this component and dependent totals if unavailable]
- Deductor-wise TDS summary
- Section-wise TDS summary (194J, 194C, etc.)
- Form 26AS vs ITR reconciliation
- Mismatches and resolution notes
- Separately validated TCS credits (if applicable), eligibility, period and allocation evidence; hold dependent settlement if unavailable

## Cross-skill Reconciliation
- GST turnover vs ITR gross receipts: [pass/fail]
- 44ADA deemed profit -- no expense deduction: [pass/fail or N/A]
- Reconcile tax, credits, fees, interest and allocated payments to final settlement (IN-A4): [pass/fail]
- Form 26AS TDS vs ITR income: [pass/fail]

## Reviewer Attention Flags
[Aggregated from all upstream skills]
- Tax regime choice (old vs new) -- confirmation needed
- Prior presumptive history, applicable section 44AD(4) and independent audit tests
- Mixed-use expense percentages (phone, internet)
- Home office deduction (if claimed under ITR-3)
- Export of services conditions and supporting evidence
- PAN-Aadhaar linkage status
- s.234B/234C interest exposure
- Applicable GST registration threshold and other conditions
- Any high-value transactions flagged in AIS

## Positions Taken
[List the applicable legislative references and effective periods. State evidence, classification, any calculation method and holds for each position.]

## Planning for Tax Year 2026-27
[Link to the validated advance-tax, GST and income-tax producer guidance for the new period. Carry forward supported balances and open items. Hold the full new-period filing package pending the applicable forms and producer and assembler verification.]

## Client Action List

### Income-tax review and verification
1. Confirm the filing class, period, audit status, applicable ordinary due date and any extension with the practitioner. Check the currently available route if the ordinary date has passed. Distinguish a first return, a revision and any exceptional route. Record the prior filing and assessment status. Hold a disputed fee.
2. Resolve all evidence and fee holds, including any section 234-I issue. Confirm the payment and return routes. Obtain practitioner sign-off on the calculation. Match the payable amount or expected refund across the workbook, executive summary, IN-A4 and action list.
3. Before furnishing the return, have the taxpayer or authorised payer pay any validated section 140A balance, including applicable interest and fees. Keep the acknowledgement and reconcile the date, amount and allocation. Update interest to the relevant date and repeat affected checks. Record the original amount, payment and remaining balance consistently across the package. Obtain fresh sign-off on changes and settle any further amount due before filing.
4. Have the authorised filer furnish the return and complete verification. Record upload, verification method, receipt date and accepted status. Revisit late filing charges where necessary. Keep identifiers, raw payment records and verification codes outside the package. Use redacted references.

### Other filing and payment dates
Use the validated advance-tax and GST producer outputs for the exact period, filing scheme, instalments, exceptions and extension. Identify any audit, TDS, annual GST, record retention or other condition that applies to the case. Record evidence and a reason for each inapplicable item.

```

## Section 5 -- Refusals

- **R-IN-1** — Upstream skill did not run. Name the missing skill and hold its dependent calculations and the complete filing package. Independent supported preparation may continue with its limited scope stated.
- **R-IN-2** — Upstream self-check failed. Name the failed check, correct it and rerun before using the affected result. If unresolved, hold dependent calculations and the complete filing package.
- **R-IN-3** — Cross-skill reconciliation failed. Name the reconciliation and discrepancy, correct it and rerun. If unresolved, hold dependent calculations and the complete filing package.
- **R-IN-4** — Intake incomplete. Specific missing intake items prevent computation. List what is missing and ask the user for the specific data point.
- **R-IN-5** — Out-of-scope item discovered during assembly. E.g., capital gains requiring Schedule CG, rental income requiring Schedule HP, foreign assets requiring Schedule FA, or partnership income. Record the scope issue and hold dependent computations and the complete filing package. Continue supported separable work within scope.

## Section 6 -- Self-checks

- **Check IN-A1** - Every upstream result required for the confirmed scope is supported and passes its producer checks. Record an evidenced reason for each inapplicable obligation. A missing, placeholder, refused, Needs Input or invalid result fails this check and holds its dependent results and the complete filing package. For ITR-3 verify the applicable balance sheet and profit and loss particulars. Hold completion if the selected route is unsupported.
- **Check IN-A2** — Compare reconciled GST and income-tax amounts after evidenced adjustments, or record the substantiated inapplicable GST obligation. Hold unresolved material differences.
- **Check IN-A3** — Where section 44ADA applies, verify the presumptive base and any higher amount claimed, and the statutory treatment of expenses. Check applicable audit requirements separately.
- **Check IN-A4** - Reconcile tax liability, separate validated advance-tax/TDS/TCS credits and self-assessment tax, the validated interest and fee balances and any other required net adjustments. Each credit, charge and payment allocation appears once. The workbook, executive summary and client action list use the same final payable/refund amount. Unsupported or unresolved components hold dependent settlement and the complete filing package. Before filing, recheck the residual balance and payment evidence after any allocation or later interest.
- **Check IN-A5** - The s.234B disposition and amount match the validated `in-advance-tax` result using the final reconciled income, credit and payment inputs. Any changed input has passed the affected producer's rerun and checks; unresolved evidence holds dependent results and the complete filing package.
- **Check IN-A6** - The s.234C schedule and amount match the validated `in-advance-tax` result, including applicable quarterly triggers, periods and exceptions. Apply the same final-input and hold conditions as IN-A5.
- **Check IN-A7** — Reconcile the applicable Form 26AS entries, income periods and validated credit entitlements in the return. Resolve discrepancies under the relevant producer rules.
- **Check IN-A8** — Validate the regime, prior election, applicable rates and permitted deductions for the evidenced income categories.
- **Check IN-A9** — Check the AY 2026-27 section 87A limits, applicable rate base and marginal relief against the validated income-tax producer output and the period sources above.
- **Check IN-A10** — Check the applicable surcharge tiers, income-specific caps, marginal relief and 4% cess on income tax and surcharge for AY 2026-27 against the validated producer output.
- **Check IN-A11** — Record the applicable original and extended dates, authority, amounts, responsibility, completion evidence and outstanding actions for each obligation. Explain each exclusion.
- **Check IN-A12** - Cite the applicable Act, provision, notification or filing instruction and its effective period for every material position. Label later planning separately.

## Section 7 -- Output files

The final output is **three files**:

1. **`[client_slug]_2025-26_india_master.xlsx`** -- Single master workbook containing every worksheet and computation. Sheets include: Cover, GST Reconciliation (GSTR-3B vs books), ITR Computation (ITR-3 or ITR-4), ITR-3 Financial Particulars (link the applicable Part A-BS and profit and loss entries to the books, capital and asset schedules or the supported no accounts figures), Depreciation Schedule (where applicable), Advance Tax Reconciliation, TDS Credit Reconciliation, s.234B/234C Interest, Cross-Check Summary. Retain separate validated TDS/TCS credits, payment allocations, the tax balance before interest and final settlement. Use live formulas where possible -- e.g., the GST reconciliation uses the validated receipts and evidenced bridge adjustments; advance-tax shortfall and interest reference the validated producer's applicable base and schedule; final settlement references the validated credit and outstanding-interest components from Cross-check 3. Verify no `#REF!` errors. Trace each allocation and document any statutory rounding. Recalculate and require the same final amount across all outputs.

2. **`reviewer_brief.md`** -- Single markdown file covering all sections from Section 4 above: executive summary, GST returns, ITR and applicable accounts reconciliations, advance tax, TDS, cross-skill reconciliation, flags, positions, planning notes.

3. **`client_action_list.md`** -- Single markdown file with step-by-step actions: immediate filings and payments, applicable advance tax calendar for Tax Year 2026-27, GST filing calendar, ongoing compliance reminders.

**If context is exhausted:** preserve the supported calculations and evidence for resumption, identify incomplete deliverables and withhold the complete filing package until every mandatory output and check is complete.

Deliver the 3 checked files through the available authorised output channel. Use a pseudonymous reference in the workbook filename. Keep identifiers and filing credentials with the authorised person. Mark a partial delivery and identify every held output.

## Section 8 -- Cross-skill references

**Inputs:**
- `in-freelance-intake` -- structured intake package (JSON)
- `india-gst` -- GSTR-3B/GSTR-1 reconciliation output
- `in-income-tax` -- ITR-3/ITR-4 computation output
- `in-advance-tax` -- Advance tax reconciliation and interest output
- `in-tds-freelance` -- TDS credit reconciliation output (validated output required)

**Outputs:** The final reviewer package. No downstream skill.

## Section 9 -- Known gaps

1. PDF form filling is not automated. The reviewer uses the worksheets to fill official ITR forms on incometax.gov.in.
2. E-filing is handled by the reviewer via the income tax portal, not by this skill.
3. Payment execution is the client's responsibility; the skill only provides instructions and amounts.
4. The practitioner prepares any applicable tax audit report separately using the assigned form and deadline.
5. Verify the required upstream producer has complete source conditions, content and checks. If the required producer is incomplete or unavailable, return Needs Input and hold its dependent results and the complete filing package. The assembler must not substitute its own computation for validated producer output.
6. If a required prior depreciation schedule is missing, hold affected asset and computation outputs until the producer validates the opening balances.
7. Capital gains computation (Schedule CG) is out of scope.
8. Foreign assets reporting (Schedule FA) is out of scope.
9. Refer rental income requiring Schedule HP. Keep the dependent return on hold.
10. The package is complete only for FY 2025-26; FY 2026-27 appears only as prospective planning.
11. Use state-level professional tax records only after the applicable producer confirms their treatment and eligibility.

### Change log

- **4 December 2026.** Added checks for mixed rates, missing intake values and inputs from a different period. Restored the named execution order, final credit checks, applicable ITR-3 financial particulars and payment before filing. Practitioner review remains open.
- **3 December 2026.** Updated filing routes, verification, payment allocations and holds for the FY 2025-26 package. These changes await practitioner review.
- **v0.1 (April 2026):** Initial draft. Modelled on mt-return-assembly v0.1 adapted for India jurisdiction with four content skills (GST, ITR, advance tax, TDS).

## End of skill

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a Chartered Accountant, tax practitioner, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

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
