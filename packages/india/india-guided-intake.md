---
name: in-freelance-intake
description: "Prepare a redacted structured intake for India-resident self-employed individuals and sole proprietors. Confirm the tax period, scope, income and evidence before handing supported FY 2025-26 inputs to the India return assembly workflow."
version: 0.2
jurisdiction: IN
category: orchestrator
tax_year: 2025
last_updated: 2026-12-04
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# IN Freelance Intake

Prepare a structured intake for ordinarily resident self-employed individuals and sole proprietors. Confirm the period and scope, work from redacted evidence, ask about gaps and hand off to `in-return-assembly`. The intake screens eligibility. The content skills calculate tax and validate credits, and the assembler reconciles their outputs for practitioner review.

## Period and eligibility sources

- **Return period.** Income for FY 2025-26 is reported for AY 2026-27 under the Income-tax Act, 1961. The Income-tax Act, 2025 applies from 1 April 2026, with Tax Year 2026-27 separate from AY 2026-27. This intake's completed-return handoff covers the former Act's FY 2025-26 workflow. For the new tax year, hold the handoff until the applicable forms and producer and assembly workflow are verified for that period. [Income Tax Department return and transition guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns).
- **Specified professions.** For FY 2025-26, section 44ADA applies to eligible resident individuals or non-LLP partnership firms in a specified profession. The gross receipts ceiling is INR 50 lakh, or INR 75 lakh if cash receipts are at most 5% of gross receipts. Specified non-account-payee cheques and drafts count as cash. Use 50% of gross receipts or higher profit claimed. Sections 30–38 deductions are treated as already allowed. [Income-tax Act, 1961, section 44ADA](https://www.incometaxindia.gov.in/hi/w/section-44ada-8).
- **Eligible businesses.** For FY 2025-26, section 44AD covers eligible resident individuals, Hindu undivided families and firms other than LLPs. This intake handles only individuals. Screen out section 44AA(1) professions, agency business, commission or brokerage income, section 44AE goods carriage business and claims for the deductions excluded in the section 44AD definition. Turnover or gross receipts may be up to INR 2 crore, or INR 3 crore if cash received during the year is at most 5% of turnover or gross receipts. Count cheques and bank drafts that are not account payee as cash. [Section 44AD](https://wm.incometaxindia.gov.in/w/section-44ad-31).
- **Business profit.** For FY 2025-26, apply 6% to the part of eligible turnover or receipts collected during the year or before the section 139(1) due date by account payee cheque or bank draft, bank electronic clearing or another prescribed electronic mode. Apply 8% to the balance. Use higher profit if claimed. Sections 30–38 deductions are already allowed. Carry forward asset values as if depreciation had been allowed. Record dates and methods separately for the ceiling and profit tests. [Section 44AD](https://wm.incometaxindia.gov.in/w/section-44ad-31) · [Notified ITR-4, schedules E1–E4](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf#page=9).
- **Departure from section 44AD.** For AY 2026-27, obtain the earlier declarations. If the taxpayer used section 44AD and declared outside subsection (1) in any of the next 5 assessment years, the exclusion runs for the 5 assessment years after the departure year. Where subsection (4) applies and total income exceeds the applicable maximum exempt amount, require books and audit. For a section 44ADA professional claiming below the deemed profit, apply the total income test for books and audit separately. The business exclusion period belongs to section 44AD. [Section 44AD](https://wm.incometaxindia.gov.in/w/section-44ad-31) · [Section 44ADA(4)](https://www.incometaxindia.gov.in/hi/w/section-44ada-8) · [Section 44AB and the proviso effective from 1 April 2024](https://www.incometaxindia.gov.in/documents/20117/11892059/Section%2B-%2B44AB_en_8cf1cc.pdf/2d0c4085-9682-5576-ee00-23985588b899?t=1765997029192&version=1.0#page=1).
- **Basic exemption for the income test.** For AY 2026-27, use the confirmed regime and the resident individual’s age band for FY 2025-26. The ordinary nil band under section 115BAC is INR 4 lakh at all ages. Under the old regime it is INR 2.5 lakh below 60, INR 3 lakh if aged 60 or more at any time in the year but under 80 throughout, and INR 5 lakh if aged 80 or more at any time in the year. Test whether total income exceeds the applicable amount. Keep rebates, special rates and independent audit or filing triggers separate. Record the band only. [Finance Act 2026, section 2 and First Schedule Part I A](https://www.incometaxindia.gov.in/documents/d/guest/finance-act-2026-pdf-1#page=80) and [Department tables for AY 2026-27](https://www.incometax.gov.in/iec/foportal/help/individual-business-profession).
- **Other audit tests.** For FY 2025-26, ordinary section 44AB thresholds are business turnover, sales or gross receipts over INR 1 crore and professional receipts over INR 50 lakh. Substitute INR 10 crore for the business limit only if cash is at most 5% of all receipts and separately at most 5% of all payments during the year. Count non-account-payee cheques and bank drafts as cash on both sides. Check all audit triggers and the exception for declarations under section 44AD(1) or 44ADA(1). For lower profit, leave ITR-4, check the statutory conditions and reconcile the form’s audit warning with the practitioner before proceeding. [Section 44AB and the proviso effective from 1 April 2024](https://www.incometaxindia.gov.in/documents/20117/11892059/Section%2B-%2B44AB_en_8cf1cc.pdf/2d0c4085-9682-5576-ee00-23985588b899?t=1765997029192&version=1.0#page=1) · [Notified ITR-4, schedules E1–E4](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf#page=9).
- **Return form.** For AY 2026-27, screen a resident and ordinarily resident individual for optional ITR-4 only with qualifying presumptive income and total income up to INR 50 lakh. Check all other income and exclusions. For example, section 112A gains may be up to INR 1.25 lakh. Short-term gains, foreign assets, foreign account signing authority, foreign-source income, directorship, unlisted equity holdings during the year or losses brought forward or to carry forward can rule it out. Check ITR-3 for an individual with business or professional income outside the simpler forms. [Notified ITR-4](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf#page=5) · [Department guidance for AY 2026-27](https://www.incometax.gov.in/iec/foportal/help/individual-business-profession).
- **Regime choice.** For AY 2026-27, check prior elections before comparing regimes. A business or professional taxpayer first opting out of the default regime files Form 10-IEA by the section 139(1) due date. Record any continuing choice. Re-entry into the default regime is available once in a later assessment year using that form by the applicable due date. Check the earlier years and acknowledgements in A23. [Department guidance for AY 2026-27](https://www.incometax.gov.in/iec/foportal/help/individual-business-profession) · [ITR-4, A23](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf#page=6).
- **New tax year intake only.** For Tax Year 2026-27, collect activity, mode, timing, earlier declarations, elections and actual profit separately. Check section 58 table items 1 and 3 for business and professional presumptive income, including the item 1 exit rule. Refer any lower profit to the practitioner to check both sections 58 and 63. Rule 136 puts the section 202(4) choice or withdrawal in the section 263(1) return. Hold this year out of the FY 2025-26 assembly. [Sections 58 and 63](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=104) · [Audit table](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=113) · [Section 202(4)](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf#page=266) · [Rule 136](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf#page=104).
- **Annual records and payment evidence.** From AY 2023-24, Form 26AS shows TDS and TCS records. Use the applicable AIS and separate paid challans for advance or self-assessment tax and reconcile amounts and dates with the underlying evidence. Legacy Form 26QB is for immovable-property TDS. For Tax Year 2026-27, verify the applicable Form 168 annual tax statement under Rule 245. [Department AIS FAQ](https://www.incometax.gov.in/iec/foportal/ais-faq) · [Challan manual](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/create-challan-pan-login-UM) · [Annual tax statement service](https://www.incometaxindia.gov.in/tax-services/process-annual-tax-statement-e-filing-form-26as-form-168).
- **GST scope and registration.** For supplies in FY 2025-26, screen registration using the applicable CGST Act sections 22–24, business location, supply types, aggregate turnover and notifications and exceptions. A fee, GST label or incoming foreign payment alone establishes neither registration nor any export treatment. Confirm applicability with the GST producer. [CGST Act, sections 22–24](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf#page=49) · [Notification 10/2017, Integrated Tax](https://cbic-gst.gov.in/hindi/pdf/integrated-tax/10_2017_IT.pdf).
- **GST service threshold.** For an ordinary taxable service supplier in FY 2025-26, check the state or territory from which the supply is made. The section 22 turnover trigger is above INR 20 lakh, or above INR 10 lakh for Manipur, Mizoram, Nagaland and Tripura. Compute aggregate turnover across India for the same PAN. Count taxable and exempt outward supplies, exports and inter-state supplies once each. Exclude inward supplies taxable under reverse charge, GST and cess. Check other triggers and exemptions even at or below the limit. [CGST Act, section 2(6)](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf#page=4), [section 22](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf#page=49) and [CBIC service thresholds](https://cbic-gst.gov.in/pdf/01062019-GST-An-Update.pdf#page=12).
- **Inter-state services.** In FY 2025-26, supplying taxable services across state lines alone does not compel registration within the applicable turnover limit. Test the conditions of [Integrated Tax Notification 10/2017](https://cbic-gst.gov.in/hindi/pdf/integrated-tax/10_2017_IT.pdf) as amended from 1 February 2019 by [Notification 03/2019, archived 15 July 2022](https://web.archive.org/web/20220715180601id_/https://cbic-gst.gov.in/pdf/integrated-tax/notfctn-3-2019-igst-english.pdf). Check other compulsory routes and any overriding notified exemption separately. Confirm the goods or mixed supply position before using any different limit. [GST Council registration guidance](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Registration_under_GST_Law_new.pdf#page=2) and [Finance Act 2023, section 140 amending section 23(2)](https://www.gstcouncil.gov.in/sites/default/files/2024-04/finance_act_of_2023.pdf#page=3).
- **PAN status.** For the AY 2026-27 workflow, verify operability and any applicable Aadhaar-linking exception before completing the return package. Where linkage is required and PAN has become inoperative, confirm the applicable consequences using Rule 114AAA and the current Department guidance. Ask for status only. [Income Tax Department linkage FAQ](https://www.incometax.gov.in/iec/foportal/help/e-filing-link-aadhaar-faq) · [CBDT Circular 03/2023](https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-02/Circular-03-2023%201.pdf).
- **Inoperative PAN and higher withholding.** For FY 2025-26, check the payer’s or collector’s exposure under sections 206AA and 206CC. Where Aadhaar linkage restores operability, the [CBDT relief in Circular 9/2025, paragraphs 3 and 4](https://www.incometaxindia.gov.in/documents/20117/6507196/Circular-9-2025.pdf/c93e8e33-6029-c652-9fe7-abc9f8b021cd?t=1762868920211) applies to amounts paid or credited from 1 April through 31 July 2025 if PAN became operative by 30 September 2025. For amounts paid or credited from 1 August 2025 in that year, the deadline is two months from the end of the payment or credit month. Other deduction and collection rules continue. Record the relevant dates and redacted tax evidence. Check separate taxpayer consequences under [Circular 3/2023](https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-02/Circular-03-2023%201.pdf).

## Section 1 -- The opening

Confirm the period, the requested outputs and consent to prepare them. Explain that a qualified practitioner must review the result before filing. Ask the eligibility questions together, using `ask_user_input_v0` when available. A person or their authorised practitioner retrieves and redacts the required records. Request only the facts and extracts needed for the scoped work. Keep passwords, codes, unredacted identifiers, account details, identity documents and full bank or tax statements outside the intake and outputs.

## Section 2 -- Refusal sweep

1. Is the person an ordinarily resident Indian individual for the confirmed period? If uncertain, obtain the relevant residence history and resolve the domestic test with the applicable guidance. A day count in the current period alone cannot establish ordinary residence. Refer RNOR, non-resident or unresolved residence cases for specialist review.
2. Is the person self-employed in their own capacity or as a sole proprietor? Route HUFs, firms, LLPs and companies to their respective workflows.
3. What are the actual supplies or services? Record professional, trading or mixed activity, any foreign transactions and the facts needed for the producer's eligibility checks. Separate streams where required and avoid inferring a specified profession from the word 'freelance'.

Once the first checks pass, confirm PAN status or applicable exception, missing or inoperative status as a hold, GST registration type and relevant age band. Confirm registration and filing from redacted evidence where needed. Use the age band, regime and period for the income test. Keep any inoperative PAN hold on the handoff whilst checking payer relief separately.

## Section 3 -- Intake evidence

Ask for redacted totals or extracts for the relevant period. Request only applicable categories.

- Receipts by activity, customer reference, payment mode and any overseas supply, with expense and capital items where needed.
- Form 26AS entries, relevant AIS information, applicable TDS certificates and separately recorded advance or self-assessment payments. Use dates, amounts and redacted references.
- GST registration and period summaries, outward supplies, input credits and liability or payment records when applicable.
- Prior return form, reported position, election, any carry-forward and depreciation balances, and relevant notices. Record status, date and amount, using a pseudonymous reference where a record needs joining.
- Relevant deduction or professional-tax amounts, any use split, and supporting dates if the producer needs them.

Continue with a partial intake when the evidence allows independent work. Request specific missing inputs and carry unresolved case, eligibility and output requirements forward as holds. Keep portal access, verification, case identifiers and payment with the taxpayer or their authorised reviewer.

## Section 4 -- The inference pass

For each activity build a short reconciliation. Start with invoiced fees. Show opening and closing unpaid items, taxes, amounts withheld, reversals and timing differences. Explain how gross fees tie to deposits and credits. Retain the reasons for unresolved differences.

Reconcile bills and recorded receipts to payment and GST summaries, taking timing, non-income deposits, reversals and GST adjustments into account. Track payment modes and related eligibility evidence separately. Confirm receivable, actual profit and expense inputs with the income-tax producer.

List apparent TDS/TCS claims and taxable income matches by redacted reference. Reconcile credits and payment allocations with the applicable content skills. A variance can arise from timing, classification or incomplete information. Hold affected results until the evidence settles it.

Record relevant GST outward classifications, reverse charge, input tax credit and prior returns for the GST producer. Ask for underlying evidence of any export or exemption. Record prior tax regimes, prior presumptive positions, losses and asset balances for the income-tax producer. Reconcile statutory cash to the form’s cash and other-mode fields. Check the dates behind E1a. Flag any difference that changes the ceiling or rate and hold the form until the practitioner resolves it.

## Section 5 -- The confirmation

Use one row per issue with the figure, period, source reference, proposed treatment and any decision needed. For example, ask for the mode and date of one unmatched receipt without requesting the full statement again.

Show receipts, expense categories, filing or election facts already established, credits and payments as separate items. State sources and gaps in the summary. Ask the person to correct the facts before passing them to a producer.

- **Professional receipts example.** For FY 2025-26 (AY 2026-27), assume a resident sole proprietor in a specified profession receives INR 38 lakh, including INR 1.5 lakh in cash after classifying all payment modes. The cash share is 3.95% and total receipts already fall below the ordinary INR 50 lakh ceiling. At the 50% presumptive figure, section 44ADA gives INR 19 lakh of professional income before other income and tax. Check eligibility, any audit requirement, the return form, credits and GST separately. [Income-tax Act, 1961, section 44ADA(1)](https://www.incometaxindia.gov.in/hi/w/section-44ada-8).

- **Business receipts example.** For FY 2025-26 assume an eligible trader has INR 40 lakh turnover. The trader receives INR 30 lakh by qualifying bank transfer during the year, INR 2 lakh in cash and the remaining INR 8 lakh by bank transfer after the applicable return due date. At the statutory percentages, INR 1.8 lakh on the timely bank receipts plus INR 0.8 lakh on the balance gives INR 2.6 lakh before any higher claim. The cash share for the turnover ceiling is 5%. Keep both rate calculations for review. [Section 44AD](https://wm.incometaxindia.gov.in/w/section-44ad-31) · [Notified ITR-4, schedules E1–E4](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf#page=9).

## Section 6 -- Gap filling

Ask about unresolved regime choice and prior elections, presumptive eligibility or actual profit, documented deductions, other income, business-use estimates and any unresolved credibility or audit issue. Route unsupported receipts and outgoings as open facts. Check whether a producer can compare treatments before using the comparison or a requested selection.

For business use of premises and equipment, request the cost, use and time allocation needed by the expense or capital producer. Keep the method, legal basis, evidence and reviewer approval open where uncertain.

## Section 7 -- The final handoff

Summarise confirmed facts, consent, limited scope and outstanding evidence. For each producer record the period, inputs, outstanding checks and outputs it can support. Where records disagree or the producer uses a different period, hold the affected calculation and any settlement that depends on it. Hand off to `in-return-assembly` with the structured intake for FY 2025-26 only after its scope checks pass. The assembler uses `india-gst`, `in-income-tax`, `in-advance-tax` and `in-tds-freelance` for supported preparation and returns the working paper, brief and filing actions for practitioner review.

## Section 8 -- Structured intake package (internal format)

Keep the fields below. Leave identifying fields blank. The reviewer keeps the identifiers separately. Use a synthetic reference for any join. Keep the agreed field types when reporting confirmed facts. For example, use `new` or `old` for the regime, `44ADA`, `44AD` or `none` for the method and `ITR-3` or `ITR-4` for a supported return. Supply breakdowns, payments and schedules as lists and credits by section as a mapping. Use `null` for unknown or inapplicable values and explain each in `open_flags` with its source, reason and affected output. Record zero, false or an empty collection only when established. Keep the mode and date split in `client_breakdown`. Record the basis of any percentage. Use gross fees before withholding when reconciling client totals. For mixed rates, carry both bases, rates and amounts there and flag the single percentage as inapplicable. Keep self-assessment payments, TCS, election dates and exceptions separately in the supporting record. If the consumer needs a value or cannot accept the representation, withhold that handoff until resolved.

```json
{
  "jurisdiction": "IN",
  "financial_year": "2025-26",
  "assessment_year": "2026-27",
  "taxpayer": {
    "name": null,
    "age": null,
    "age_category": null,
    "residency": null,
    "pan": null,
    "aadhaar_linked": null,
    "gstin": null,
    "gst_registration_type": null,
    "nature_of_profession": null,
    "entity_type": null
  },
  "regime": {
    "tax_regime": null,
    "presumptive": null,
    "presumptive_section": null,
    "itr_form": null
  },
  "income": {
    "gross_receipts": null,
    "digital_receipts": null,
    "cash_receipts": null,
    "digital_percentage": null,
    "deemed_profit_percentage": null,
    "deemed_profit": null,
    "other_income": null,
    "client_breakdown": null
  },
  "expenses": {
    "fully_deductible": null,
    "mixed_use": null,
    "blocked": null,
    "capital_items": null,
    "total_actual_expenses": null
  },
  "gst": {
    "gstr3b_filed": null,
    "gstr1_filed": null,
    "output_gst_collected": null,
    "itc_claimed": null,
    "gst_cash_paid": null,
    "reverse_charge_liability": null,
    "export_services": null
  },
  "tds": {
    "tds_credits": null,
    "total_tds": null,
    "tds_by_section": {}
  },
  "advance_tax": {
    "payments": null,
    "total_advance_tax_paid": null
  },
  "deductions_old_regime": {
    "section_80c": null,
    "section_80d": null,
    "section_80ccd_1b": null,
    "section_80ccd_2": null,
    "professional_tax": null,
    "other_deductions": null
  },
  "prior_year": {
    "itr_form_filed": null,
    "total_income": null,
    "tax_liability": null,
    "regime_used": null,
    "presumptive_used": null,
    "carry_forward_losses": null,
    "depreciation_schedule": null
  },
  "home_office": {
    "qualifies": null,
    "percentage": null,
    "method": null
  },
  "private_use": {
    "phone_business_pct": null,
    "internet_business_pct": null
  },
  "open_flags": [],
  "refusals_triggered": [],
  "documents_received": []
}
```

## Section 9 -- Refusal handling

If the period, residence or entity is outside scope, stop the return and record the reason in `refusals_triggered`. If evidence is missing, list the specific gap and hold dependent outputs. Reopen the scope check if later evidence changes an answer. Identify the affected return or output and the practitioner required. Independently supported work may continue only where the dependency is separable and the scope is stated.

## Section 10 -- Self-checks

- **IN1 and IN2.** Batch independent scope questions and confirm the period and legal structure before the evidence request.
- **IN3 and IN4.** Request the minimum redacted evidence. Reconcile it and show the summary before gap filling.
- **IN5 and IN6.** Ask only about gaps and record unresolved conditions and their affected outputs.
- **IN7 and IN8.** Hand off supported inputs to `in-return-assembly` and retain practitioner review before filing.
- **IN9 and IN10.** Apply confirmed refusals and continue any separable supported work within scope.
- **IN11 and IN12.** Keep the intake compact and carry forward the confirmed or unresolved regime, method and form conditions.

## Section 11 -- Intake pacing

Batch the scope and evidence questions. The evidence can arrive in stages without treating an unresolved item as satisfied.

## Section 12 -- Cross-skill references

0. **india-gst downstream** — GSTR-3B + GSTR-1 reconciliation
0. **in-income-tax downstream** — ITR-3 or ITR-4 return
0. **in-advance-tax downstream** — Quarterly advance tax reconciliation and interest computation
0. **in-tds-freelance downstream** — TDS credit reconciliation and reporting

### Change log

- **v0.2 (April 2026):** Initial draft. Upload-first, inference-then-confirm pattern modelled on mt-freelance-intake v0.2.
- **4 December 2026.** Restored the age and regime bands, service registration thresholds and the dates for higher withholding relief.
- **3 December 2026.** Clarified the period, business and professional income tests, elections, audit checks and evidence needed for handoff.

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
