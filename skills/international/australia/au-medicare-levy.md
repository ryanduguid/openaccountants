---
name: au-medicare-levy
description: Use this skill whenever asked about the Australian Medicare Levy, Medicare Levy Surcharge (MLS), low-income reduction thresholds, family thresholds, surcharge tiers, private health insurance (PHI) rebate interaction, or Medicare levy exemptions. Trigger on phrases like "Medicare levy", "Medicare surcharge", "MLS", "do I pay Medicare levy", "low income Medicare", "Medicare levy reduction", "Medicare levy exemption", "private health insurance rebate", "PHI rebate", "M1", "M2", or any question about Medicare-related levies on an Australian tax return. ALWAYS read this skill before touching any Medicare levy work.
version: 2.8
jurisdiction: AU
tax_year: 2026
tax_year_notes: "2025-26 and 2026-27 low-income thresholds; MLS and PHI tiers by year"
last_updated: 2026-11-30
review_status: pending_review
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# AU Medicare Levy v2.8

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

### Australia Medicare Levy and Medicare Levy Surcharge Skill v2.8

## Ask the client first

### Section 2 -- Required inputs and refusal catalogue

#### Required inputs

- **Required inputs before computing Medicare levy** — Before computing any Medicare levy figure, you MUST know: 1. Residency status for tax purposes -- Australian resident, foreign resident, or temporary resident; 2. Taxable income for the year -- Medicare levy is calculated on taxable income; 3. Marital/family status -- single, married/de facto, with or without dependent children; 4. Number of dependent children -- affects family threshold; 5. Spouse's taxable income -- affects family threshold eligibility and MLS; 6. Private health insurance status -- does the client (and family) hold appropriate private patient hospital cover for the full year?; 7. Any days of exemption? -- foreign resident days, specific medical condition categories; 8. Entitlement to SAPTO? -- seniors and pensioners get higher Medicare levy reduction thresholds  _(Medicare Levy Act 1986 ss 6-8)_

#### Refusal catalogue

- **R-AU-ML-1** — Diplomatic or prescribed overseas forces exemption. Trigger: client claims exemption on diplomatic or overseas forces grounds. Message: "Diplomatic and prescribed overseas forces Medicare levy exemptions require verification of eligibility that is outside this skill's scope. Please escalate to a qualified tax agent."
- **R-AU-ML-2** — Norfolk Island transitional provisions. Trigger: client is a Norfolk Island resident claiming transitional provisions. Message: "Norfolk Island transitional Medicare levy provisions are outside this skill's scope. Please escalate to a qualified tax agent."
- **R-AU-ML-3** — Complex partial-year residency with multiple visa changes. Trigger: client has more than two residency status changes during the income year. Message: "Multiple residency status changes during the year require detailed analysis of each period. Please escalate to a qualified tax agent for pro-rata computation."

## The method, step by step

### Section 1 -- Quick reference

Read this whole section before computing anything.

**Quick reference table**

