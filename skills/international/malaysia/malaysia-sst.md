---
name: malaysia-sst
description: Prepare, review or classify transactions for Malaysia Sales Tax and Service Tax, including SST-02 and imported-service declarations. Load vat-workflow-base for the working paper. Verify the assigned return and eligibility for exemptions or deductions.
version: 2.2
jurisdiction: MY
category: international
tax_year: 2026
last_updated: 2026-12-02
reviewed_by: MUHAMMAD HANIS MAT HUSSIN, CA-53636
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Malaysia SST

**MUHAMMAD HANIS MAT HUSSIN, CA-53636** remains credited on this guide. Licensed Malaysian practitioner review of the amendments is pending.

## Quick reference

| Field | Value |
| --- | --- |
| Authority and currency | Royal Malaysian Customs Department (RMCD), Malaysian ringgit (MYR) |
| Sales Tax | Single-stage tax on taxable imported goods and covered supplies or disposal by registered manufacturers. Check the current tariff, rate and exemption. |
| Service Tax | 8% for ordinarily taxable services from 1 March 2024, with 6% applying to specified categories and a specific card charge. |
| Ordinary domestic return | Separate SST-02 declarations for Sales Tax and Service Tax through the applicable MySST route. |
| Ordinary period and deadline | Each assigned 2-month period after the first. File and pay by the last day of the following month. |
| Imported services | Confirm whether the recipient accounts on SST-02 or SST-02A, or has an exemption or separate digital-services treatment. |
| Validated by | Pending — requires licensed Malaysian tax agent |

## Confirm the taxpayer and supplies

Obtain the registration certificates, taxable periods, approved exemptions, relevant invoices and settlement and customs records. Reconcile the transactions to the ledger. Use bank records to identify missing documents, tie settlements to invoices and check the consideration. Hold unclassified transactions until the goods, supplier, service, period and liability are established.

