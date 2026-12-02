---
name: my-income-tax
description: Use this skill whenever asked about Malaysia income tax for self-employed individuals or sole proprietors. Trigger on phrases like "Malaysia income tax", "LHDN", "Lembaga Hasil Dalam Negeri", "hasil.gov.my", "Form B", "Form BE", "Section 4(a)", "personal reliefs Malaysia", "chargeable income Malaysia", "tax deductions Malaysia", "Malaysian tax return", "e-Filing Malaysia", or any question about Malaysian income tax rates, filing, reliefs, or deductions for self-employed or business individuals. Covers progressive tax rates, business income, personal reliefs, deductions, and filing via e-Filing. ALWAYS read this skill before touching any Malaysia income tax work.
version: 1.3
jurisdiction: MY
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: MUHAMMAD HANIS MAT HUSSIN, CA-53636
review_status: pending_review
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malaysia individual income tax for businesses

Use this guide for ordinary Malaysian individual income from a sole proprietorship, profession or other eligible business. Reconcile all other income and use `income-tax-workflow-base` for the general calculation and evidence workflow. MUHAMMAD HANIS MAT HUSSIN, CA-53636 remains the recorded reviewer. This revision awaits current practitioner review.

| Field | Status |
| --- | --- |
| Validated by | Pending -- requires sign-off by a Malaysian tax agent |
| Validation date | Pending |

## Residence and business income

