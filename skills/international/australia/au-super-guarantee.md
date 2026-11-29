---
name: au-super-guarantee
description: >
  Use this skill whenever asked about Australian Superannuation Guarantee (SG) obligations, payday super deadlines, voluntary super contributions, concessional and non-concessional caps, Division 293 tax, Division 296 large-balance tax, government co-contribution, spouse contribution tax offset, carry-forward rules, or any question about super for sole traders or employers. Trigger on phrases like "how much super do I pay", "SG rate", "super guarantee", "payday super", "7 business days super", "SG shortfall", "concessional cap", "Division 293", "Division 296", "$3 million super tax", "salary sacrifice super", "personal super contribution deduction", "co-contribution", "BPAY super", "super clearing house", "super fund contribution", or any question about Australian superannuation. Also trigger when classifying bank statement transactions showing super fund payments, BPAY super debits, or clearing house payments. ALWAYS read this skill before touching any SG-related work.
version: 3.11
jurisdiction: AU
tax_year: 2026
tax_year_notes: "2026-27"
last_updated: 2026-11-30
review_status: pending_review
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Australia Superannuation Guarantee (SG) -- Sole Trader & Employer Skill v3.11

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

> **Regime change at 1 July 2026 (Payday Super).** SG timing is determined by WHEN earnings are PAID, not when the work was done. Earnings paid from 1 July 2026: payday super rules (SG received by the fund within 7 business days of each payday). Earnings paid up to 30 June 2026: old quarterly rules (final quarterly deadline was 28 July 2026 for the June 2026 quarter). June-quarter contributions received in July 2026 count toward the 2026-27 concessional cap under current law; a Bill would give relief (Rule 6). Both regimes appear in 2026 bank statements -- classify by payment date.

### Select the income year before calculating

This guide covers 2025–26 contribution reconciliation and 2026–27 payday SG. Ask for the requested year and fund receipt records; return that year in the output.

**Choose the SG schedule before calculating.** The SG formulas, contribution bases, maximum SG amounts and examples below use the general schedule. Norfolk Island's transitional rate is 10% for 2025-26, 11% for 2026-27 and 12% from 1 July 2027. For a Norfolk Island arrangement, check the separate SG rules before applying a general-rate formula or base in this guide. [ATO super guarantee rates](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee).

For the 2025–26 return-assembly branch, reconcile employer, salary-sacrifice and personal contributions received by the fund during 1 July 2025 to 30 June 2026. Use the $30,000 standard concessional cap, plus eligible carry-forward amounts where the prior 30 June total super balance was less than $500,000. Establish a valid acknowledged personal deduction notice before including a deduction, and test Division 293 using its full income definition. Employer SG at the general rate is 12% on eligible ordinary time earnings, subject to the 2025–26 maximum contribution base and employment rules; quarterly due dates apply. Do not apply the later payday deadlines or $32,500 cap to this branch. Return the reconciled deduction and cap position to the ITR, then stop this branch.