Sales Tax can arise on importation or on sale, use or disposal of taxable goods by a registered manufacturer. For local manufacturing, check the ordinary MYR 500,000 registration threshold for taxable goods and the separate subcontract manufacturing test. The historical test uses the current month and preceding 11 months. The future test uses the current month and following 11 months. Verify any exemption and liability date. [RMCD, Understanding SST](https://mysst.customs.gov.my/understanding-sst/) · [RMCD, registration tests](https://mysst.customs.gov.my/registering-business/)

For goods, confirm the tariff code and the applicable rate, exemption and date. The Sales Tax (Rate of Sales Tax) Order 2025 applies from 1 July 2025 with 5%, 10% and specific-rate categories. The 2026 rate amendment took effect on 1 August 2026 and changes specified headings. Check the current orders for the product. Verify the exemption instrument and evidence for exports and purchases under Schedules A, B or C. [RMCD, transition FAQ](https://mysst.customs.gov.my/faq-transition-of-sales-tax-rate-changes-2025/) · [RMCD, current orders](https://mysst.customs.gov.my/sst-orders/)

Service Tax applies to prescribed services. Determine the service group, taxable person and total under the relevant entry in the First Schedule to the Service Tax Regulations 2018 as amended. Use the group-specific threshold and the applicable 12-month test. The ordinary restaurant threshold is MYR 1.5 million. The 2025 expansion set MYR 1 million thresholds for rental or leasing and the covered fee- or commission-based financial services. Check rentals, construction, private healthcare, education and financial services against the expanded rules and current exemptions. [RMCD, service-tax registration](https://mysst.customs.gov.my/registering-business/) · [RMCD, food and beverage guide, para 14](https://mysst.customs.gov.my/assets/document/Industry%20Guides/GI/Panduan%20Makanan%20%26%20Minuman_V7%2019042024.pdf#page=8) · [Ministry of Finance, 27 June 2025](https://www.mof.gov.my/portal/en/news/press-release/revision-to-the-expanded-sales-tax-and-service-tax-take-into-account-public-and-industry-feedback)

Food and beverage, telecommunications, parking and logistics retain 6% from 1 March 2024. Check the defined scope of the 6% construction, private healthcare and education categories. The rental or leasing rate is 6% for taxable services from 1 January 2026 under P.U. (A) 125/2026. Confirm the transition treatment and exemptions for the transaction. The ordinary card service rate is MYR 25 per applicable card. [RMCD, Service Tax rates](https://mysst.customs.gov.my/Background/) · [Federal Government Gazette, P.U. (A) 125/2026](https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/3413687/P.U.%20%28A%29%20125_2026.pdf#page=3)

For domestic Service Tax under section 11, the ordinary tax point is receipt of payment for a taxable service. If some or all is unpaid 12 months after the service was provided, tax on the unpaid amount becomes due the following day. Confirm any approved invoice basis under section 11(1A). Account for Sales Tax on its own statutory basis. [Service Tax Act 2018, s 11](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/2590513_BI/Act%20807%20%28Online%202024%29.pdf#page=22) · [RMCD, issuing invoices](https://mysst.customs.gov.my/issuing-invoices/)

SST has no general input credit. Check specific manufacturer deductions under Sales Tax Act section 41A and separate exemption certificates. Verify any credit note, authorised service tax deduction, recovery or bad-debt relief before adjusting the return. Use the actual reason, approval and records. [RMCD, manufacturer's tax deduction](https://mysst.customs.gov.my/news-1-application-of-tax-deduction-facilities-formerly-known-as-credit-system/) · [RMCD, General Guide on Service Tax, para 107](https://mysst.customs.gov.my/assets/document/General%20Guides/General%20Guide%20on%20Service%20Tax%2020211011.pdf#page=30)

## Imported services and foreign suppliers

For taxable imported services, the tax point is the earlier of payment and receipt of the invoice. A taxable person uses its SST-02. A business recipient other than a taxable person uses SST-02A and pays by the last day of the month following the month of that earlier event. Verify the recipient's actual status, the statutory service classification, timing and rate, and any exemption. [Service Tax Act 2018, ss 11, 26 and 26A](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/2590513_BI/Act%20807%20%28Online%202024%29.pdf) · [RMCD, General Guide on Service Tax, para 96](https://mysst.customs.gov.my/assets/document/General%20Guides/General%20Guide%20on%20Service%20Tax%2020211011.pdf#page=27) · [RMCD, tax forms](https://mysst.customs.gov.my/sst-forms/)

Check the contracting entity and supplier invoice before classifying cloud, advertising and subscription costs. Check whether a foreign registered supplier has already charged Malaysian tax and verify the applicable overlap rule before self-accounting.

For a foreign provider supplying covered digital services to consumers in Malaysia, the registration threshold is MYR 500,000. Apply the applicable historical or prospective 12-month test and confirm the assigned registration date. [Service Tax Act 2018, ss 56B–56D](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/2590513_BI/Act%20807%20%28Online%202024%29.pdf) · [P.U. (A) 269/2019, reg 3](https://mysst.customs.gov.my/assets/document/SST%20Regulations/regula/Service%20Tax%20%28Digital%20Services%29%20Regulations%202019.pdf#page=19)

A foreign registered person ordinarily accounts for digital-service tax when payment is received. Use an invoice basis only if authorised. The ordinary taxable period is 3 months. File the applicable return, including a nil return for an applicable period, and pay by the last day of the following month. Verify the actual period and any special rule or variation. [Service Tax Act 2018, ss 11, 56H and 56I](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/2590513_BI/Act%20807%20%28Online%202024%29.pdf)

From 28 October 2026, regulation 16 uses Malaysian standard time, UTC+8, for electronic receipt and allows receipt at any time when the system is available. The statutory last day still applies when it falls on a listed weekly or public holiday in Malaysia or the provider's country. Allow time for maintenance. [Federal Government Gazette, P.U. (A) 371/2026, reg 16](https://pub-359af8e1f79c472292a7e44ec60f3027.r2.dev/SST%20Regulations/PUA%20371_2026.pdf#page=4)

## Prepare the return

Use the taxpayer's assigned taxable period. The ordinary first taxable period starts when the person should have been registered and ends at the last day of the following month. Subsequent periods ordinarily span 2 months. Confirm a different period if approved. File and pay by the last day of the month after the period ends. Submit a nil SST-02 for an applicable period without tax due. [Sales Tax Act 2018, ss 25–26](https://www.mysst.customs.gov.my/assets/document/SST%20Act/Sales%20Tax%20Act%202018_b.pdf#page=30) · [Service Tax Act 2018, ss 25–26](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/2590513_BI/Act%20807%20%28Online%202024%29.pdf) · [RMCD, filing and payment](https://mysst.customs.gov.my/filing-text-returns/)

Use the RMCD's published October 2026 SST-02 layout for the ordinary reconciliation below. Prepare separate declarations for the 2 taxes. Confirm the active fields and the payment and acknowledgement in MySST. [RMCD, SST-02 form, pages 1–3](https://mysst.customs.gov.my/wp-content/uploads/2026/10/BORANG-SST-02-AMENDMENT-02102026.pdf) · [RMCD, system guides](https://mysst.customs.gov.my/system-guides/)

| Printed field | Purpose |
| --- | --- |
| A | Tax type, registration and taxable period |
| B1, fields 5–10 | Description and tariff or service code, and applicable selling, use, disposal and service values |
| B2, fields 11(a) and 11(b) | Taxable goods at 5% and 10% |
| B2, fields 11(c), 11(d) and 11(e) | Taxable services at 6%, 8% and the prescribed Group H card charge |
| 12 | Rate-based tax total for the return's tax type |
| 13 and 13A | Separate deductions, relief information and Sales Tax deduction adjustment, subject to the applicable rules |
| 14, 15 and 16 | Balance before penalty, penalty and total including penalty |
| 17 | Separate specific-rate goods schedule. Check the current tariff and the portal mapping. |
| 18(a), 18(b) and 18(c) | Applicable export, special-area or designated-area goods values, exempt local goods sales and exempt taxable services |

Check SST invoice and record requirements separately from the Inland Revenue Board's MyInvois rollout. See the Malaysia e-invoice guide and the latest official eligibility, phase and exemption notices. [RMCD, issuing invoices](https://mysst.customs.gov.my/issuing-invoices/) · [Inland Revenue Board, e-invoice](https://www.hasil.gov.my/en/e-invoice/)

### Worked examples

These examples assume the classification, period and rates have already been verified, the amounts are in MYR and there are no deductions or penalties. Use the appropriate separate filing for each taxpayer.

| Transaction | Base | SST | Treatment |
| --- | ---: | ---: | --- |
| Taxable manufacturer sale at 10%, 88,000 including tax | 80,000 | 8,000 | Sales Tax, SST-02 field 11(b) |
| Ordinary taxable advisory services at 8%, 32,400 including tax | 30,000 | 2,400 | Service Tax, SST-02 field 11(d) |
| Taxable restaurant supplies at 6%, 5,300 including tax | 5,000 | 300 | Service Tax, SST-02 field 11(c) |
| Taxable imported service of 2,350 subject to 8%, exclusive of SST, bought by a business recipient other than a taxable person | 2,350 | 188 | Imported Service Tax, SST-02A, based on the earlier of receipt of the invoice and payment |

## Evidence still required

- Actual registration, first and subsequent taxable periods, codes, rate, approved deductions and live return version.
- Supporting invoices, settlements, customs declarations and export or exemption evidence.
- Case-specific treatment for petroleum, warehousing, designated areas, construction, leasing exemptions, finance, foreign suppliers and overlapping imported services.
- Confirmation of e-invoicing duties, any authority decision and local practitioner sign-off.

### Change log

| Version | Date | Change |
| --- | --- | --- |
| 2.2 | 2 December 2026 | Corrected the 2026 rental rate authority, return fields, registration, imported services and transaction checks. |

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. All outputs must be reviewed by a qualified professional before filing.

The most up-to-date version is maintained at [openaccountants.com](https://openaccountants.com).

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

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