- **Residence and source.** For YA 2026, apply section 7 to the actual presence record. The ordinary 182-day test is one route. Check linked periods and permitted temporary absences, the 90-day prior years test and the other specified prior and following-year rule. Apply section 3 and the source provisions, then check any applicable foreign-income exemption order and treaty. [Income Tax Act 1967, ss 3, 7 and 12](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=50)
- **Business source.** Under section 4(a), classify the gains or profits of the actual trade, vocation, profession or business. Identify each source and the basis period, then reconcile income, expenses and capital items to the evidence. [Income Tax Act 1967, ss 4 and 20–23](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL individual income guide](https://www.hasil.gov.my/en/individu/pengenalan-cukai-pendapatan-individu/)
- **Revenue deductions.** Deduct allowable amounts wholly and exclusively incurred in producing gross income from that source under section 33, subject to section 39. Document the business portion of rent, staff costs, repairs, travel or professional fees and apply any specific restriction. Separate private expenditure and capital purchases. Check the statutory entertainment limits and any documented exception. [Income Tax Act 1967, ss 33 and 39](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)
- **Statutory business income.** Start with adjusted income. Apply the eligible Schedule 3 allowances and charges for the owned or qualifying assets used in the business, then calculate statutory income under section 42. Keep the asset class, use, ownership, timing and qualifying costs. Use the applicable rule for vehicles, information technology, small-value assets and disposals. [Income Tax Act 1967, s 42 and Schedule 3](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL Public Ruling 5/2014](https://phl.hasil.gov.my/pdf/pdfam/PR_5_2014.pdf)
- **Business losses.** Apply the current loss and carry-forward rules after determining the source-level statutory amounts. The general 10 consecutive YA carry-forward applies to eligible unabsorbed adjusted business losses from YA 2019. Check the loss's origin, allowable income, transitional periods and records. [Income Tax Act 1967, ss 43–44](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL Public Ruling 1/2022, paras 4 and 5](https://phl.hasil.gov.my/pdf/pdfam/PR_01_2022.pdf)

## Rates, reliefs and rebates

- **Resident scale.** For YA 2025 and the YA 2026 ordinary statutory scale, the marginal rates in order are 0%, 1%, 3%, 6%, 11%, 19%, 25%, 26%, 28% and 30%, at upper band limits of RM5,000, RM20,000, RM35,000, RM50,000, RM70,000, RM100,000, RM400,000, RM600,000 and RM2,000,000 respectively before the last band. Apply the scale to chargeable income after permitted reliefs and check special charges separately. [Income Tax Act 1967, Schedule 1 Part I para 1](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=572) · [HASiL resident tables through YA 2025](https://www.hasil.gov.my/en/individu/kadar-cukai/)
- **Nonresident general rate.** The ordinary YA 2026 nonresident individual rate is 30% of chargeable income under Schedule 1 Part I paragraph 1A, subject to special rates and treaty relief. Check the assessable basis, whether Malaysian-source business or a specific gross withholding provision applies and any available relief before calculating or filing. [Income Tax Act 1967, Schedule 1 Part I para 1A](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=573) · [HASiL residence and rates](https://www.hasil.gov.my/en/individu/pengenalan-cukai-pendapatan-individu/)
- **Main resident reliefs.** For YA 2026, check RM9,000 for the individual and dependent relatives, RM7,000 additional for an eligible disabled individual, RM4,000 for the qualifying spouse route and RM6,000 additional for a qualifying disabled spouse. Check each child's relevant under-18, approved full-time study or disability provisions and which parent may claim. [Income Tax Act 1967, ss 46–48](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL Public Ruling 5/2026](https://www.hasil.gov.my/wp-content/uploads/20261104-PR-5_Taxation-Of-A-Resident-Individualpart-I-Gifts-Or-Contributions-And-Allowable-Deductions.pdf)
- **Childcare and medical changes.** For YA 2026, the RM3,000 childcare amount covers the registered childcare or kindergarten route up to age 6 and the registered care-centre route up to age 12. Apply the one-spouse and receipt rules where applicable. Section 46(1)(ha) now allows up to RM10,000 for qualifying child disability-related expenses, subject to the shared medical limit and conditions. Check the specified registration for vaccines and the appropriate sublimit. [Finance Act 2025, ss 3 and 6](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf#page=7) · [HASiL Public Ruling 5/2026, paras 6.2.3(c), 6.6, 6.8 and 6.13](https://www.hasil.gov.my/wp-content/uploads/20261104-PR-5_Taxation-Of-A-Resident-Individualpart-I-Gifts-Or-Contributions-And-Allowable-Deductions.pdf)
- **EPF and life insurance.** Under the resident rules applying since YA 2023, check the RM4,000 approved provident and eligible EPF contribution category and the separate RM3,000 eligible life insurance, family takaful or additional voluntary EPF category. Reconcile each payment to its category and check applicable other reliefs such as eligible lifestyle expenditure within the YA 2026 rules. [Income Tax Act 1967, ss 46 and 49](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL Public Ruling 5/2026](https://www.hasil.gov.my/wp-content/uploads/20261104-PR-5_Taxation-Of-A-Resident-Individualpart-I-Gifts-Or-Contributions-And-Allowable-Deductions.pdf)
- **Rebates.** In an ordinary eligible YA 2026 resident case with chargeable income of RM35,000 or less, check the RM400 individual rebate and any separate qualifying spouse rebate. Check qualifying zakat and the statutory cap at tax charged. [Income Tax Act 1967, s 6A](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL Public Ruling 3/2023](https://www.hasil.gov.my/media/ld2lnn23/pr-3-2023-taxation-of-a-resident-individual-part-iii-computation-of-income-tax-and-tax-payable.pdf)
- **Separate dividend charge.** From YA 2025, check the 2% charge on covered Malaysian dividends, for which the annual threshold is RM100,000. In an eligible resident case with another source, use the prescribed rules to allocate chargeable income to the dividend source. Apply the definition of relevant dividend, allowable expenses and the RM100,000 threshold to the actual facts. Obtain vouchers and check exempt dividends before computing. [Income Tax Act 1967, Schedule 1 Part XXII](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [P.U. (A) 148/2025, r 2](https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/2848778/PUA%20148.pdf#page=5) · [HASiL YA 2025 Form B notes](https://www.hasil.gov.my/wp-content/uploads/explanatorynotes_b2025_1.pdf)
- **Separate LLP charge.** From YA 2026, check the distinct charge on qualifying profits derived from Malaysia that an LLP pays, credits or distributes to an individual partner. Verify the statutory exemption, threshold and recipient, and separate the LLP rules from the ordinary sole proprietor income computation. [Finance Act 2025, ss 3, 4, 17 and 18](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf)
- **Resident worked example.** Assume YA 2026 revenue of RM150,000, RM45,000 allowable costs and RM5,000 eligible capital allowances. Adjusted income is RM105,000 and statutory and total income are each RM100,000 on the assumed facts. With qualifying RM9,000 individual, RM4,000 EPF, RM3,000 life insurance and RM2,500 lifestyle reliefs, total relief is RM18,500 and chargeable income RM81,500. Tax is RM3,700 through RM70,000 and RM2,185 on the next RM11,500 at 19%, a total of RM5,885 before any payments or applicable credits. [Income Tax Act 1967, ss 33, 42, 46 and 49, Schedules 1 and 3](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)
- **Nonresident worked example.** For YA 2026, assume RM200,000 of Malaysian chargeable business income subject to the ordinary nonresident scale and no special or treaty relief. At 30%, gross tax is RM60,000 before payment credits. Establish source, deductions, residence, special withholding and the treaty on the actual case. [Income Tax Act 1967, ss 3, 7 and 33 and Schedule 1 Part I para 1A](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=573)

## Filing, payment and evidence

- **Annual returns.** Section 77 sets the ordinary deadline of 30 June following the YA for individuals carrying on a business and 30 April for other individuals. A resident with business income ordinarily uses e-B, a resident without business income e-BE and a nonresident the relevant Form M route. Check the separate partnership filing under section 86. For YA 2025 e-B, the 2026 programme listed 30 June 2026 and a 15-day e-filing and balance payment grace period. Check the announced programme for the actual YA 2026 filing. [Income Tax Act 1967, ss 77, 86 and 103](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf) · [HASiL filing programme](https://www.hasil.gov.my/en/borang/program-memfail-borang-nyata/) · [2026 programme PDF](https://www.hasil.gov.my/media/02mbu5fw/program-memfail-bn-bagi-tahun-2026.pdf)
- **CP500 and the balance.** Reconcile actual nonemployment CP500 amounts paid and any employment deductions to the annual return and pay the remaining balance. Follow the applicable YA 2026 notice and confirm the scope of HASiL's 30 November 2026 penalty concession. The actual notice, filing dates and payment receipt control. Use `my-pcb` for the separate CP500 and MTD workflow. [Income Tax Act 1967, ss 103 and 107B](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=347) · [HASiL 30 November 2026 statement](https://www.hasil.gov.my/wp-content/uploads/20261130-Kenyataan-Media-HASiL-30-November-2026_KONSESI-PENALTI-CP500.pdf)
- **Records and filing evidence.** Keep complete business records for 7 years under section 82, calculated from the end of the relevant income year in the ordinary timely case. Check the later commencement for a late return and the document rule under section 82A. Keep the TIN and registration evidence, computations, invoices, banking and asset records, accepted MyTax return and payment receipts. [Income Tax Act 1967, ss 82–82A](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=297) · [MyTax](https://mytax.hasil.gov.my)
- **Corrections and late payment.** Check the applicable amendment window and procedure under section 77B and the actual return and assessment. Section 103(3) generally adds 10% on ordinary unpaid tax at the due date. Identify any actual extension, relief or penalty by the correct provision before computing it. [Income Tax Act 1967, ss 77B, 103 and 112–114](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

## Evidence still required

Obtain residence and travel records, source, activity and business registrations, receipts and support for deductions, relief and adjustments, asset dates and values, unabsorbed losses, current notices and forms, accepted return and payment records. Confirm the YA 2026 filing programme, any later year budget changes, special dividend or LLP exemptions, foreign-income, nonresident and treaty treatment and current practitioner review.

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
