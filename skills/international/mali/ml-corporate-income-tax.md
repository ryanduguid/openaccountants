---
name: ml-corporate-income-tax
description: "Mali corporate and business taxes in 2026, including regimes, ordinary minimum, solidarity contribution, filing and instalments."
jurisdiction: ML
category: international
tax_year: 2026
last_updated: 2026-12-01
version: 1.2
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Mali Corporate Income Tax

## Identify the taxpayer and tax regime

For ordinary 2026 cases, the published CGI applies the business profit rules to industrial, commercial, artisan and specified other income. Companies such as ordinary SAs and SARLs pay IS in their own name. The initial 2026 Finance Law authorises collection under current tax laws. The legislature adopted a rectifying budget on 22 October 2026 and its promulgated text should be checked for any effect on the case. [CGI, articles 44–48 and 82–84][code] [2026 Finance Law, article 1][finance] [CNT adopted texts][rectifying]

| Ordinary regime | Basis |
|---|---|
| Synthetic tax | 3% of turnover for eligible businesses below XOF 50 million, subject to statutory exclusions, first-calendar-year exemption and any valid option |
| Simplified actual profit | Listed trading and service activities with annual turnover excluding VAT from XOF 50 million through XOF 250 million, or eligible taxpayers who opt in |
| Normal actual profit | Residual actual regime where the other regimes do not apply |

Check the statutory classification, mandatory actual cases and turnover period before using the thresholds. [CGI, articles 70–79][code]

## Calculate ordinary IS

Apply 30% to ordinary taxable profit rounded down to XOF 1,000. Compare this with 1% of turnover excluding VAT rounded down to XOF 1,000, including ancillary proceeds for IS. At turnover of XOF 50 million or more, also compare with XOF 763,500, the 50.90% IBIC share of the maximum synthetic tax. Take the highest applicable amount, even in a loss year. Article 86-A also sets a property-income-tax floor for qualifying rental-property companies. [CGI, articles 70, 73–74 and 85–86-A][code] [DGI guide to business tax regimes][regimes]

An ordinary actual-regime company with XOF 500,000 taxable profit, XOF 60 million turnover excluding VAT and no special adjustments compares XOF 150,000 on profit, XOF 600,000 on turnover and the XOF 763,500 synthetic-tax floor. IS before instalment credits is XOF 763,500. The same floor applies at exactly XOF 50 million in turnover. [CGI, articles 85–86][code] [DGI guide to business tax regimes][regimes]

```oa-check
name: Mali 2026 ordinary IS at and above the actual-regime threshold
inputs:
  actual_threshold: 50000000
  turnover: 60000000
  profit: 500000
  profit_rate: 30
  turnover_rate: 1
  synthetic_rate: 3
  ibic_share: 50.90
steps:
  - profit_tax: pct(profit, profit_rate)
  - turnover_floor: pct(turnover, turnover_rate)
  - synthetic_floor: pct(pct(actual_threshold, synthetic_rate), ibic_share)
  - tax_at_threshold: max(profit_tax, pct(actual_threshold, turnover_rate), synthetic_floor)
  - tax_on_example: max(profit_tax, turnover_floor, synthetic_floor)
expected:
  profit_tax: 150000
  turnover_floor: 600000
  synthetic_floor: 763500
  tax_at_threshold: 763500
  tax_on_example: 763500
```

Enter the separate CSS for enterprises liable to IBIC or IS. The 7 February 2025 ordinance applies 0.5% to their turnover excluding VAT and allows the paid contribution as a deduction in computing IBIC or IS. It specifies domestic VAT timing and procedures for declaration and payment and separately requires monthly reporting within the first 15 days of the following month. Confirm payment mechanics for the company's VAT regime. [Ordinance 2025-007, articles 1–9][february] [Law 2025-022 of 12 June 2025][ratification]

## Filing and payment

- **Actual-regime return.** File within 4 months after close. For returns with financial statements for the period ended 31 December 2025 only, DGI notice 009 extended the deadline to Friday 8 May 2026 at 17:30. [LPF, articles 57 and 60][code] [DGI notice 009 of 30 April 2026][filing]
- **Balance.** The normal balance deadline is 30 April after the income year, or the next working day if needed. Check separate authority for any payment extension. [LPF, articles 243 and 248][code]
- **Normal actual instalments.** Pay 3 instalments in the last 15 days of March, July and November. Each is one-quarter of the last assessment. The LPF prescribes a different calculation for newly formed companies. [LPF, articles 275 and 278–281][code]
- **Simplified actual instalments.** Pay 3 equal instalments by 31 March, 31 July and 30 November. The ordinary aggregate is 0.60% of the previous year's turnover. Special rules apply to new businesses, companies moving from synthetic tax and eligible petrol stations. [LPF, articles 275–277][code]
- **Synthetic tax.** The usual annual deadline is 31 March with statutory rules for days off and new activity. The DGI separately announced a 30 June 2026 payment extension for this tax. [LPF, article 259][code] [DGI payment extension][synthetic]

Verify related-party adjustments, withholding and treaties, mining or investment terms, losses and special minimum taxes separately. Use the [formation and reporting guide](ml-company-formation.md) for OHADA accounts and registry obligations.

[code]: https://www.dgi.gouv.ml/CGI/
[regimes]: https://www.dgi.gouv.ml/les-types-dentreprises-et-les-regimes/
[finance]: https://sgg-mali.ml/JO/2025/mali-jo-2025-33-4.pdf
[rectifying]: https://cnt-mali.ml/lois-adoptees/
[february]: https://sgg-mali.ml/JO/2025/mali-jo-2025-03.pdf
[ratification]: https://sgg-mali.ml/JO/2025/mali-jo-2025-18.pdf
[filing]: https://www.dgi.gouv.ml/wp-content/uploads/2026/05/COMMUNIQUE-N%C2%B0009-MEF-DGI-report-etat-financier.pdf
[synthetic]: https://www.dgi.gouv.ml/mesures-daccompagnement-de-la-prorogation-du-delai-de-paiement-de-limpot-synthetique/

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
