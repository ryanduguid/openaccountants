---
name: my-pcb
description: "Malaysia's ordinary 2026 monthly payroll tax deductions, employer reporting and CP500 instalments for non-employment income, with pending local review."
version: 1.1
jurisdiction: MY
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: MUHAMMAD HANIS MAT HUSSIN, CA-53636
review_status: pending_review
depends_on:
  - my-income-tax
category: international
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malaysia monthly payroll tax and individual instalments

## Monthly tax deduction for employees

- **Calculate PCB.** Employers deduct monthly tax, also called MTD or PCB, from remuneration under the approved schedule or the approved computerised method. Use the specification for the actual remuneration year. [HASiL advance tax guidance, Rule 3](https://www.hasil.gov.my/en/individu/bayaran/bayaran-pendahuluan-anggaran-cukai/) and [2026 computerised specification](https://www.hasil.gov.my/wp-content/uploads/spesifikasi-kaedah-pengiraan-berkomputer-pcb-2026.pdf)
- **Confirm the inputs.** Use the employee's tax status, normal and additional remuneration, eligible EPF amounts and reliefs, year-to-date remuneration and MTD and any previous employment in the current year. Verify Form TP1 for optional deductions or rebates and Form TP3 for previous-employer pay information. Use the separate formula for additional remuneration. [HASiL 2026 MTD specification, sections D–F](https://www.hasil.gov.my/wp-content/uploads/spesifikasi-kaedah-pengiraan-berkomputer-pcb-2026.pdf#page=10) and [HASiL data specifications](https://www.hasil.gov.my/majikan/jadual-pcb-dan-spesifikasi-data/)
- **Computerised rounding.** In 2026 truncate intermediate calculations to 2 decimal places and round the final deduction up to the nearest 5 sen under the specified rules. Apply the specification's low-amount and zakat rules to the facts. [HASiL 2026 MTD specification, section E](https://www.hasil.gov.my/wp-content/uploads/spesifikasi-kaedah-pengiraan-berkomputer-pcb-2026.pdf#page=20)
- **Nonresident calculation.** The ordinary 2026 specification applies 30% of taxable remuneration to an employee whose nonresident status and tax liability are established. Verify any exemption, treaty or special regime separately. [HASiL 2026 MTD specification, section D(a)](https://www.hasil.gov.my/wp-content/uploads/spesifikasi-kaedah-pengiraan-berkomputer-pcb-2026.pdf#page=10)
- **Remit and reconcile.** Submit the deduction data and remit by the 15th of the following month. HASiL combined e-PCB, e-Data PCB and e-CP39 in e-PCB Plus through MyTax from 3 February 2025. Retain the accepted data and payment reference. [HASiL employer duties](https://www.hasil.gov.my/en/majikan/tanggungjawab-majikan/) and [HASiL e-PCB Plus commencement](https://www.hasil.gov.my/media/ilwf00jj/20250214-kenyataan-media-hasil-maklumat-pelaksanaan-e-pcb-plus.pdf)
- **Employer reporting.** Give the employee Form EA or EC by the last day of February of the following year. Submit Form E with the required C.P.8D information by 31 March of the following year. Check the applicable return programme for permitted data routes and any year-specific filing allowance. [HASiL employer duties](https://www.hasil.gov.my/en/majikan/tanggungjawab-majikan/) and [HASiL annual filing programmes](https://www.hasil.gov.my/en/borang/program-memfail-borang-nyata/)

## CP500 for individual non-employment income

- **Read the notice.** Under s 107B(1), CP500 concerns tax on non-employment income. The Director General directs the actual dates and amounts and may take the preceding year's assessed tax into account. Verify the assessment year and the notice in MyTax. [Income Tax Act 1967, s 107B(1)–(2)](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=347) and [HASiL CP500 guidance](https://www.hasil.gov.my/en/individu/bayaran/bayaran-pendahuluan-anggaran-cukai/)
- **Payment schedule.** HASiL describes instalments every 2 months, up to 6 from March. The YA 2026 CP502 form illustrates March, May, July, September, November and the following January. Follow the dates and amounts on the applicable notice. [HASiL CP500 guidance](https://www.hasil.gov.my/en/individu/bayaran/bayaran-pendahuluan-anggaran-cukai/) and [YA 2026 CP502](https://www.hasil.gov.my/wp-content/uploads/borang-cp502.pdf)
- **Revision dates.** For YA 2026 submit Form CP502 by 30 June or 31 October for the first revision, and by 31 October for the second. Use the notified HASiL office or the official feedback form. [Income Tax Act 1967, s 107B(2)](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=348) and [YA 2026 CP502, notes (a)–(b)](https://www.hasil.gov.my/wp-content/uploads/borang-cp502.pdf#page=2)
- **Revised schedule.** A revision starts with the next instalment. For YA 2026, subtract the instalments due up to the revision date from the revised total and divide the remaining amount across the remaining instalments under the form's instructions. Check the revised CP503X notice and separately reconcile payments already made. [YA 2026 CP502, notes (c)–(e)](https://www.hasil.gov.my/wp-content/uploads/borang-cp502.pdf#page=2)
- **Ordinary late-payment increase.** Under s 107B(3), if an instalment amount remains unpaid 30 days after the due date, the unpaid amount ordinarily increases by 10%. Check the Director General's discretion and any applicable concession. [Income Tax Act 1967, s 107B(3) and (6)](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=348)
- **Ordinary underestimate after revision.** If the difference between the relevant assessed tax and total instalments payable exceeds 30% of that tax, s 107B(4) applies 10% to the part over that threshold. For mixed income, first subtract the tax attributable to employment using s 107B(4A). [Income Tax Act 1967, s 107B(4)–(4A)](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=348)
- **YA 2026 concession.** On 30 November 2026 HASiL reconfirmed that employment-only individuals can disregard CP500 notices and reminders. For qualifying individuals with both employment and other income, such as rent, interest or royalties, HASiL confirmed the YA 2026 penalty concession for nonpayment of CP500 instalments. Reconcile the final tax separately and confirm eligibility if the facts differ. [HASiL 30 November 2026 CP500 statement](https://www.hasil.gov.my/wp-content/uploads/20261130-Kenyataan-Media-HASiL-30-November-2026_KONSESI-PENALTI-CP500.pdf)

## Worked amounts

- **January 2026 PCB.** For a single resident on normal monthly pay of RM6,000, with RM660 current EPF, no prior payroll and no other relief beyond the example's applicable individual deduction, the projected monthly K2 amount is RM303.63. The P amount is RM59,000.07 and the final deduction is RM207.50 using Table 1 and section E. [HASiL 2026 MTD specification, sections D(b)(1) and E](https://www.hasil.gov.my/wp-content/uploads/spesifikasi-kaedah-pengiraan-berkomputer-pcb-2026.pdf#page=10)
- **Instalments and balance.** In an ordinary business-only case with 6 paid instalments of RM1,400, the total paid is RM8,400. If the assessed tax is RM10,200, and the instalments are the only available credit, the balance is RM1,800. Match the actual notice and year-specific filing or payment deadline. [Income Tax Act 1967, ss 103 and 107B](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=347)
- **Underestimate following a revision.** With relevant assessed tax of RM10,000, revised instalments payable of RM6,000 and no applicable concession, the RM4,000 difference exceeds the RM3,000 tolerance by RM1,000. The ordinary increase is RM100. [Income Tax Act 1967, s 107B(4)](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf#page=348)

## Evidence still required

Verify actual payroll, residence, prior payments, relief eligibility, electronic acceptance and year-end data. Confirm each CP500 and CP503X notice, employment and non-employment income, the applicable concession or penalty and current filing and payment receipts. Check the later year's specification, enforcement, correction and practitioner review before using the result in an actual case.

| Field | Value |
| --- | --- |
| Validated by | Pending |
| Validation date | Pending |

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