| Field | Value |
| --- | --- |
| Country | Australia |
| Jurisdiction Code | AU |
| Primary Legislation | Medicare Levy Act 1986 (MLA 1986); A New Tax System (Medicare Levy Surcharge -- Fringe Benefits) Act 1999 |
| Supporting Legislation | Medicare Levy Act 1986 surcharge provisions (including ss 8B-8G); ITAA 1936 s 251U (prescribed persons); ITAA 1997 Subdiv 61-G (private health insurance tax offset); Health Insurance Act 1973; Private Health Insurance Act 2007 |
| Tax Authority | Australian Taxation Office (ATO) |
| Tax Year | 2025-26 and 2026-27 for low-income reductions. Medicare levy surcharge and private health insurance rebate tiers are listed by year. Examples use 2025-26 unless stated otherwise. |
| Standard Medicare Levy Rate | 2% of taxable income |
| MLS Rates | 1.0% / 1.25% / 1.5% (income-dependent, for those without appropriate PHI) |
| Return Items | Item M1 (Medicare levy reduction or exemption); Item M2 (Medicare levy surcharge) |
| Currency | AUD only |
| Contributor | Open Accountants |
| Validation Date | 2026-11-21, low-income thresholds checked in [Medicare Levy Act 1986 ss 3 and 6–8](https://www.legislation.gov.au/C2004A03351/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html) and [Act No 58 of 2026 sch 5 item 14](https://www.legislation.gov.au/C2026A00058/asmade/2026-06-30/text/original/pdf) |
| Skill version | 2.7 |
| Confidence Coverage | Tier 1: standard levy, low-income reduction, surcharge tiers, family thresholds. Tier 2: half-year exemptions, part-year residents, PHI rebate tier selection. Tier 3: Norfolk Island transitional, diplomatic exemptions, prescribed overseas forces. |

**Low-income reduction thresholds (2025-26 and 2026-27)**

| Category | Lower Threshold (no levy) | Upper threshold (ATO guide figures for families) | Shade-in Rate |
| --- | --- | --- | --- |
| Single (general) | $28,011 | $35,013 | 10 cents per $1 |
| Single (SAPTO-entitled) | $44,268 | $55,335 | 10 cents per $1 |
| Family (general) | $47,238 (+ $4,338 per child) | $59,047 (+ $5,423 per child) | See Section 4.3 |
| Family (SAPTO-entitled) | $61,623 (+ $4,338 per child) | $77,028 (+ $5,423 per child) | See Section 4.3 |

**MLS thresholds (2025-26) -- singles**

| Tier | Income for MLS Purposes | MLS Rate |
| --- | --- | --- |
| Base | $101,000 or less | 0.0% |
| Tier 1 | $101,001 -- $118,000 | 1.0% |
| Tier 2 | $118,001 -- $158,000 | 1.25% |
| Tier 3 | $158,001+ | 1.5% |

**MLS thresholds (2025-26) -- families**

| Tier | Family Income for MLS | MLS Rate |
| --- | --- | --- |
| Base | $202,000 or less | 0.0% |
| Tier 1 | $202,001 -- $236,000 | 1.0% |
| Tier 2 | $236,001 -- $316,000 | 1.25% |
| Tier 3 | $316,001+ | 1.5% |

**MLS thresholds (2026-27)**  _([ATO, MLS thresholds and rates](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates))_

| Tier | Singles income for MLS | Families income for MLS | MLS rate |
| --- | --- | --- | --- |
| Base | $105,000 or less | $210,000 or less | 0.0% |
| Tier 1 | $105,001 -- $123,000 | $210,001 -- $246,000 | 1.0% |
| Tier 2 | $123,001 -- $164,000 | $246,001 -- $328,000 | 1.25% |
| Tier 3 | $164,001+ | $328,001+ | 1.5% |

Use the table for the income year. A single person without cover whose income for MLS purposes is $103,000 owes no MLS for 2026-27, but would be at 1% on the 2025-26 tiers.

- **Family income threshold increase per additional child** — The family income threshold increases by $1,500 for each MLS dependent child after the first child. AUD

**PHI rebate tiers (2025-26) -- rates from 1 July 2025 to 31 March 2026**

| Tier | Singles Income | Families Income | Rebate (under 65) | Rebate (65-69) | Rebate (70+) |
| --- | --- | --- | --- | --- | --- |
| Base | $101,000 or less | $202,000 or less | 24.288% | 28.337% | 32.385% |
| Tier 1 | $101,001 -- $118,000 | $202,001 -- $236,000 | 16.192% | 20.240% | 24.288% |
| Tier 2 | $118,001 -- $158,000 | $236,001 -- $316,000 | 8.095% | 12.143% | 16.192% |
| Tier 3 | $158,001+ | $316,001+ | 0.000% | 0.000% | 0.000% |

Age for both rebate tables is the age of the oldest person covered by the policy.

**PHI rebate tiers: premiums paid 1 April to 30 June 2026**

Use the same 2025-26 income tiers above.

| Tier | Rebate (under 65) | Rebate (65-69) | Rebate (70+) |
| --- | --- | --- | --- |
| Base | 24.118% | 28.139% | 32.158% |
| Tier 1 | 16.079% | 20.098% | 24.118% |
| Tier 2 | 8.038% | 12.058% | 16.079% |
| Tier 3 | 0.000% | 0.000% | 0.000% |

**PHI rebate tiers (2026-27): premiums paid 1 July 2026 to 31 March 2027**  _([ATO rebate tables](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/private-health-insurance-rebate/income-thresholds-and-rates-for-the-private-health-insurance-rebate))_

| Tier | Singles income | Families income | Rebate (under 65) | Rebate (65-69) | Rebate (70+) |
| --- | --- | --- | --- | --- | --- |
| Base | $105,000 or less | $210,000 or less | 24.118% | 28.139% | 32.158% |
| Tier 1 | $105,001 -- $123,000 | $210,001 -- $246,000 | 16.079% | 20.098% | 24.118% |
| Tier 2 | $123,001 -- $164,000 | $246,001 -- $328,000 | 8.038% | 12.058% | 16.079% |
| Tier 3 | $164,001+ | $328,001+ | 0.000% | 0.000% | 0.000% |

The ATO says the rates from 1 April 2027 will be available in March 2027.

**Bill, not law (checked 1 November 2026):** the Private Health Insurance Amendment (Modernising the Private Health Insurance Rebate) Bill 2026 [No. 2], introduced on 15 October 2026, remains 'Before Reps' ([APH, r7564](https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7564)). Its own [first-reading text, clause 2](https://parlinfo.aph.gov.au/parlInfo/search/display/display.w3p;query=Id%3A%22legislation%2Fbills%2Fr7564_first-reps%2F0000%22;rec=0) specifies commencement on 1 April 2027. Its [explanatory memorandum, item 7](https://parlinfo.aph.gov.au/parlInfo/search/display/display.w3p;query=Id%3A%22legislation%2Fems%2Fr7564_ems_f6c3dfdd-63a3-4320-aad9-21455548f4b1%22) says the higher rebate for people aged 65 and over would end for premium amounts paid on or after 1 April 2027 for cover on or after that date. The age tiers above remain the current law.

Split eligible premiums by payment date and exclude lifetime health cover loading from the rebate basis. A $1,000 eligible May 2026 premium for an under-65 base-tier policy gives $241.18. The [ATO rebate tables](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/private-health-insurance-rebate/income-thresholds-and-rates-for-the-private-health-insurance-rebate) supply each period's age and tier percentages.

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown residency status | Australian resident (levy applies) |
| Unknown marital status | Single (use individual thresholds) |
| Unknown PHI status | No appropriate cover (MLS applies if income exceeds threshold) |
| Unknown SAPTO entitlement | Not entitled (use general thresholds) |
| Unknown MLS income components | Leave the MLS estimate pending until tier-income and calculation-base components are confirmed |

### Section 3 -- Payment pattern library

This is the deterministic pre-classifier for bank statement entries related to Medicare levy. Match by case-insensitive substring on the counterparty name or transaction description.

#### 3.1 ATO assessment payments (levy is embedded in tax assessment)

**ATO assessment payments patterns**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| ATO, AUSTRALIAN TAXATION OFFICE | ASSESSMENT COMPONENT | Medicare levy is not paid separately; it is included in the ATO assessment. The levy line appears on the Notice of Assessment. |
| ATO INTEGRATED CLIENT ACCOUNT | ASSESSMENT COMPONENT | PAYG instalment or tax payment that includes Medicare levy component |
| REFUND - ATO, TAX REFUND | ASSESSMENT COMPONENT | Refund may include overpaid Medicare levy |

#### 3.2 Private health insurance premium payments (PHI rebate interaction)

**PHI premium payment patterns**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| MEDIBANK, MEDIBANK PRIVATE | PHI PREMIUM | Premium reduces MLS exposure; check rebate tier |
| BUPA, BUPA HI PTY | PHI PREMIUM | Same |
| HCF, HOSPITALS CONTRIBUTION FUND | PHI PREMIUM | Same |
| NIB, NIB HEALTH FUNDS | PHI PREMIUM | Same |
| HBF, HBF HEALTH | PHI PREMIUM | Same |
| AHSA, AHM, AUSTRALIAN HEALTH | PHI PREMIUM | Same |
| TEACHERS HEALTH, DEFENCE HEALTH | PHI PREMIUM | Same |
| FRANK HEALTH, GMHBA | PHI PREMIUM | Same |
| HEALTH INSURANCE, PRIVATE HOSPITAL | PHI PREMIUM | Generic match -- confirm cover is "appropriate" (excess no more than $750 singles / $1,500 families) |

#### 3.3 Medicare Safety Net and PBS co-payments (not levy-related)

**Non-levy patterns to exclude**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| MEDICARE, SERVICES AUSTRALIA | EXCLUDE from levy calculation | Medicare benefit payment or Safety Net threshold -- not a levy transaction |
| PBS, PHARMACEUTICAL BENEFITS | EXCLUDE | Co-payment, not levy |
| BULK BILL, MEDICAL CENTRE | EXCLUDE | Healthcare payment, not levy |

### Section 4 -- Levy computation rules

#### 4.1 Standard Medicare Levy (Tier 1)

- **Standard Medicare levy formula** — Medicare levy = taxable income x 2%  _(Medicare Levy Act 1986 s 6)_
- **Basis of calculation** — The Medicare levy is calculated on taxable income (not gross income, not adjusted taxable income). It is applied automatically by the ATO when the tax return is assessed.  _(Medicare Levy Act 1986 s 6)_

#### 4.2 Low-income reduction -- singles (Tier 1)

- **Low-income reduction formula for singles** — If taxable_income <= $28,011: Medicare levy = $0. If $28,011 < taxable_income <= $35,013: Medicare levy = (taxable_income - $28,011) x 10%. If taxable_income > $35,013: Medicare levy = taxable_income x 2%.  _(Medicare Levy Act 1986 s 7)_
- **Shade-in rate explanation** — The shade-in rate of 10% means the levy increases by 10 cents for every dollar earned above the lower threshold, until the reduced levy equals the standard 2% levy (which occurs at the upper threshold).  _(Medicare Levy Act 1986 s 7)_
- **SAPTO substitution for singles** — For SAPTO-entitled singles: substitute $44,268 for $28,011, and $55,335 for $35,013.  _(Medicare Levy Act 1986 s 7)_

#### 4.3 Low-income reduction -- families (Tier 1)

- **Who can use the family route** — A person who was married (including de facto) on the last day of the income year, is entitled to the invalid or invalid carer tax offset for their child (Subdiv 61-A), or is entitled to a notional tax offset under Subdiv 961-B. The ATO's list refers to sole care of a dependent child, and also to a spouse who died during the year with no new spouse by year end. A sole parent's threshold rises for a child only if family tax benefit was payable to them for that child.  _([Medicare Levy Act 1986 s 8(1), (2), (6)](https://www.legislation.gov.au/C2004A03351/latest/text); [ATO, Family income](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income); [ATO, M1 2026](https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/medicare-levy-questions-m1-m2-individual-tax-return-2026/m1-medicare-levy-reduction-or-exemption-2026))_
- **Family threshold formula** — Family threshold = $47,238 + ($4,338 x number_of_dependent_children)  _(Medicare Levy Act 1986 s 8)_
- **SAPTO family threshold formula** — For each taxpayer entitled to SAPTO for the income year, use $61,623 + ($4,338 x number_of_dependent_children). Determine each spouse's threshold from their own entitlement. Use the general threshold for a taxpayer without the offset.  _(Medicare Levy Act 1986 s 8(7); [ATO, Family income](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income))_
- **Family upper figures and the calculation**: The ATO publishes $59,047 plus $5,423 per dependent child, or $77,028 plus $5,423 when SAPTO entitled. These are guide figures. For a calculation, use the section 8(2) formula below with the unrounded family threshold. The reduction reaches zero at exactly 1.25 times that threshold; adding separately rounded upper figures can change the cut-off, especially with multiple children. Once the reduction is nil, each person's levy is the amount under ss 6 and 7. _([Medicare Levy Act 1986 s 8](https://www.legislation.gov.au/C2026C00295/latest/text); [ATO, Family income](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income))_
- **Family threshold effect** — A qualifying taxpayer pays no levy under s 8(1) if family income is at or below their applicable threshold. If family income exceeds that threshold, apply the family reduction below.  _([Medicare Levy Act 1986 s 8](https://www.legislation.gov.au/C2004A03351/latest/text))_
- **Family reduction formula** — Family reduction = (2% x family threshold) - 0.08 x (family income - family threshold), and nil if the result is not positive. It reaches nil at exactly 1.25 times the family threshold. Do not use separately rounded ATO upper figures to replace this formula. Subtract it from the levy otherwise payable under ss 6 and 7, so work out any single low-income shade-in first.  _([Medicare Levy Act 1986 s 8(2)](https://www.legislation.gov.au/C2004A03351/latest/text))_
- **Sharing between spouses** — If the spouse would also be liable for levy apart from ss 8 and 9, the person's reduction is the family reduction x (own taxable income / family income). If the spouse would not be liable, the person takes the whole reduction. Where a person's reduction exceeds their levy, the excess reduces the spouse's levy.  _([Medicare Levy Act 1986 s 8(3), (4)](https://www.legislation.gov.au/C2004A03351/latest/text))_
- **The ATO's individual income condition** — The ATO's family income page lists individual taxable income above $35,013 ($55,335 with SAPTO) as an eligibility condition. Section 8 has no such condition, and the same page's example gives a person with $49,700 and SAPTO a family reduction. Compute under s 8, and flag any case below those amounts for the reviewer. The ATO works out the reduction from the spouse details and the number of dependent children at M1 Y.  _([ATO, Family income](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income); [ATO, M1 2026](https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/medicare-levy-questions-m1-m2-individual-tax-return-2026/m1-medicare-levy-reduction-or-exemption-2026))_
- **Family income for Medicare levy purposes** — For the ordinary levy reduction, family taxable income is max(own taxable income, 0) + max(spouse taxable income, 0), or own taxable income for a sole parent. Do not add MLS adjustments. A family with $45,000 combined taxable income and $5,000 reportable super tests $45,000 here, not $50,000.  _(Medicare Levy Act 1986 s 8)_

#### 4.4 Medicare Levy Surcharge (Tier 1)

- **MLS overview** — The MLS is a separate levy on top of the standard 2% Medicare levy. It applies to taxpayers who do NOT hold appropriate private patient hospital cover and whose income exceeds the MLS threshold.  _(Medicare Levy Act 1986, applicable surcharge provisions)_
- **Income for MLS purposes:** Start with taxable income, reportable fringe benefits, reportable super contributions and total net investment losses. Apply the M2 worksheet for family trust distribution tax amounts, exempt foreign employment income and other special-income cases. Apply the specific exclusions, including assessable First Home Super Saver released amounts. Do not deduct child support as a general MLS adjustment or add taxable super lump sums a second time. Check special lump-sum treatment with the reviewer. (Medicare Levy Act 1986 ss 8B to 8D; ITAA 1997 s 995-1(1), definition of income for surcharge purposes.)
- **MLS calculation base:** The M2 instructions apply the selected rate to taxable income, total reportable fringe benefits and amounts on which family trust distribution tax has been paid. Reportable super contributions and net investment losses help select the tier but are not added to this base. Apply specific exclusions and special-income rules, including the FHSS exclusion, through M2. Record both tier income and the calculation base.
- **MLS pro-ration and appropriate cover definition** — MLS is pro-rated for each day the client (and/or dependants) do not have appropriate private hospital cover. Appropriate cover means private patient hospital cover with an excess of no more than $750 for singles or $1,500 for families/couples.  _(Medicare Levy Act 1986, applicable surcharge provisions)_
- **Family threshold applies regardless of spouse income** — If married/de facto, the family threshold applies regardless of whether the spouse earns income.  _(Medicare Levy Act 1986, applicable surcharge provisions)_

#### 4.5 PHI rebate interaction (Tier 1)

- **PHI rebate vs MLS purposes** — The PHI rebate and the MLS use the same income tiers but serve opposite purposes. PHI rebate is a government subsidy for holding private health insurance (reduces with higher income). MLS is a penalty for NOT holding private health insurance (increases with higher income).  _(Private Health Insurance Act 2007 Part 2-2; ITAA 1997 Div 61)_

Planning note: For clients in Tier 1 or Tier 2 MLS, holding private hospital cover eliminates the MLS AND provides the PHI rebate. The cost of private cover is often less than the MLS, making it financially beneficial.

### Section 5 -- Exemptions and special categories

#### 5.1 Statutory exemption categories

Use the [ATO 2026 M1 exemption categories](https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/medicare-levy-questions-m1-m2-individual-tax-return-2026/m1-medicare-levy-reduction-or-exemption-2026) for each 2025-26 period. Tax residency, Medicare entitlement and the exemption dependant definition are separate tests.

| Category | Conditions and exemption |
| --- | --- |
| 1: Medical | A blind pensioner, or a person entitled to full free medical treatment for all conditions under qualifying defence arrangements or a Veterans' Affairs Gold Card. Full or half exemption depends on the additional dependant conditions below |
| 2: Foreign resident | A full-year foreign resident for tax purposes may claim 365 full-exemption days. For a part-year period, full exemption requires no dependants or all dependants in an exemption category for that period |
| 3: Not entitled to Medicare benefits | A temporary resident for Medicare purposes needs a Medicare Entitlement Statement certifying the non-entitlement period, and no dependants or all dependants in an exemption category for that period. Obtain the statement for each claim year; non-enrolment or a visa alone is insufficient. Diplomatic cases remain subject to R-AU-ML-1 |

#### 5.2 Dependant conditions and exemption days (Tier 2)

For M1 exemption, a dependant is an Australian resident you maintain: your spouse, a child under 21, or a full-time student aged 21 to 24 meeting the M1 adjusted-income limit. Apply M1's maintenance, shared-care and family-agreement rules, rather than the different reduction or MLS definitions.

For the medical category, full exemption can apply with no dependants, or where each dependant is exempt or must pay the levy. A dependant who is neither exempt nor required to pay the levy can leave only a half exemption. For example, a blind pensioner with a non-exempt spouse below the levy threshold does not automatically receive full exemption. Joint children, shared care and spouses both in the medical category require the detailed M1 table and any signed family agreement before assigning days.

Record full days at M1 V and half days at M1 W, with at most 365 days for 2025-26. Count overlapping days once, giving full exemption priority. Category 3 temporary residents with the required statement use claim type C. Escalate unresolved category or dependant facts before calculating an exemption.

#### 5.3 Reciprocal Health Care Agreements (Tier 2)

- **Reciprocal health care agreements** — Australia has reciprocal health care agreements with several countries (UK, Ireland, New Zealand, Sweden, Netherlands, Belgium, Finland, Italy, Norway, Slovenia, Malta). Residents of these countries visiting Australia may be entitled to Medicare and therefore NOT exempt from the levy. Flag for reviewer to confirm coverage.
- **Tax residency and entitlement:** Category 2 depends on foreign tax residency and its period/dependant conditions, not Medicare enrolment or a reciprocal agreement. Category 3 requires the non-entitlement evidence above. Complete M1 for a claimed exemption.

## Boundary and exception table

### Section 7 -- Edge case registry

#### EC1 -- Part-year resident (Tier 2)

Situation: Client was a foreign resident for 3 months then became an Australian resident for the remaining 9 months.
Resolution: Assess taxable income and each residency period. A Category 2 exemption for the part-year foreign-resident period requires no dependants or all dependants in an exemption category for that period. The exemption is calculated as: (exempt days / total days in year) x total Medicare levy. Flag for reviewer -- residency determination is complex.

#### EC2 -- Couple where one spouse has PHI and the other does not (Tier 2)

Situation: Client has private hospital cover but their spouse does not.
Resolution: Check family cover and the applicable family threshold, then each spouse's exemptions and calculation base. A person with a spouse for all of 2025-26 is exempt if their own MLS income is $28,011 or less, even when combined income exceeds the family threshold. The higher-income spouse may still owe MLS because the family lacked cover. For example, own MLS incomes of $190,000 and $20,000 exceed the $202,000 family threshold for 2025-26, but the $20,000 spouse is exempt. Flag part-year family changes for review.

#### EC3 -- Client earns just above the low-income threshold (Tier 1)

Situation: Single client with taxable income of $29,000.
Resolution: Shade-in applies. Medicare levy = ($29,000 - $28,011) x 10% = $98.90. This is less than the full 2% levy of $580.00.

#### EC4 -- Client has net investment losses inflating MLS income (Tier 2)

Situation: 2025-26. Client's taxable income is $90,000 but has a net rental property loss of $15,000 (deducted from taxable income). Income for MLS purposes = $90,000 + $15,000 = $105,000.
Resolution: Even though taxable income is below $101,000, income for MLS purposes exceeds $101,000 and MLS applies at 1.0% if no private hospital cover is held. Flag for reviewer -- confirm MLS income calculation.

#### EC5 -- SAPTO-entitled pensioner with low income (Tier 1)

Situation: Pensioner aged 68, taxable income $45,000, entitled to SAPTO.
Resolution: SAPTO singles threshold is $44,268 (lower) and $55,335 (upper). At $45,000, the shade-in applies: ($45,000 - $44,268) x 10% = $73.20. Full 2% levy would be $900.00. The reduced amount of $73.20 applies.

#### EC6 -- Family with 4 dependent children (Tier 1)

Situation: Family with 4 dependent children, combined family income $55,000.
Resolution: Family threshold = $47,238 + ($4,338 x 4) = $64,590. Family income of $55,000 is below the threshold. No Medicare levy payable.

#### EC6A -- Family shade-in, one spouse liable (Tier 1)

Situation: 2025-26. Spouses with taxable incomes of $40,000 and $15,000, no dependent children, no SAPTO. Family income is $55,000, above the $47,238 threshold and below $59,047.
Resolution: Family reduction = (2% x $47,238) - 0.08 x ($55,000 - $47,238) = $944.76 - $620.96 = $323.80. The $15,000 spouse has no levy under s 7, so s 8(3) does not apply and the other spouse takes the whole reduction. Levy = ($40,000 x 2%) - $323.80 = $476.20.

#### EC6B -- Family shade-in, both spouses liable (Tier 1)

Situation: 2025-26. Spouses each with taxable income of $29,000, no dependent children, no SAPTO. Family income is $58,000.
Resolution: Family reduction = $944.76 - 0.08 x ($58,000 - $47,238) = $944.76 - $860.96 = $83.80. Each spouse's share is $83.80 x ($29,000 / $58,000) = $41.90. Each spouse's s 7 levy is ($29,000 - $28,011) x 10% = $98.90, so each pays $98.90 - $41.90 = $57.00.

#### EC6C -- Family shade-in with SAPTO, checked to the ATO example (Tier 2)

Situation: 2025-26. The ATO's Ashton example: taxable income $49,700, spouse $21,700, no dependent children, SAPTO entitled. Family income is $71,400.
Resolution: Family reduction = (2% x $61,623) - 0.08 x ($71,400 - $61,623) = $1,232.46 - $782.16 = $450.30. The s 7 levy is ($49,700 - $44,268) x 10% = $543.20. The spouse has no levy, so the whole reduction applies: $543.20 - $450.30 = $92.90, the ATO's result.

#### EC6D -- SAPTO entitlement differs between spouses (Tier 2)

In 2026-27, spouses have taxable incomes of $40,000 and $15,000, no dependent children and no exemptions. Only the lower-income spouse is entitled to SAPTO. Family income is $55,000. The lower-income spouse has no levy under s 7 and is also below their $61,623 family threshold. The other spouse uses $47,238. Their s 8 reduction is $323.80 and their levy is $476.20. [Medicare Levy Act 1986 ss 7 and 8](https://www.legislation.gov.au/C2004A03351/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html)

```oa-check
name: AU Medicare levy when only the lower-income spouse has SAPTO
inputs:
  higher_income: 40000
  lower_income: 15000
  general_family_threshold: 47238
steps:
  - family_income: higher_income + lower_income
  - family_reduction: pct(general_family_threshold, 2) - pct(family_income - general_family_threshold, 8)
  - levy: pct(higher_income, 2) - family_reduction
expected:
  family_income: 55000
  family_reduction: 323.8
  levy: 476.2
```

#### EC7 -- MLS with private hospital cover held for part of year (Tier 2)

Situation: 2025-26. Client held appropriate PHI for 200 days of the year, no cover for 165 days. Single, taxable income and MLS tier income both $120,000, with no reportable fringe benefits, other adjustments or exemptions. The calculation base is also $120,000.
Resolution: MLS is pro-rated for the 165 uncovered days. MLS = $120,000 x 1.25% x (165/365) = $678.08 (approximately). Flag for reviewer -- confirm exact uncovered days.

## Worked cases

### Executable family-reduction cases

These synthetic 2025-26 cases isolate the ordinary family reduction under [Medicare Levy Act 1986 ss 6-8](https://www.legislation.gov.au/C2026C00295/latest/text). Both spouses are full-year Australian residents, married and living together on the last day of the year, with no SAPTO entitlement or Medicare exemption. Each is otherwise liable for the ordinary 2% levy and has taxable income above the individual phase-in limit. The $4,338 increase is independently established for each of 3 children under section 8(5), including its notional-offset conditions. The arithmetic does not establish those conditions. These cases exclude MLS, private health rebates, income tax and the final assessment. Equal incomes make each spouse's section 8(3) share one-half; no reduction exceeds either spouse's levy.

The family threshold is $60,252 and the exact formula reaches zero at $75,315. Do not replace it with the payroll summary's former $59,047 + 3 x $4,338 = $72,061 or the ATO guide figures added as $59,047 + 3 x $5,423 = $75,316. The latter is published guidance, not the exact statutory zero.

#### Family case below the zero point

```oa-check
name: AU 2025-26 three-child family below the zero point
inputs:
  own_taxable_income: 37000
  spouse_taxable_income: 37000
  qualifying_children: 3
steps:
  - family_income: own_taxable_income + spouse_taxable_income
  - family_threshold: 47238 + 4338 * qualifying_children
  - exact_zero_point: family_threshold * 1.25
  - ordinary_levy: own_taxable_income * 0.02
  - family_reduction: max(0, family_threshold * 0.02 - (family_income - family_threshold) * 0.08)
  - own_reduction: family_reduction * own_taxable_income / family_income
  - own_levy_after_reduction: ordinary_levy - own_reduction
  - combined_levy: own_levy_after_reduction * 2
expected:
  family_income: 74000
  family_threshold: 60252
  exact_zero_point: 75315
  ordinary_levy: 740.00
  family_reduction: 105.20
  own_reduction: 52.60
  own_levy_after_reduction: 687.40
  combined_levy: 1374.8
```

#### Family case one dollar below the zero point

```oa-check
name: AU 2025-26 three-child family one dollar below the zero point
inputs:
  own_taxable_income: 37657
  spouse_taxable_income: 37657
  qualifying_children: 3
steps:
  - family_income: own_taxable_income + spouse_taxable_income
  - family_threshold: 47238 + 4338 * qualifying_children
  - exact_zero_point: family_threshold * 1.25
  - ordinary_levy: own_taxable_income * 0.02
  - family_reduction: max(0, family_threshold * 0.02 - (family_income - family_threshold) * 0.08)
  - own_reduction: family_reduction * own_taxable_income / family_income
  - own_levy_after_reduction: ordinary_levy - own_reduction
  - combined_levy: own_levy_after_reduction * 2
expected:
  family_income: 75314
  family_threshold: 60252
  exact_zero_point: 75315
  ordinary_levy: 753.14
  family_reduction: 0.08
  own_reduction: 0.04
  own_levy_after_reduction: 753.10
  combined_levy: 1506.2
```

#### Family case one dollar above the zero point

```oa-check
name: AU 2025-26 three-child family one dollar above the zero point
inputs:
  own_taxable_income: 37658
  spouse_taxable_income: 37658
  qualifying_children: 3
steps:
  - family_income: own_taxable_income + spouse_taxable_income
  - family_threshold: 47238 + 4338 * qualifying_children
  - exact_zero_point: family_threshold * 1.25
  - ordinary_levy: own_taxable_income * 0.02
  - family_reduction: max(0, family_threshold * 0.02 - (family_income - family_threshold) * 0.08)
  - own_reduction: family_reduction * own_taxable_income / family_income
  - own_levy_after_reduction: ordinary_levy - own_reduction
  - combined_levy: own_levy_after_reduction * 2
expected:
  family_income: 75316
  family_threshold: 60252
  exact_zero_point: 75315
  ordinary_levy: 753.16
  family_reduction: 0.00
  own_reduction: 0.00
  own_levy_after_reduction: 753.16
  combined_levy: 1506.32
```

Recompute all 3 cases with `python3 scripts/check-examples.py --require skills/international/australia/au-medicare-levy.md`. These are formula checks under stipulated facts, not eligibility decisions.

### Section 9 -- Test suite

The MLS tests use the 2025-26 tiers. On the 2026-27 tiers, Tests 4 and 8 would give no MLS and Test 9 would be at 1%.

#### Test 1 -- Standard Medicare levy, no reduction

Input: Single, Australian resident, taxable income $80,000. Has PHI.
Expected output: Medicare levy = $80,000 x 2% = $1,600.00. No MLS (has PHI).

#### Test 2 -- Low-income reduction (single)

Input: Single, taxable income $30,000. No spouse.
Expected output: Shade-in applies. Levy = ($30,000 - $28,011) x 10% = $198.90.

#### Test 3 -- Below low-income threshold

Input: Single, taxable income $25,000.
Expected output: Medicare levy = $0. Below $28,011 lower threshold.

#### Test 4 -- MLS Tier 1 (single, no PHI)

Input: Single, taxable income, MLS tier income and calculation base each $105,000. No other adjustments, exemptions or private hospital cover.
Expected output: Medicare levy = $105,000 x 2% = $2,100.00. MLS = $105,000 x 1.0% = $1,050.00. Total Medicare-related charges = $3,150.00.

#### Test 5 -- MLS Tier 3 (single, no PHI)

Input: Single, taxable income, MLS tier income and calculation base each $200,000. No other adjustments, exemptions or private hospital cover.
Expected output: Medicare levy = $200,000 x 2% = $4,000.00. MLS = $200,000 x 1.5% = $3,000.00. Total = $7,000.00.

#### Test 6 -- Family below family threshold

Input: Family, 2 dependent children, combined family income $50,000.
Expected output: Family threshold = $47,238 + ($4,338 x 2) = $55,914. Family income $50,000 < $55,914. No Medicare levy payable.

#### Test 7 -- Foreign resident full exemption

Input: Foreign resident for the full year. Taxable income $60,000 (Australian-sourced).
Expected output: Full Medicare levy exemption. Levy = $0. Must complete item M1.

#### Test 8 -- MLS family threshold with children

Input: Married couple with 3 dependent children. Each spouse has taxable income, threshold income and surcharge base of $105,000. Both lack appropriate cover all year, with no other adjustments or exemptions. Combined threshold income is $210,000.
Expected output: Family MLS threshold = $202,000 + ($1,500 x 2 children after the first) = $205,000. Income $210,000 > $205,000. MLS Tier 1 = 1.0% applies, so each spouse pays $105,000 x 1.0% = $1,050, for a combined $2,100. This result depends on the stated separate bases and liability conditions.

#### Test 9 -- MLS tier income differs from the base

Input: Single, taxable income $90,000, reportable fringe benefits $20,000 and net investment losses $10,000. No other adjustments, exemptions or private hospital cover.
Expected: Tier income $120,000 selects tier 2 (1.25%); calculation base $110,000 gives MLS of $1,375. Do not apply the rate to $120,000.

## When to refuse or refer

### Section 8 -- Reviewer escalation protocol

When a Tier 2 situation is identified:

```
REVIEWER FLAG
Tier: T2
Client: [name]
Situation: [description]
Issue: [what is ambiguous]
Options: [possible treatments]
Recommended: [most likely correct treatment and why]
Action Required: Qualified practitioner must confirm before advising client.
```

When a Tier 3 situation is identified:

```
ESCALATION REQUIRED
Tier: T3
Client: [name]
Situation: [description]
Issue: [outside skill scope]
Action Required: Do not advise. Refer to qualified practitioner. Document gap.
```

### Section 10 -- Prohibitions and disclaimer

#### Prohibitions

- **Prohibitions list** — - NEVER apply the Medicare levy to a confirmed full-year foreign resident for tax purposes - NEVER ignore the MLS income definition -- it is NOT the same as taxable income (includes reportable fringe benefits and net investment losses) - NEVER tell a client they avoid MLS simply because their taxable income is below the base tier for the year ($101,000 for 2025-26; $105,000 for 2026-27) -- check income for MLS purposes - NEVER apply the general low-income threshold ($28,011) to a SAPTO-entitled senior -- use the SAPTO thresholds ($44,268 / $55,335) - NEVER assume PHI eliminates MLS unless the cover is "appropriate" (private patient hospital cover with excess no more than $750 singles / $1,500 families) - NEVER present Medicare levy figures as definitive -- always label as estimated and direct client to their ATO assessment for confirmation - NEVER advise on diplomatic or prescribed overseas forces exemptions -- escalate - NEVER confuse the Medicare levy (2% on taxable income) with the Medicare Levy Surcharge (the selected 1%-1.5% rate on its separate calculation base for liable days) -- they are separate charges

#### Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, CA, tax agent, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

This guide is maintained in the [ryanduguid/openaccountants fork](https://github.com/ryanduguid/openaccountants). Check its quality tier, recorded review status and cited primary sources for the requested period. The upstream website does not publish or verify this fork's changes.

> Contributed by Ryan Duguid.

## Filing and payment

### Section 6 -- Completing the tax return

#### 6.1 Item M1 -- Medicare levy reduction or exemption

- **When to complete M1** — Complete M1 if: taxable income is within the low-income shade-in range; you are claiming a full or half exemption; you had a spouse during the year.

#### 6.2 Item M2 -- Medicare levy surcharge

- **When to complete M2:** Question M2 is compulsory. If you and all dependants, including your spouse, had appropriate cover for all of 2025-26, answer Yes at M2 E and complete the policy details. Otherwise answer No at E and complete the exemption and non-liable-day steps, including M2 A, as instructed.

## Sources

| Source | URL | Read on |
|---|---|---|
| Retained citation | <https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/private-health-insurance-rebate/income-thresholds-and-rates-for-the-private-health-insurance-rebate> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7564> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://parlinfo.aph.gov.au/parlInfo/search/display/display.w3p;query=Id%3A%22legislation%2Fbills%2Fr7564_first-reps%2F0000%22;rec=0> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://parlinfo.aph.gov.au/parlInfo/search/display/display.w3p;query=Id%3A%22legislation%2Fems%2Fr7564_ems_f6c3dfdd-63a3-4320-aad9-21455548f4b1%22> | Not re-read for this format update; see retained provenance |
| Medicare Levy Act 1986, compilation 53 (C2026C00295): selected s 3 and ss 6-8, including the s 8(2) formula image alternative text | <https://www.legislation.gov.au/C2004A03351/latest/text> | 2026-11-02; current compilation in force 1 July 2026; other provisions not re-audited |
| ATO family income: eligibility guidance, lower and rounded upper figures, child increments and Ashton example | <https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income> | 2026-11-02; page updated 30 June 2026; individual-income condition conflict retained above |
| Retained citation | <https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/medicare-levy-questions-m1-m2-individual-tax-return-2026/m1-medicare-levy-reduction-or-exemption-2026> | Not re-read for this format update; see retained provenance |

Not yet confirmed: A complete page-level source/read-date audit and independent legal review have not been performed. The 2 November 2026 read scopes and 3 executable cases check the selected ordinary levy and family-reduction formulas under stipulated facts. They do not establish child eligibility, SAPTO entitlement, exemptions, MLS, private health rebate treatment or a final assessment. The remaining source rows and retained examples have not been newly re-audited. Existing dates and qualifications retain their original scope. This remains a tier 2 draft pending qualified review.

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
