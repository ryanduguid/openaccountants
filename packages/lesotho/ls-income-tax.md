---
name: ls-income-tax
description: "Lesotho individual income tax for 2026-27, including residence, source, the annual bands and credit, filing and payment."
jurisdiction: LS
category: international
tax_year: 2026
version: 0.4
last_updated: 2026-12-01
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Lesotho Personal Income Tax

Use these rates for the assessment year from 1 April 2026 to 31 March 2027. Identify the taxpayer's residence, period and chargeable income before applying a rate. For ordinary employment withholding, use the [payroll guide](ls-payroll-social.md).

## Residence and source

A person can be resident if they have a normal home in Lesotho and are present there for part of the year, or are present for more than 182 days in any consecutive 12-month period which includes all or part of the assessment year. Section 5 also covers government officials posted overseas and people who are otherwise resident, and modifies the period of residence in qualifying arrival and departure cases. Residents generally include all-source income and non-residents include Lesotho-source income. Foreign employment income derived by a resident individual is exempt if chargeable to tax in the country of employment. [Income Tax Act, ss 5, 17 and 103–104][act]

The standard rate is 25% on a non-resident's chargeable income, subject to specific charging, withholding and treaty rules. Section 12(2) applies the Second Schedule to the chargeable employment or business income of a person who lives permanently abroad and works or carries on a business or trade full-time in Lesotho. Section 73 also applies to that individual. Verify the actual source, days, treaty and credit before using either route. [Income Tax Act, ss 3, 12, 73 and 103][act]

## Ordinary annual rates

| Assessment year | Chargeable income at 20% | Chargeable income at 30% | Full non-refundable personal credit |
| --- | ---: | ---: | ---: |
| 1 April 2026 to 31 March 2027 | First LSL 77,760 | Excess over LSL 77,760 | LSL 12,240 |
| 1 April 2025 to 31 March 2026 | First LSL 74,040 | Excess over LSL 74,040 | LSL 11,640 |

Apply each rate to its band and deduct the eligible credit to a minimum of zero. The monthly equivalents of the full credit are LSL 1,020 and LSL 970 respectively. Section 73 has separate rules for resident minors and individuals eligible for part of the year. For LSL 100,000 of chargeable income in 2026-27 with the full credit, tax before other adjustments is LSL 9,984. [Income Tax Act, s 73 and Second Schedule][act] · [Income Tax Amendment Act 2014, s 2][amendment] · [Legal Notice 24 of 2026, regs 1 and 3–5][bands-2026] · [Legal Notice 78 of 2025, regs 1 and 3–5][bands-2025] · [RSL 2026-27 notice][notice]

```oa-check
name: Lesotho 2026-27 annual tax on LSL 100,000 with the full credit
inputs:
  income: 100000
  first_band: 77760
  first_rate: 20
  excess_rate: 30
  credit: 12240
steps:
  - first_band_tax: pct(min(income, first_band), first_rate)
  - excess_tax: pct(max(income - first_band, 0), excess_rate)
  - net_tax: max(first_band_tax + excess_tax - credit, 0)
expected:
  first_band_tax: 15552
  excess_tax: 6672
  net_tax: 9984
```

Gains on investment assets enter the property income rules, subject to the exemptions and calculation rules for the asset and transaction. Employer fringe benefits may fall under the separate 40% tax on the grossed-up taxable amount. [Income Tax Act, ss 18, 20, 59–61, 116–118 and Fourth Schedule][act] · [RSL fringe benefits tax ruling][fbt]

## Filing and payment

Where a return is required, the ordinary deadline is the last day of the third month after the assessment year ends. That gives 30 June 2027 for the year ending 31 March 2027, subject to any applicable extension or notice. Income tax is ordinarily due on the statutory return date. Check the s 129 return exceptions and applicable RSL instructions before deciding whether to file, and retain the P.16 certificate where required. [Income Tax Act, ss 128–129, 143 and 163][act] · [RSL filing instructions][filing]

Request a filing extension in writing and pay any instalments already due before it can be granted. The statutory payment date still applies. By that date, pay the estimated tax for the year less instalments already paid, unless RSL has granted a separate payment extension or other arrangement. Apply for that separately in writing and show good cause. [Income Tax Act, ss 131 and 143(4)][act]

For the ordinary assessment year, s 150 sets 3 provisional instalment dates, on 30 September, 31 December and 31 March. Start with the previous year's tax liability after any foreign tax credit and before any advance corporation tax offset. Subtract the amount of that liability paid by withholding at source. Each instalment is 30% of the difference. RSL credits the instalments against the current year's assessed tax and can reduce an instalment if income outside source withholding has fallen. [Income Tax Act, s 150(1), (3) and (5)][act] · [RSL provisional tax guide][provisional]

Check current notices, payment notices after an assessment, first-year instalments, late charges, minor or part-year calculations, foreign relief and particular asset or benefit classifications with RSL or a local accountant.

[act]: https://www.rsl.org.ls/sites/default/files/2024-05/Income%20Tax%20Act%201993%20%20Updated%20up%20to%201%20April%202012_0.pdf
[amendment]: https://www.rsl.org.ls/sites/default/files/2024-08/INCOME%20TAX%20AMENDMENT%20ACT%20NO%202%20OF%202014.pdf#page=2
[bands-2026]: https://www.rsl.org.ls/sites/default/files/2026-09/INCOME%20TAX%20%28AMA%29%20REGULATIONS%20No.24%20of%20%202026.%20%281%29%20%281%29_0.pdf#page=2
[bands-2025]: https://archive.gazettes.africa/archive/ls/2025/ls-government-gazette-dated-2025-05-09-no-41.pdf#page=2
[notice]: https://www.rsl.org.ls/sites/default/files/2026-04/Income%20Tax%20structure%202026%20-%202027.pdf
[fbt]: https://www.rsl.org.ls/sites/default/files/2025-08/Fringe%20Benefit%20Tax%20-Public%20Ruling%20%281%29.pdf
[filing]: https://www.rsl.org.ls/filing-tax-returns
[provisional]: https://www.rsl.org.ls/sites/default/files/2024-05/Tax%20Guide%20on%20Provisional%20Tax.pdf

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