The remaining payday calculations and indexed figures below concern 2026–27. [ATO super guarantee rates](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee); [ITAA 1997 s 290-170](https://www.ato.gov.au/law/view/document?docid=PAC/19970038/290-170).

## Ask the client first

### Section 2 -- Required inputs and refusal catalogue

#### Required inputs

**Minimum viable** -- entity structure (sole trader / company / trust / partnership), worker eligibility under Rule 1 (including age and actual weekly hours), applicable SG schedule (general or Norfolk Island transitional), pay frequency and payday dates, qualifying earnings per payday (for employers), and voluntary contribution intent (for sole traders).

**Recommended** -- bank statements showing super fund debits, payroll register with per-payday qualifying earnings and YTD totals, TSB at 30 June prior year, and the Rule 10 income components and fund-reported contributions for Division 293. Taxable income alone is insufficient.

**Ideal** -- complete STP reporting data, super fund member statements showing receipt dates, s 290-170 notice copies, ATO online account showing contribution caps.

#### Refusal catalogue

- **R-AU-SG-1 -- Defined benefit funds** — *Trigger:* client has a defined benefit fund. *Message:* "Defined benefit fund calculations are actuarially determined and out of scope. Escalate." _(R-AU-SG-1)_
- **R-AU-SG-2 -- Constitutionally protected funds** — *Trigger:* client has a constitutionally protected state fund. *Message:* "Out of scope. Escalate." _(R-AU-SG-2)_
- **R-AU-SG-3 -- Family law splits** — *Trigger:* super splitting in divorce. *Message:* "Family law superannuation splits require legal advice. Out of scope." _(R-AU-SG-3)_
- **R-AU-SG-4 -- SGC computation** — *Trigger:* client has missed payday super deadlines and asks about the Super Guarantee Charge. *Message:* "SGC under the payday super regime is ATO-assessed per payday from STP and fund data -- it is not self-assessed and should be escalated to a qualified practitioner. Components: final SG shortfall + notional earnings (GIC rate, compounding daily) + administrative uplift + any choice loading. Note the NEW SGC (payday regime) is tax-deductible; the OLD quarterly-regime SGC remains non-deductible." _(R-AU-SG-4)_

### Section 9 -- Onboarding fallback

If the client provides only a bank statement:

1. **Scan for super fund debits** -- match against fund names in Section 3
2. **Propose a classification** -- payday alignment or ad hoc timing can suggest employer or personal contributions; neither proves their purpose
3. **Compare debit cadence with the pay cycle as an investigation lead** -- fund receipt deadlines and any applicable extension decide timeliness; bank cadence alone does not
4. **Record candidate debits without certifying completeness** -- obtain per-employee payroll allocations, actual qualifying earnings and YTD bases, the applicable SG schedule and fund receipt records before reconciling required SG against eligible contributions. A clearing house debit cannot establish what each fund received
5. **Return Needs Input:** "Bank patterns identify candidate contributions only. Purpose, employee allocation, actual payday, qualifying earnings, fund receipt, notice status and TSB remain unverified. Do not determine timeliness, deductions or the cap position from these debits alone."

## The method, step by step

### Section 1 -- Quick reference

**Quick reference table**

| Field | Value |
| --- | --- |
| Country | Australia |
| Primary Legislation | Superannuation Guarantee (Administration) Act 1992 (SGAA 1992), as amended by Treasury Laws Amendment (Payday Superannuation) Act 2025 (No. 57 of 2025) and Superannuation Guarantee Charge Amendment Act 2025 (No. 58 of 2025) |
| Supporting Legislation | SIS Act 1993; ITAA 1997 Div 290-293; Treasury Laws Amendment (Payday Superannuation) Regulations 2026 (F2026L00133) |
| Tax Authority | Australian Taxation Office (ATO) |
| Tax Year | 2026-27 (1 July 2026 -- 30 June 2027) |
| Currency | AUD only |
| General SG rate (2026-27) | 12% (terminal rate; first applied 1 July 2025) |
| SG deadline (payday super) | Contribution RECEIVED by employee's fund within 7 business days after payday |
| Maximum contribution base (general schedule, 2026-27) | **ANNUAL**: $270,830 of qualifying earnings, tested per employer for each employee (max SG $32,499.60/year from one employer). The quarterly MCB is abolished for earnings paid from 1 July 2026 |
| Concessional cap (2026-27) | $32,500 |
| Non-concessional cap (2026-27) | $130,000 ($390,000 bring-forward) |
| General transfer balance cap (2026-27) | $2,100,000 |
| Division 293 threshold | $250,000 (frozen) |
| ATO Small Business Super Clearing House | **CLOSED PERMANENTLY 1 July 2026** |
| Sole trader SG to self | NO obligation -- voluntary only |
| First-year compliance | PCG 2026/1: for QE days from 1 July 2026 to 30 June 2027 the ATO directs compliance resources by low, medium and high risk zones. It does not remove liability: the ATO must still apply the law where it has definitive information of a shortfall, even in the low-risk zone |
| Contributor | Open Accountants |
| Validated by | Pending |
| Validation date | Pending |

**Read this whole section before computing or classifying anything.**

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown entity structure | Ask -- sole trader vs company affects SG obligation |
| Unknown whether sole trader has employees | Ask -- determines SG requirement |
| Unknown payment date vs 1 July 2026 | Ask -- decides quarterly vs payday regime |
| Unknown SG schedule or year | Ask which year and whether the Norfolk Island transition applies; do not assume the general schedule |
| Unknown YTD qualifying earnings vs $270,830 (general schedule) | Needs Input: obtain the employer's per-employee YTD QE ledger before determining the payable amount or stopping SG |
| Unknown TSB for carry-forward | Needs Input: obtain the prior 30 June TSB and unused cap records; do not assert an available carry-forward amount |
| Unknown s 290-170 notice status | Needs Input: obtain the valid notice and acknowledgement before claiming a deduction; check the notice deadline |
| Unknown contractor vs employee | Flag for reviewer -- multi-factor test |

### Section 3 -- Payment pattern library

Match by case-insensitive substring on the counterparty or description. A pattern only proposes a
classification; payroll records and fund receipt evidence decide it.

#### 3.1 Direct super fund payments

**Direct super fund payments pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SUPER, SUPERANNUATION | EXCLUDE -- super contribution | Generic super payment |
| AUSTRALIAN SUPER, AUSTRALIANSUPER, AUSTSUPER | EXCLUDE -- super contribution | AustralianSuper |
| REST, REST SUPER | EXCLUDE -- super contribution | Rest |
| HOSTPLUS | EXCLUDE -- super contribution | Hostplus |
| CBUS, CBUS SUPER | EXCLUDE -- super contribution | Cbus |
| AUSTRALIAN RETIREMENT TRUST, ART, SUNSUPER | EXCLUDE -- super contribution | Australian Retirement Trust (formerly Sunsuper and QSuper) |
| UNISUPER | EXCLUDE -- super contribution | UniSuper |
| HESTA | EXCLUDE -- super contribution | HESTA |
| AWARE SUPER | EXCLUDE -- super contribution | Aware Super |
| COLONIAL FIRST STATE, CFS | EXCLUDE -- super contribution | Retail fund |
| AMP SUPER, AMP | EXCLUDE -- super contribution | Retail fund; AMP also banks, so confirm |
| MLC SUPER, MLC | EXCLUDE -- super contribution | Retail fund |
| BT SUPER | EXCLUDE -- super contribution | Retail fund |
| SMSF (+ fund name) | EXCLUDE -- super contribution | Self-managed super fund |

Under payday super, employer SG debits track the PAY CYCLE (weekly/fortnightly/monthly), not quarters. Frequent small super debits are the new normal, not an anomaly.

#### 3.2 BPAY super payments

**BPAY super payments pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| BPAY SUPER, BPAY (+ fund name) | EXCLUDE -- super contribution | BPAY is common payment method for super |
| BPAY (biller code matching known super fund) | EXCLUDE -- super contribution | Check BPAY biller code |

#### 3.3 Clearing house payments

**Clearing house pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| (payroll software / clearing house name, e.g. BEAM, SUPERCHOICE, CLICKSUPER, WRKR) | EXCLUDE -- super contribution | Commercial clearing houses; SG for multiple employees in one debit |
| ATO SUPER, ATO CLEARING HOUSE, ATO SBSCH, SMALL BUSINESS SUPERANNUATION | EXCLUDE -- super contribution (HISTORICAL) | ATO SBSCH **closed permanently 1 July 2026** (closed to new users 1 Oct 2025). Valid only on statements dated before July 2026; payments sent on/after 1 July 2026 were returned |

**Timing trap:** a contribution is on time only when RECEIVED BY THE FUND -- receipt by a clearing house does not stop the clock. Clearing-house processing time is the employer's risk.

#### 3.4 Super guarantee charge (SGC -- late/missed SG)

**SGC pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| ATO SGC, SUPER GUARANTEE CHARGE | EXCLUDE -- SGC payment | ATO-assessed under payday regime; payment due on assessment day. New-regime SGC is deductible; old-regime (pre-Jul-2026 quarters) SGC is not |

#### 3.5 Salary and wages (not super)

**Salary and wages pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALARY, WAGES (outgoing) | Not super | Payroll expense -- SG is separate from wages |
| PAYROLL | Not super | Wages payment |

#### 3.6 ATO tax payments (not super)

**ATO tax payments pattern table**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| ATO IAS, ATO BAS | EXCLUDE -- tax | Activity statement payment (PAYG/GST) |
| ATO INCOME TAX | EXCLUDE -- tax | Not super |

### Section 5 -- Tier 1 rules

#### Rule 1 -- General SG formula (payday super)

Establish SG eligibility before calculating. The $450 monthly earnings threshold ended on 1 July 2022, but employee exclusions still apply. An employee under 18 must work **more than 30 actual hours in the week**: exactly 30 does not qualify. Assess each week, including within a fortnightly pay cycle. Some contractors are employees for SG purposes, including qualifying labour contracts under SGAA s 12(3); refer uncertain cases to T2-1. Work wholly or principally of a domestic or private nature for 30 hours or less a week is excluded under s 12(11). Check any separate award or agreement obligation. See [business.gov.au: superannuation](https://business.gov.au/finance/superannuation) and [SGAA s 12](https://www.ato.gov.au/law/view/print?DocID=PAC%2F19920111%2F12&PiT=99991231235958).

```
remaining_base = max(0, $270,830 - YTD_qualifying_earnings_before_this_payday)
SG per payday  = 12% x min(Qualifying_earnings_paid_this_payday, remaining_base)
```

SG applies only to the first $270,830 of qualifying earnings an employer pays an employee in the financial year -- the payday that crosses the base attracts SG only on the portion beneath it, and later paydays attract none. The base is tested per employer, so an employee with 2 employers has a separate base with each (T2-2). Annual maximum SG per employee from one employer: exactly $32,499.60.

**Qualifying earnings (QE)** include ordinary time earnings, **all commissions**, the payments expressly included for workers under the extended employee definition and amounts sacrificed to super that would otherwise be QE. From 1 July 2026, commissions for work entirely outside ordinary hours are included too. An amount falling into more than one category is counted once. Check the statutory exclusions in SGAA s 10A(3). [SGAA s 10A](https://www.legislation.gov.au/C2026C00272/latest/text); [ATO, What payments are qualifying earnings](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings).

Use pre-sacrifice QE as the base: an amount sacrificed to super stays in QE if it would have been QE when paid as wages. A sacrificed amount that would otherwise be outside QE, or an amount sacrificed to another benefit such as a novated lease, is not added back. Do not exclude a payment merely because it relates to work outside ordinary hours: commissions and the extended employee rules can include it. A sacrificed contribution cannot satisfy the employer's SG obligation (s 18A). For fortnightly QE of $2,500 with $500 sacrificed to super, the employer owes $300 SG in addition to the $500. See executable Case 2 below and the payroll guide's separate commission/overtime case. [SGAA ss 10A, 18A](https://www.legislation.gov.au/C2026C00272/latest/text); [ATO, salary sacrifice treatment](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings).

#### Rule 2 -- SG rate

- **General SG rate**: 2024-25: 11.5%. 2025-26 onwards: 12% (terminal general rate). For Norfolk Island, use the separate transitional schedule above.

#### Rule 3 -- Payment deadline (earnings paid from 1 July 2026)

- **Payment deadline (earnings paid from 1 July 2026)** — A contribution is on time only if it is **received by the employee's super fund**, with the information needed to allocate it to the member account, **within 7 business days after payday** (the "QE day"). - **Business day** = any day except Saturday, Sunday, or a public holiday applying to the WHOLE of any Australian state or territory. A territory-wide holiday anywhere in Australia extends the deadline for ALL employers; part-of-state holidays do not. - **First eligible contribution:** for a new employee or a worker rehired or recommenced under a new arrangement, or to a new complying fund/RSA for an existing employee after eligible contributions to another fund/RSA have ceased, receipt is due within 20 business days of the relevant QE day. Establish those conditions before using the extension; opening another fund alone does not establish it. Later paydays normally have 7 business days. A later QE day inherits the extended date only when its usual deadline ends earlier and an earlier eligible contribution was actually made and applied for an earlier QE day (SGAA s 18C(2) item 4); otherwise its usual 7 business days apply unless another extension independently applies. - **Out-of-cycle payments** (bonuses, commissions, allowances, back payments and payments in advance, per LI 2026/20): only where the employee has an established pay timing, pattern or schedule and the payment falls outside it. Use the later deadline only if the employer actually paid regular qualifying earnings to or for the same employee on the next day consistent with the established pay schedule ([LI 2026/20 s 5](https://www.legislation.gov.au/F2026L00784/asmade/text); SGAA s 18C(2) item 2). Without that payment, apply the usual 7-business-day period unless another extension applies. Payments to workers with intermittent or irregular paydays, such as a contractor paid on invoice, are not out of cycle ([ATO, Payment deadlines](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super)). - **Exceptional circumstances** (ATO class determination, e.g. natural disasters): later of 20 business days after the QE day or 20 business days after the determination. - Funds must allocate or return contributions within 3 business days (down from 20); SMSFs instead have 28 calendar days after the end of the month of receipt, unchanged by Payday Super ([ATO, How Payday Super affects SMSFs](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/managing-superstream/how-payday-super-affects-smsfs)). **Legacy:** earnings paid up to 30 June 2026 keep the quarterly deadlines (28 Oct / 28 Jan / 28 Apr / 28 Jul); the final quarterly deadline was 28 July 2026.

#### Rule 4 -- Maximum contribution base is ANNUAL from 2026-27

- **Maximum contribution base is ANNUAL from 2026-27** — $270,830 of qualifying earnings for 2026-27 (formula: concessional cap x 100 / 12, rounded down to nearest $10 = $32,500 x 100 / 12). Applied per employer on a year-to-date basis per the Rule 1 formula: SG is payable on qualifying earnings up to the base, the crossing payday is prorated, and nothing is payable on earnings beyond it. Maximum SG per employee from one employer per year: $32,499.60. (Last quarterly MCB: $62,500/quarter in 2025-26.)

#### Rule 5 -- Sole traders have NO SG obligation to themselves

- **Sole trader / director SG obligation** — Drawings are not salary. Only voluntary contributions. Company directors paying themselves a salary: YES SG applies (director is employee of company).

#### Rule 6 -- Concessional contributions cap

$32,500 (2026-27; indexed up from $30,000 on 1 July 2026). Includes employer SG + salary sacrifice + personal deductible contributions (with s 290-170 notice). Excess included in assessable income at marginal rate (with 15% offset).

**Bill, not law.** Schedule 6 to the Treasury Laws Amendment (Tax Reform No. 3) Bill 2026: introduced 14 October 2026, passed the House 29 October 2026, referred to the Senate Economics Legislation Committee (report due 13 November 2026); not law at 31 October 2026. It would disregard certain non-sacrificed employer contributions for the June 2026 quarter made in July 2026 (June quarter SG contributions and certain industrial instrument contributions) when working out 2026-27 concessional contributions, up to the amount that would otherwise exceed the basic cap. Until it is enacted they count in 2026-27 under ITAA 1997 s 291-25. For an employee near the cap, flag the Bill and do not treat an excess from these contributions as settled. [APH, Bill r7554](https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7554); [Explanatory memorandum, Chapter 6](https://parlinfo.aph.gov.au/parlInfo/download/legislation/ems/r7554_ems_5ddf5ef5-1ba9-465d-8a20-6eedde8537f6/upload_pdf/JC019191.pdf;fileType=application%2Fpdf).

#### Rule 7 -- Carry-forward unused concessional cap

- **Carry-forward unused concessional cap** — Up to 5 prior years' unused cap, IF TSB < $500,000 at 30 June prior year (threshold fixed in legislation, not indexed). If TSB >= $500,000: no carry-forward.

#### Rule 8 -- Non-concessional cap

- **Non-concessional cap** — $130,000 (2026-27; 4 x concessional cap). Bring-forward tiers by TSB at 30 June 2026: < $1.84m -> $390,000 over 3 years; $1.84m to < $1.97m -> $260,000 over 2 years; $1.97m to < $2.1m -> $130,000 (no bring-forward); >= $2.1m -> nil.

#### Rule 9 -- s 290-170 notice (personal contribution deduction)

- **Notice requirement (s 290-170):** Give a valid notice of intent to the fund by the earlier of the day the relevant return is lodged or the end of the following financial year. Separately, receive the fund's acknowledgement before claiming the deduction. The notice deadline does not also require acknowledgement by 30 June. A timely notice acknowledged in July before a later return is lodged can satisfy these requirements. Check all validity conditions, including fund membership, retained contributions, income-stream commencement and contribution splitting; other deduction conditions still apply. Without a valid notice and acknowledgement, no deduction is available. (ITAA 1997 ss 290-170 and 290-175.)

#### Rule 10 -- Division 293 (additional 15% for high earners)

Use the tax return and fund-reported amounts:

1. Division 293 income is taxable income plus reportable fringe benefits, net financial investment loss, net rental property loss and the net amount subject to family trust distribution tax. Subtract taxed super lump sum elements subject to a zero tax rate and assessable First Home Super Saver released amounts. Do not add reportable super contributions to this income subtotal.
2. Low-tax contributions generally comprise concessional contributions, including SG, salary sacrifice and deductible personal contributions, less excess concessional contributions. Contributions covered by carried-forward caps still count. Apply the special roll-over rules where relevant; defined benefit and constitutionally protected funds remain outside scope. ATO discretion to disregard or reallocate excess contributions does not remove those contributions from Division 293.
3. Calculate:

```
threshold_excess = max(0, Division_293_income + low_tax_contributions - $250,000)
Division_293_tax = 15% x min(low_tax_contributions, threshold_excess)
```

For $210,000 taxable income, $20,000 reportable fringe benefits, $30,000 low-tax contributions and no other adjustments, the combined amount is $260,000. Tax is 15% x $10,000 = **$1,500**.

Sources: [ATO: Division 293](https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/caps-limits-and-tax-on-super-contributions/division-293-tax-on-concessional-contributions-by-high-income-earners), ITAA 1997 ss 293-20 to 293-30. Threshold: $250,000, not indexed.

#### Rule 10A -- Division 296 (large balances, from 2026-27)

- **What it is** — An additional tax, assessed on the individual, on a proportion of superannuation earnings where the total superannuation balance (TSB) exceeds the large superannuation balance threshold: an extra 15% on the earnings proportion attributable to the TSB above $3 million, plus a further amount on the proportion above the very large balance threshold of $10 million, giving the extra 15% / 25% headline rates. Enacted by the Treasury Laws Amendment (Building a Stronger and Fairer Super System) Act 2026 (No. 8, assent 13 March 2026) and its Imposition Act; ITAA 1997 Division 296. The first year is 2026-27.
- **Design points** — Both thresholds are indexed from 2027-28 (in $150,000 and $500,000 increments). Earnings follow realised concepts rather than the 2023 unrealised-gains proposal. The test uses the greater of the TSB just before the start of the year and at its end; for 2026-27 only the TSB at 30 June 2027 counts, and a member who dies on or before 30 June 2027 is not liable for 2026-27. Child recipients of super income streams and people with structured settlement contributions are excluded (ss 296-20, 296-25).
- **Who to flag** — any client whose 30 June TSB approaches $3 million: contribution strategy, asset location and pension-phase decisions all interact with Division 296. **This skill does not compute Division 296**; escalate, because the ATO assesses the member from the relevant super earnings that each fund calculates, attributes to the member and reports. SMSF trustees carry that reporting duty from the 2026-27 return (see `au-smsf` Section 5.3). For a 2026-27 estimate from a balance and earnings the member has already established from the funds' figures, this repository's offline calculator `calculators/au-division-296/` applies the enacted text; it is an estimate, not the ATO's assessment, and it refuses inputs it cannot handle.
- **Do not confuse** Division 293 (contributions tax for incomes over $250,000, unchanged) with Division 296 (large-balance earnings tax from 2026-27).

[Act No. 8 of 2026](https://www.legislation.gov.au/C2026A00008/asmade/text); [ATO, Key super rates: Division 296 tax thresholds](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds)

#### Rule 11 -- Redesigned SGC (QE days from 1 July 2026)

- **Redesigned SGC.** The ATO assesses it per QE day. Include the final SG shortfall and, where applicable, the choice loading of 25% of relevant contributions, capped at $1,200 per notice period. Apply daily GIC to the base shortfall plus accumulated notional earnings for each day in the late period with a positive final shortfall. Check the contribution receipt deeming rule in s 36(3) where applicable. [SGAA ss 19A, 19B, 33, 36 and 59A to 59E](https://www.legislation.gov.au/C2025A00057/asmade/2025-11-06/text/original/epub/OEBPS/document_1/document_1.html).
- **Administrative uplift.** Start with 60% of the sum of all employees' final shortfalls and notional earnings for the QE day. Reduce it by 20 percentage points if the lookback has neither a positive Commissioner-initiated assessment still in force on the QE day nor an SGC estimate that remains relevant under reg 13C(2). Check both assessments made on the Commissioner's initiative and those responding to a purported disclosure that did not meet s 33. The 24-month lookback ends on the QE day. For QE days from 1 July 2026 to 30 June 2028 it starts on 1 July 2026. For a valid approved-form disclosure lodged before assessment day, reduce by 40 points on days 1 to 30 from the QE day, 35 on days 31 to 60, 30 on days 61 to 120 or 15 thereafter. Day 1 is the QE day. Apply both reductions where eligible, with a floor of nil. [SGAR regs 13C and 13D](https://www.legislation.gov.au/F2018L01289/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html).
- **Late payment penalty.** SGC becomes payable on assessment. For a notice under s 59A, verify that some of the assessed charge is still unpaid on the day after the 28-day period beginning on the day the charge became payable. The total in the notice must exceed $30 or the higher prescribed amount. Check that none of the amount was in an earlier notice and that the Commissioner gave no notice in the 50 days before the trigger day. The payment period ends on the 28th day after the start date specified in the notice. Apply the s 59B reductions or revocation before calculating any penalty. On the unpaid specified amount at the end of the period, the rate is 0% if an applicable s 18C(4) determination covers any part of the period from imposition to the payment-period end, 50% if there was a positive penalty liability under s 59C for an earlier notice in the prescribed 24-month period or 25% otherwise. Use the ATO's penalty assessment and the due date on its notice. [SGAA ss 19A, 19B, 33, 36 and 59A to 59E](https://www.legislation.gov.au/C2025A00057/asmade/2025-11-06/text/original/epub/OEBPS/document_1/document_1.html).
- **Deductibility and first-year compliance.** The redesigned SGC is tax-deductible. GIC on late SGC, the late payment penalty and old-regime quarterly SGC are non-deductible. The first-year approach is in [ATO PCG 2026/1](https://www.ato.gov.au/law/view/document?docid=COG/PCG20261/NAT/ATO/00001).

---

### Section 6 -- Tier 2 catalogue

#### T2-1 -- Contractor screen under SGAA s 12(3)

**Trigger:** The client pays an individual contractor whose contract may be wholly or principally for that person's labour.
**Issue:** SGAA s 12(3) makes 'a person [who] works under a contract that is wholly or principally for the labour of the person' an employee of the other party, whether or not they are an employee in the ordinary meaning under s 12(1). Status is a legal characterisation: this screen gathers the facts, records the position they point to and leaves the decision to the reviewer.
**Screen** (TR 2023/4, Appendix 2, which replaced the withdrawn SGR 2005/1 from 26 June 2024, TR 2023/4 [5A]):

1. **Both limbs.** Test the ordinary meaning (s 12(1)) and s 12(3) separately; failing one does not settle the other.
2. **Who contracted.** Section 12(3) applies only where the worker is a natural person who was party to the contract in their individual capacity, not as trustee of a personal services trust or partner in a partnership ([100]). A contract with an interposed company, trust or partnership does not, by s 12(3), make the payer the individual's employer: test the entity relationship and s 12(1) instead. A contract can be bilateral even when more than 2 parties are named ([97]). In labour hire, where the arrangement does not fall within s 12(1) but the worker meets s 12(3), the worker is the labour hire firm's employee, not the host's ([112]); intermediary chains go to SGR 2005/2, with draft SGR 2026/D1 as the Commissioner's preliminary view only.
3. **The 3 elements** ([94], from *Moffet*): a contract; the contract is wholly or principally for the person's labour; the person works under it. 'For' is judged from the engaging entity's perspective on the contract's terms ([101]), and on the rights it gives, not on how it was performed ([98]). 'Principally' means chiefly or mainly; labour includes mental and artistic effort ([101]).
4. **What takes a contract outside s 12(3)** ([102] to [106]): a right to delegate, subcontract or assign the work, even if consent is needed and whether or not it was exercised, unless the right is a sham, limited or legally incapable of exercise; a contract for a result, paid for that result; or a contract principally for another benefit, such as equipment. Needing a substantial capital asset points away from labour ([109]). Where labour is one part of the bargain, a quantitative valuation or qualitative analysis decides whether it is the principal part ([108], [111]).
5. **Domestic work.** A person paid for work wholly or principally of a domestic or private nature for not more than 30 hours a week is not an employee in relation to that work (s 12(11)). Record the hours and who the work was done for before applying it.
6. **Qualifying earnings from 1 July 2026.** For a worker who is an employee only under s 12(3), QE is 'all payments under a contract referred to in subsection 12(3) that are in respect of the person's labour under the contract' (s 10A(1)(d)). Draft SGD 2026/D1 (2 September 2026; comments closed 2 October 2026; proposed to apply to QE paid on or after 1 July 2026, [37]) excludes plant or machinery hire, materials, exact reimbursements, on-charged third-party costs, expenses paid as the employer's agent and the GST part of the price ([16]). Where the labour part is not clearly identifiable, use a reasonable market value of the labour (such as an industry award rate) or of the non-labour parts, and keep s 79 records showing how it was worked out ([17] to [19]). Executable Case 5 applies its examples. It is a draft: check whether a final determination has issued.
7. **Other regimes.** State payroll tax has its own contractor provisions (see `au-payroll-tax`); a result there decides nothing under the SGAA.

**Action:** Flag for reviewer with the contract, the clause relied on for each element, any delegation clause and the valuation evidence for mixed contracts. Compute SG on the labour part only after the reviewer confirms s 12(3) status; until then return Needs Input for that worker's SG.  _(SGAA ss 10A(1)(d), 12(1), 12(3), 12(11); TR 2023/4 [94] to [112]; draft SGD 2026/D1)_

#### T2-2 -- Multiple employers exceeding concessional cap

**Trigger:** Individual has two employers both paying SG. The $270,830 base applies to each employer separately, so combined SG may exceed $32,500.
**Issue:** Neither employer at fault. Individual bears excess contributions tax.
**Action:** Flag for reviewer to assess salary sacrifice adjustment and an employer shortfall exemption certificate. The employee applies to the ATO at least 30 days before the period starts, one financial year at a time. At least one other employer must keep paying SG, and an exempted employer can still choose to contribute. [ATO, Super guarantee opt out](https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/super-from-your-employer/super-guarantee-opt-out-for-high-income-earners-with-multiple-employers).

#### T2-3 -- Over-75 contributions

**Trigger:** Client aged 75+ wants to make voluntary contributions.
**Issue:** From 28 days after the end of the month the client turns 75, funds cannot accept voluntary contributions (non-concessional, salary sacrifice, or personal deductible) -- downsizer contributions are the only exception (no upper age limit). The 40-hours-in-30-days work test applies at ages 67-74 and, since 1 July 2022, only as a condition for claiming a deduction on personal contributions (ITAA97 s 290-165). Mandated employer SG has no age limit.
**Action:** Flag for reviewer.

#### T2-4 -- Carry-forward with borderline TSB

- **T2-4** — Trigger: TSB close to $500,000 threshold. Issue: Carry-forward availability depends on exact TSB at 30 June. Action: Flag for reviewer to confirm TSB.

#### T2-5 -- s 290-170 notice deadline approaching

**Trigger:** Client made personal contributions but has not lodged notice.
**Issue:** Missing the deadline is irreversible -- contribution stays non-concessional.
**Action:** Urgent flag. Confirm notice status before lodging return.

#### T2-6 -- Straddle-period statements (2026 changeover)

**Trigger:** Bank statement spans 1 July 2026.
**Issue:** Quarterly-pattern SG debits (e.g. a 28 July 2026 payment for the June quarter) and payday-pattern debits both appear and are BOTH correct for their periods.
**Action:** Classify by the period the payment relates to; do not flag the final quarterly payment as late-pattern.

#### T2-7 -- Clearing house lag near the 7-day boundary

**Trigger:** Employer pays a clearing house 4-5 business days after payday.
**Issue:** Fund receipt, not clearing house receipt, is the on-time test; processing lag can push receipt past day 7.
**Action:** Flag for reviewer; recommend earlier remittance or payroll-integrated payment.

#### T2-8 -- New employee and the choice of fund form

**Trigger:** New employee with no fund nominated.
**Issue:** For contributions made from 27 March 2026, an employer that has not given a required standard choice form by the due time cannot treat contributions made in that period to the stapled fund or the default fund as meeting the choice of fund rules, until it gives the form (SGAA s 32C(1B), (2A)). The stapled-fund request can be made before or after the form is given (s 32R(1A)). From 1 July 2026, targeted, non-public advertising of a super product to a new employee between accepting the offer and the employer's first compliance with the choice of fund rules is a civil penalty contravention, with exceptions for the stapled fund, the employer's nominated default fund and certain MySuper products (Corporations Act s 992AB).
**Action:** Confirm the choice form was given on time and the stapled-fund request was made; flag choice-loading exposure (Rule 11).  _(Treasury Laws Amendment (Supporting Choice in Superannuation and Other Measures) Act 2026, Schs 1 and 2)_

---

### Section 7 -- Excel working paper template

```
AUSTRALIA SUPERANNUATION -- WORKING PAPER
Client: [name]
Financial Year: [2026-27]
Prepared: [date]

ENTITY AND STRUCTURE
  Entity type:                    [Sole trader / Company / Trust / Partnership]
  Has employees:                  [YES/NO]
  Pay frequency:                  [Weekly / Fortnightly / Monthly]
  Sole trader contributing for self: [YES/NO -- voluntary only]

EMPLOYER SG (PER EMPLOYEE PER PAYDAY)
  Employee name:                  [____]
  SG eligibility / age / weekly hours: [____]  (Rule 1)
  Payday (QE day):                [____]
  Qualifying earnings this payday: AUD [____]  (include sacrificed amounts per Rule 1)
  YTD qualifying earnings:        AUD [____]  (SG only on QE up to $270,830 YTD; prorate the crossing payday per Rule 1)
  SG rate:                        12%
  SG contribution:                AUD [____]  (exclude sacrificed contributions)
  Fund receipt deadline (QE day + 7 business days): [____]
  Fund receipt confirmed:         [YES/NO -- clearing house receipt does NOT count]

PERSONAL CONTRIBUTIONS (SOLE TRADER)
  Personal contribution:          AUD [____]
  Valid s 290-170 notice given by deadline: [YES/NO]
  Acknowledged by fund:           [YES/NO]
  Classification:                 [Concessional / Non-concessional]
  Tax deduction claimed:          AUD [____]

CONTRIBUTION CAP CHECK
  Concessional cap:               AUD 32,500
  Total concessional contributions: AUD [____]
  Carry-forward available:        AUD [____]
  Remaining cap:                  AUD [____]
  Non-concessional cap:           AUD 130,000
  Total non-concessional:         AUD [____]

DIVISION 293
  Taxable income:                 AUD [____]
  Income additions (Rule 10):     AUD [____]  (itemise each component)
  Income subtractions (Rule 10):  AUD [____]  (itemise each component)
  Div 293 income subtotal:        AUD [____]
  Low-tax contributions:          AUD [____]  (Rule 10; reconcile to fund reports)
  Combined amount above $250,000: AUD [____]  (minimum zero)
  Div 293 tax (if applicable):    AUD [____]

REVIEWER FLAGS
  [List any Tier 2 flags]
```

### Section 8 -- Bank statement reading guide

#### How super payments appear on Australian bank statements (2026-27)

**Direct fund payments:**
- Description: Fund name (e.g., "AUSTRALIAN SUPER", "HOSTPLUS", "REST SUPER")
- Timing: Tracks the pay cycle -- weekly/fortnightly/monthly debits within days of each payday
- Amount: general-schedule SG is 12% of that payday's qualifying earnings per employee, or a personal contribution amount

**BPAY payments:**
- Description: "BPAY" + biller name or code
- Timing: Any time
- Amount: SG or personal contribution

**Clearing house payments:**
- Description: Commercial clearing house or payroll software name (SBSCH references only on pre-July-2026 statements)
- Timing: Within days of each payday
- Amount: Combined SG for all employees

**Key identification tips:**
1. Super fund names are the most reliable identifier
2. BPAY to a super fund shows biller code -- cross-reference with fund
3. Frequent small super debits aligned to paydays = payday super normal, not an anomaly
4. Quarterly-sized lumps after June 2026 (other than the final 28 July 2026 payment) = possible late-regime confusion; flag
5. Sole trader personal contributions look like any other fund payment -- context required
6. SGC payments go to ATO, not to the fund
7. "ATO SBSCH" on a statement dated after June 2026 = returned payment or misclassification; investigate


#### Key rates and thresholds (2026-27)

**Key rates and thresholds (2026-27)**  _(ATO key superannuation rates and thresholds; Building a Stronger and Fairer Super System Act 2026 Sch 4)_

| Item | Value | Movement at 1 Jul 2026 |
| --- | --- | --- |
| General SG rate | 12% | unchanged (terminal general rate since 1 Jul 2025) |
| Maximum contribution base (general schedule) | $270,830 (ANNUAL) | replaced quarterly $62,500 |
| Maximum SG per employee from one employer per year (general schedule) | $32,499.60 | new basis |
| Concessional cap | $32,500 | up from $30,000 |
| Non-concessional cap | $130,000 | up from $120,000 |
| Bring-forward (3 years, TSB < $1.84m) | $390,000 | up from $360,000 |
| General transfer balance cap | $2,100,000 | up from $2,000,000 |
| Carry-forward TSB threshold | $500,000 | unchanged (not indexed) |
| Div 293 threshold | $250,000 | unchanged (frozen) |
| Co-contribution max | $500 | unchanged (frozen) |
| Co-contribution lower threshold | $49,293 | up from $47,488 |
| Co-contribution upper threshold | $64,293 | up from $62,488 |
| LISTO threshold / max | $37,000 / $500 | unchanged for 2026-27; rises from 2027-28 (see LISTO below) |
| Spouse offset max / shade-out | $540 / $37,000-$40,000 | unchanged (frozen) |


#### LISTO (Low Income Super Tax Offset)

- **LISTO (Low Income Super Tax Offset)** — Adjusted taxable income <= $37,000: 15% of concessional contributions, max $500 (min $10). Paid directly into super fund by ATO. From 2027-28 the income threshold becomes the top of the second resident bracket ($45,000) and the maximum becomes that threshold x the SG charge percentage x 15% ($810 at 12%).  _(Building a Stronger and Fairer Super System Act 2026 Sch 4)_


#### Spouse contribution tax offset

- **Spouse contribution tax offset** — Max $540 (18% of $3,000). Full offset if spouse income <= $37,000; nil from $40,000. Spouse must have TSB below the general transfer balance cap and not exceed their non-concessional cap.

## Worked cases

### Section 4 -- Worked examples

Six classifications for a hypothetical Australian employer with 2 employees, fortnightly payroll, during 2026-27.

#### Example 1 -- Payday super contribution following a fortnightly pay run

**Input line:**
`24.07.2026 ; AUSTRALIAN SUPER ; DEBIT ; SUPER PPE 17/07 EMPLOYEE A ; -480.00 ; AUD`

**Reasoning:**
Matches "AUSTRALIAN SUPER" (pattern 3.1), so this is a candidate employee super contribution. The bank debit proves neither fund receipt nor the actual payday: "PPE 17/07" may identify the pay period end. Although $480 equals 12% of $4,000, the amount does not establish qualifying earnings. Obtain the payroll record, employee eligibility, actual payday and fund receipt confirmation, then apply the relevant Rule 3 deadline. Confirm the contribution's purpose and receipt before determining the employer's deduction and its income year.

**Classification:** EXCLUDE -- candidate employee super contribution. Amount, timeliness and deductibility remain unverified from this bank line alone.

#### Example 2 -- Personal voluntary super contribution (sole trader)

**Input line:**
`15.05.2027 ; BPAY HOSTPLUS ; DEBIT ; PERSONAL CONTRIBUTION ; -10,000.00 ; AUD`

**Reasoning:**
Matches "BPAY" + "HOSTPLUS" (pattern 3.2), suggesting a personal contribution. Confirm the contributor, fund receipt and income year. If the fund received $10,000 in 2026-27, a valid timely s 290-170 notice is acknowledged and all other deduction conditions are met, the deductible amount is a concessional contribution counted with all other concessional contributions against the applicable cap. If no deduction is claimed, an ordinary personal after-tax contribution is generally non-concessional. The bank line does not establish these facts or the fund's tax treatment.

**Classification:** EXCLUDE -- candidate personal super contribution. Return Needs Input for fund receipt, eligibility, notice and acknowledgement before asserting a deduction or cap position.

#### Example 3 -- Commercial clearing house payment (SBSCH is gone)

**Input line:**
`21.08.2026 ; SUPERCHOICE CLEARING ; DEBIT ; SUPER PPE 14/08 ALL EMPLOYEES ; -960.00 ; AUD`

**Reasoning:**
Matches the commercial clearing house pattern (3.3). "PPE 14/08" suggests a pay period end; obtain payroll records to identify the actual payday, employees and qualifying earnings. Apply the Rule 3 deadline to confirmed fund receipt. The clearing house debit alone cannot establish timeliness or the employer's deduction and its income year.

**Classification:** EXCLUDE -- candidate employee super contributions via a commercial clearing house. Confirm payroll allocation, fund receipt and deductibility.

#### Example 4 -- Annual maximum contribution base reached

**Input line:**
(no super debit present for Employee B for the 9 April 2027 payday)

**Reasoning:**
Employee B's year-to-date qualifying earnings passed $270,830 in March 2027 (large bonus in Q3). Under the ANNUAL maximum contribution base, once YTD qualifying earnings for 2026-27 reach $270,830, no further SG is required for the rest of the financial year. Maximum SG for the year = $32,499.60. Note front-loaded income exhausts the cap early -- this replaces the old per-quarter cap logic entirely.

**Classification:** No SG expected for Employee B for remaining 2026-27 paydays. Verify YTD qualifying earnings ledger supports the cutoff.

#### Example 5 -- Sole trader asking about self-SG

**Input line:**
No super fund debits found for the sole trader's own account.

**Reasoning:**
Sole traders have NO SG obligation to themselves. Drawings are not salary. If the sole trader wants super, they must make voluntary personal contributions.

**Classification:** No SG payment expected for sole trader's own account. Recommend voluntary contribution strategy.

#### Example 6 -- ATO liability payment with unverified allocation

**Input line:**
`28.10.2026 ; ATO ; DEBIT ; IAS SEP QTR ; -3,500.00 ; AUD`

**Reasoning:**
Matches "ATO" + "IAS" (pattern 3.6), suggesting an activity statement payment. Obtain the statement and ATO account allocation. An ATO debit may settle different liabilities, including an SG charge; the descriptor does not establish its allocation. Quarterly activity statement cycles continue independently of payday SG.

**Classification:** EXCLUDE -- candidate ATO liability payment. Return Needs Input for the liability allocation; do not count it as an eligible employee fund contribution or assert its tax treatment from the descriptor.

### Executable Case 1 -- Crossing the annual contribution base

Eligible adult employee, general schedule, 2026-27, one employer, no shortfall exemption certificate or higher award/agreement obligation. Verified YTD QE before this payday is $268,000 and current QE is $10,000. Earlier required SG of $32,160 has been paid correctly. Only $2,830 of this payday remains under the $270,830 base, giving $339.60 SG. Later QE from this employer has no further statutory minimum SG for the year. This does not cancel an earlier shortfall. [ATO annual base](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee); [SGAA s 10A(6)](https://www.legislation.gov.au/C2026C00272/latest/text).

```oa-check
name: General SG annual base crossing 2026-27
tolerance: 0.000001
inputs:
  annual_base: 270830
  prior_qe: 268000
  current_qe: 10000
  later_qe: 4000
  sg_percent: 12
steps:
  - remaining_base: max(0, annual_base - prior_qe)
  - current_sg: pct(min(current_qe, remaining_base), sg_percent)
  - prior_sg: pct(prior_qe, sg_percent)
  - year_sg: prior_sg + current_sg
  - later_sg: pct(min(later_qe, max(0, annual_base - prior_qe - current_qe)), sg_percent)
expected:
  remaining_base: 2830
  current_sg: 339.60
  prior_sg: 32160
  year_sg: 32499.60
  later_sg: 0
```

### Executable Case 2 -- Salary sacrifice does not satisfy SG

Eligible adult employee, general schedule, 2026-27, below the annual base and without an exemption certificate or higher obligation. The fortnight's $2,500 is verified QE before a $500 sacrifice to super; the sacrificed amount would otherwise be QE. Cash earnings before withholding are $2,000, SG is $300 and the scheduled fund contributions total $800. The $500 sacrifice cannot offset the $300 employer obligation. These are required amounts, not proof of fund receipt. [ATO salary sacrifice example](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings); [SGAA s 18A](https://www.legislation.gov.au/C2026C00272/latest/text).

```oa-check
name: Pre-sacrifice QE and separate employer SG 2026-27
tolerance: 0.000001
inputs:
  pre_sacrifice_qe: 2500
  sacrifice_to_super: 500
  sg_percent: 12
steps:
  - cash_before_withholding: pre_sacrifice_qe - sacrifice_to_super
  - employer_sg: pct(pre_sacrifice_qe, sg_percent)
  - scheduled_fund_total: employer_sg + sacrifice_to_super
  - shortfall_if_cash_base_used: employer_sg - pct(cash_before_withholding, sg_percent)
expected:
  cash_before_withholding: 2000
  employer_sg: 300
  scheduled_fund_total: 800
  shortfall_if_cash_base_used: 60
```

### Executable Case 3 -- Carry-forward balance boundary and expiry

For 2026-27, verified unused amounts in the preceding 5 years are $1,000 (2021-22), $2,000 (2022-23), $5,000 (2023-24), $10,000 (2024-25) and $15,000 (2025-26). An unused $9,000 from 2020-21 has expired and is excluded. With prior 30 June TSB of $499,999, the available cap is $65,500. At TSB of exactly $500,000, carry-forward is unavailable and the cap is $32,500. The arithmetic below compares those separately established eligibility scenarios; it does not determine TSB or unused balances. Unknown TSB or contribution records mean Needs Input. [ATO contribution caps and carry-forward](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps).

```oa-check
name: Carry-forward five-year window and strict TSB threshold 2026-27
tolerance: 0.000001
inputs:
  basic_cap: 32500
  unused_2021_22: 1000
  unused_2022_23: 2000
  unused_2023_24: 5000
  unused_2024_25: 10000
  unused_2025_26: 15000
steps:
  - eligible_unused: unused_2021_22 + unused_2022_23 + unused_2023_24 + unused_2024_25 + unused_2025_26
  - cap_if_tsb_below_threshold: basic_cap + eligible_unused
  - cap_if_tsb_at_threshold: basic_cap
expected:
  eligible_unused: 33000
  cap_if_tsb_below_threshold: 65500
  cap_if_tsb_at_threshold: 32500
```

### Executable Case 4 -- Carry-forward contributions still count for Division 293

Ordinary accumulation fund, 2026-27, no defined benefit, constitutionally protected fund, excess contributions or discretionary reallocation. The verified Division 293 components are taxable income $225,000, reportable fringe benefits $10,000, net financial investment loss $3,000, net rental property loss $2,000, nil family trust distribution tax amount, taxed super lump sum elements with a zero tax rate $1,000 and assessable FHSS released amount $4,000. Division 293 income is $235,000. Fund-reported concessional contributions of $55,000 are within the verified $65,500 carry-forward cap, but **all $55,000** count for Division 293. The taxable amount is $40,000 and additional tax is $6,000. As a separate boundary scenario, Division 293 income of $195,000 plus the same contributions equals $250,000, giving nil additional tax. [ATO Division 293 calculation and income components](https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/caps-limits-and-tax-on-super-contributions/division-293-tax-on-concessional-contributions-by-high-income-earners).

```oa-check
name: Division 293 full income adjustments and carry-forward contributions 2026-27
tolerance: 0.000001
inputs:
  taxable_income: 225000
  reportable_fringe_benefits: 10000
  net_financial_investment_loss: 3000
  net_rental_property_loss: 2000
  zero_rate_super_lump_sum: 1000
  assessable_fhss_release: 4000
  division_293_contributions: 55000
  threshold: 250000
  tax_percent: 15
  boundary_income: 195000
steps:
  - division_293_income: taxable_income + reportable_fringe_benefits + net_financial_investment_loss + net_rental_property_loss - zero_rate_super_lump_sum - assessable_fhss_release
  - taxable_contributions: min(division_293_contributions, max(0, division_293_income + division_293_contributions - threshold))
  - division_293_tax: pct(taxable_contributions, tax_percent)
  - boundary_tax: pct(min(division_293_contributions, max(0, boundary_income + division_293_contributions - threshold)), tax_percent)
expected:
  division_293_income: 235000
  taxable_contributions: 40000
  division_293_tax: 6000
  boundary_tax: 0
```

### Executable Case 5 -- Labour part of a s 12(3) contractor's payment

The reviewer has confirmed that each worker is an employee only under SGAA s 12(3) (T2-1); both are GST-registered, below the annual base and without an exemption certificate. The figures are draft SGD 2026/D1's own examples. Bill (Example 2, [24] to [28]) is paid $4,700 including GST for a month's loading: an itemised $3,900 for labour (150 hours at $26) and $800 for hiring his forklift. The forklift hire and the one-eleventh GST in the labour amount are not in respect of his labour, so his QE is $3,545.45 and SG at 12% is $425.45 to the cent. Betty (Example 3, [29] to [32]) is paid $2,400 including GST a week for support work and a software licence, with no split in the contract; a documented reasonable market value of her labour is $2,000 including GST, so her weekly QE is $1,818.18 and the $400 for the licence is not QE. The determination is a draft. [SGAA s 10A(1)(d)](https://www.legislation.gov.au/C2004A04402/latest/text); [draft SGD 2026/D1](https://www.ato.gov.au/law/view/document?DocID=DSD/SGD2026D1/NAT/ATO/00001).

```oa-check
name: Labour part of s 12(3) contractor payments under draft SGD 2026/D1, 2026-27
tolerance: 0.01
inputs:
  bill_payment_incl_gst: 4700
  bill_forklift_hire_incl_gst: 800
  bill_hours: 150
  bill_hourly_rate_incl_gst: 26
  betty_payment_incl_gst: 2400
  betty_labour_market_value_incl_gst: 2000
  sg_percent: 12
steps:
  - bill_labour_incl_gst: bill_hours * bill_hourly_rate_incl_gst
  - bill_unexplained: bill_payment_incl_gst - bill_forklift_hire_incl_gst - bill_labour_incl_gst
  - bill_gst_on_labour: bill_labour_incl_gst / 11
  - bill_qe: bill_labour_incl_gst - bill_gst_on_labour
  - bill_sg: pct(bill_qe, sg_percent)
  - betty_qe: betty_labour_market_value_incl_gst * 10 / 11
  - betty_licence_part: betty_payment_incl_gst - betty_labour_market_value_incl_gst
expected:
  bill_labour_incl_gst: 3900
  bill_unexplained: 0
  bill_gst_on_labour: 354.55
  bill_qe: 3545.45
  bill_sg: 425.45
  betty_qe: 1818.18
  betty_licence_part: 400
```

## When to refuse or refer

Stop the affected calculation or action where a fact, source condition or scope requirement in this guide is unresolved. Return Needs Input or refer the unresolved position for qualified review.


#### Prohibitions

- NEVER apply the general SG formulas or bases to a Norfolk Island arrangement without checking its separate rules
- NEVER tell a sole trader they must pay SG to themselves
- NEVER apply quarterly due dates (28 Oct/Jan/Apr/Jul) to earnings paid from 1 July 2026
- NEVER treat clearing house receipt as fund receipt for the on-time test
- NEVER apply the quarterly maximum contribution base to 2026-27 earnings (annual $270,830 YTD basis applies)
- NEVER reference the ATO SBSCH as an available payment channel (closed permanently 1 July 2026)
- NEVER call the new-regime SGC non-deductible (that rule died with the quarterly regime; old-regime SGC stays non-deductible)
- Require a valid, timely s 290-170 notice and the fund's acknowledgement before allowing a deduction claim
- NEVER apply carry-forward if TSB >= $500,000
- NEVER present figures as definitive
- NEVER compute SGC amounts without escalating
- NEVER advise on defined benefit or constitutionally protected funds


### Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, CA, tax agent, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

This guide is maintained in the [ryanduguid/openaccountants fork](https://github.com/ryanduguid/openaccountants). Check its quality tier, recorded review status and cited primary sources for the requested period. The upstream website does not publish or verify this fork's changes.

> Contributed by Ryan Duguid.



## Completion checklist



#### Test suite

**Test 1:** Employee qualifying earnings $4,000, fortnightly payday, 2026-27. -> SG = $480.00 per payday, fund receipt within 7 business days.

**Test 2:** Employee YTD qualifying earnings $268,000 before a $10,000 payday in March 2027. -> Crossing payday SG = 12% x min($10,000, $270,830 - $268,000) = 12% x $2,830 = $339.60. All later 2026-27 paydays: $0. Year SG total = exactly $32,499.60.

**Test 3:** Sole trader's fund receives $25,000 in 2026-27; all other deduction conditions are satisfied, a valid s 290-170 notice is given on time and acknowledgement is received before claiming. No other concessional contributions. -> $25,000 concessional. Deduction $25,000. Within $32,500 cap.

**Test 4:** Taxable income $260,000, low-tax contributions $30,000, no other income adjustments. -> Combined amount $290,000. Div 293 tax = 15% x $30,000 = $4,500. With $210,000 taxable income, $20,000 reportable fringe benefits and the same contributions, tax is $1,500 (Rule 10).

**Test 5:** Verified TSB at 30 June 2026 is $400,000. Verified unused cap: $5,000 (2023-24) + $10,000 (2024-25) + $15,000 (2025-26), with no other unused amounts. -> Available 2026-27 cap = $32,500 + $30,000 = $62,500.

**Test 6:** For 2026-27, co-contribution income $45,000 and eligible personal non-concessional contribution $1,000 received by the fund; all other applicable co-contribution conditions have been separately verified. -> Co-contribution = $500 (income below $49,293 lower threshold). Income and contribution amount alone do not establish eligibility.

**Test 7:** Eligible spouse contribution of $5,000, spouse offset income $36,000 and prior 30 June spouse TSB $300,000; all other applicable spouse-offset conditions have been separately verified. -> Offset = $540. These figures alone do not establish eligibility.

**Test 8:** Sole trader asks about SG to self. -> $0. No obligation. Advise voluntary contributions.

**Test 9:** Payday Friday 4 Sep 2026; contribution received by fund Wednesday 16 Sep 2026 (8 business days). -> LATE. ATO-assessed SGC per Rule 11; new-regime SGC deductible.

**Test 10:** New employee starts, first payday 10 Jul 2026, no fund details yet. -> First eligible contribution due within 20 business days of the QE day; subsequent contributions normally have 7 business days, subject to the overlapping-deadline rule in Rule 3.

**Test 11:** Employee aged 17 works exactly 30 hours in one week and 31 in the next. -> The first week fails the SG hours test; the second meets it. Check separate award or agreement obligations and the qualifying earnings attributable to each week.

**Test 12:** Only the bank debit in Example 1 is available. -> Candidate super contribution; actual payday, qualifying earnings, fund receipt, timeliness and deduction remain unverified.

**Test 13:** Fortnightly earnings $2,500, of which $500 is sacrificed to super. -> QE $2,500. SG = 12% x $2,500 = $300, in addition to the $500; the $500 does not count toward the $300.

**Test 14:** Weekly-paid employee receives a final bonus on Monday 7 Dec 2026, and no regular payday follows. -> No out-of-cycle extension. Fund receipt by Wednesday 16 Dec 2026 (7 business days).

**Test 15:** An existing employee adds a fund, but the records do not establish a qualifying first-contribution event or that eligible contributions to another fund have ceased. -> Do not grant 20 business days from the new fund description alone. Obtain the facts, check all applicable extensions and use Rule 3; an unsupported extension must not certify a late contribution as on time.

## Sources

| Source | URL | Read on |
|---|---|---|
| SGAA 1992, compilation 78 (C2026C00272), selected ss 10A, 12, 18A and 18C | <https://www.legislation.gov.au/C2026C00272/latest/text> | 2026-11-02; QE categories, annual-base crossing, sacrificed contribution exclusion and selected deadline extensions |
| ATO SG rates and bases | <https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee> | 2026-11-02; selected general/Norfolk rates and annual/legacy base rows |
| ATO contribution caps | <https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps> | 2026-11-02; selected concessional cap and carry-forward sections |
| Retained citation | <https://www.ato.gov.au/law/view/document?docid=PAC/19970038/290-170> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://business.gov.au/finance/superannuation> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.ato.gov.au/law/view/print?DocID=PAC%2F19920111%2F12&PiT=99991231235958> | Not re-read for this format update; see retained provenance |
| ATO qualifying earnings | <https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings> | 2026-11-02; selected QE categories, double counting and salary sacrifice sections |
| Retained citation | <https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super> | Not re-read for this format update; see retained provenance |
| ATO payday deadlines | <https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super> | 2026-11-02; selected fund receipt, business-day and extension rules |
| Retained citation | <https://www.ato.gov.au/businesses-and-organisations/super-for-employers/managing-superstream/how-payday-super-affects-smsfs> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7554> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://parlinfo.aph.gov.au/parlInfo/download/legislation/ems/r7554_ems_5ddf5ef5-1ba9-465d-8a20-6eedde8537f6/upload_pdf/JC019191.pdf;fileType=application%2Fpdf> | Not re-read for this format update; see retained provenance |
| ATO Division 293 | <https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/caps-limits-and-tax-on-super-contributions/division-293-tax-on-concessional-contributions-by-high-income-earners> | 2026-11-02; selected income components, contributions and threshold calculation |
| Retained citation | <https://www.legislation.gov.au/C2026A00008/asmade/text> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/super-from-your-employer/super-guarantee-opt-out-for-high-income-earners-with-multiple-employers> | Not re-read for this format update; see retained provenance |
| Retained citation | <https://www.ato.gov.au/law/view/document?docid=COG/PCG20261/NAT/ATO/00001> | Not re-read for this format update; see retained provenance |
| SGAA 1992, compilation 78 (C2026C00272), ss 10A(1)(d), 12(1), 12(3), 12(11) and 17A(2) | <https://www.legislation.gov.au/C2004A04402/latest/text> | 2026-11-19; s 12(3) and s 12(11) text, s 10A(1)(d) QE limb, charge percentage 12 |
| TR 2023/4 (consolidated 11 December 2024), [5A] and Appendix 2 [94] to [112] | <https://www.ato.gov.au/law/view/document?docid=TXR/TR20234/NAT/ATO/00001> | 2026-11-19; s 12(3) elements, individual capacity, delegation, results, equipment and labour hire |
| Draft SGD 2026/D1 (2 September 2026), [16] to [19], [24] to [32] and [37] | <https://www.ato.gov.au/law/view/document?DocID=DSD/SGD2026D1/NAT/ATO/00001> | 2026-11-19; still a draft, comments closed 2 October 2026; non-labour items, market value method, Examples 2 and 3 |
| Draft SGR 2026/D1 | <https://www.ato.gov.au/law/view/document?DocID=DSG/SGR2026D1/NAT/ATO/00001> | 2026-11-19; status only: still a draft for comment |

### Section 10 -- Reference material

#### Primary sources (figures verified 1 August 2026; Division 296, LISTO and onboarding rules checked against the Acts on 11 October 2026)

**Primary sources**

| Topic | Source |
| --- | --- |
| SG rate, MCB tables | ato.gov.au -- Key superannuation rates and thresholds: Super guarantee (Tables 21, 23, 24) |
| Payday super deadlines, business-day definition, exceptions | ato.gov.au -- Payment deadlines for payday super (QC 105846) |
| Annual MCB mechanics and formula | ato.gov.au -- Maximum contributions base (QC 105844) |
| Redesigned SGC components, deductibility, penalties | ato.gov.au -- What happens if you don't pay super correctly (payday super) + About payday super (QC 105838) |
| Contribution caps | ato.gov.au -- Contributions caps (QC 18123) |
| Transfer balance cap | ato.gov.au -- General transfer balance cap 2026-27 (SMSF newsroom) |
| Co-contribution thresholds | ato.gov.au -- Government contributions (Table 25) |
| SBSCH closure | ato.gov.au -- The SBSCH has closed permanently (QC 107658) |
| Legislation | Treasury Laws Amendment (Payday Superannuation) Act 2025 (No. 57/2025); Superannuation Guarantee Charge Amendment Act 2025 (No. 58/2025); F2026L00133 |
| First-year compliance | [PCG 2026/1](https://www.ato.gov.au/law/view/document?docid=COG/PCG20261/NAT/ATO/00001) (paragraphs 11 to 13 and 19 checked 31 October 2026) |
| Qualifying earnings and salary sacrifice | ato.gov.au -- [What payments are qualifying earnings](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings); [About Payday Super](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super) (checked 31 October 2026) |
| Out-of-cycle limits, recommenced workers | ato.gov.au -- [Payment deadlines for Payday Super](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super) (checked 31 October 2026) |
| SMSF allocation period | ato.gov.au -- [How Payday Super affects SMSFs](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/managing-superstream/how-payday-super-affects-smsfs) (checked 31 October 2026) |
| Shortfall exemption certificate | ato.gov.au -- [Super guarantee opt out](https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/super-from-your-employer/super-guarantee-opt-out-for-high-income-earners-with-multiple-employers) (checked 31 October 2026) |
| Schedule 6 Bill note | [APH, Bill r7554](https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/Bills_Search_Results/Result?bId=r7554); [Explanatory memorandum](https://parlinfo.aph.gov.au/parlInfo/download/legislation/ems/r7554_ems_5ddf5ef5-1ba9-465d-8a20-6eedde8537f6/upload_pdf/JC019191.pdf;fileType=application%2Fpdf) (checked 31 October 2026) |

Five executable cases cover the selected annual-base, salary-sacrifice, carry-forward, Division 293 and s 12(3) labour-part calculations. Their eligibility facts are stipulated; arithmetic checks do not verify client records, fund receipt or legal entitlement.

Not yet confirmed: a complete page-level source/read-date audit and independent legal review of the whole guide. Existing dates and qualifications retain their original scope.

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
