---
name: lr-company-formation
description: "Liberia company formation and entity choice for 2026: Associations Law entities, Investment Act foreign-ownership limits, 120-day name reservation, LBR new-registration fees, TIN and annual compliance. Pending local accountant review."
jurisdiction: LR
category: formation
tax_year: 2026
last_updated: 2026-12-15
version: 1.2
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Liberia company formation and entity choice in 2026

Entities in Liberia are formed under the Associations Law (Title 5 of the Liberian Code of Laws Revised, including the Business Corporation Act) and registered with the Liberia Business Registry (LBR), under the Ministry of Commerce and Industry (MoCI). [Business Corporation Act][bca] · [NIC Starting a Business][nic] · [LRA Business Tax Kinds][lra-biz]

## Entity types and capital requirements

- **Common entity types** — Sole proprietorship, petty trade, partnership and limited partnership, limited liability company (LLC), business corporation (including non-resident domestic/offshore corporations under Revenue Code section 801(c)), foreign corporation branch, foundation and trust. [LRA Business Tax Kinds][lra-biz] · [Revenue Code s 801(c)][lrc-s801]
- **Minimum share capital** — No statutory minimum paid-up capital applies to an ordinary domestic business corporation; shares may be par or no-par value as stated in the articles. [Business Corporation Act, §§5.1 and 5.4][bca-cap]
- **Foreign-ownership and sector capital rules** — Under the *Investment Act of 2010* Schedule, 16 specified activities (including sand supply, block making, peddling, travel agencies, retail rice/cement, taxis and used-car/clothing retail) are reserved exclusively to Liberians, whilst 12 restricted sectors (including stone/granite, printing, advertising, poultry, bakeries and pharmaceuticals) require total invested capital of at least **USD 500,000** if 100% foreign-owned or **USD 300,000** if at least 25% Liberian-owned. Sectoral ministry or regulator pre-authorisation may also apply before commencing operations. [Investment Act of 2010, Schedule][invest-act] · [LRA Business Tax Kinds][lra-biz]

## Registration steps, fees and annual compliance

- **Name reservation (120 days)** — Reserve a unique business or corporate name with the LBR; the reservation remains valid for **120 days** and is renewable for successive 120-day periods (NIC notes a reservation fee of approximately USD 15). [Business Corporation Act, §14.1.3(2)][bca-name] · [NIC Starting a Business][nic]
- **Core incorporation documents** — Submit Registration Form (**RF-001**), Articles of Incorporation (or Certificate of Formation for an LLC), Empowered Person Form (**Form A**) or Registered Agent Form (**Form B**), Incorporators Form (**Form E**), Shares and Shareholders Form (**Form F**), Tax Authority Information Form (**Form Q**), and applicant/beneficial-owner identification documents (plus certificate of good standing and board resolution for foreign corporations). [NIC Starting a Business][nic] · [LRA Business Tax Kinds][lra-biz]
- **Tax registration (TIN)** — Legal entities obtain a free 9-digit Tax Identification Number (starting with `5`) via LBR coordination with the Ministry/LRA upon registration; natural persons who do not own a business obtain a TIN directly from the LRA. [Revenue Code s 53][lrc-s53] · [NIC Starting a Business][nic] · [LRA Tax Education][lra-edu] · [LRA Business Tax Kinds][lra-biz]
- **New enterprise registration fees** — Under MoCI's official *LBR Fee Schedule for New Enterprise Registrations*, Liberian applicants pay **LRD 2,000** (sole proprietorship or branch), **LRD 3,000** (partnership or limited partnership) and **LRD 4,000** (LLC or business corporation); non-Liberian applicants pay **USD 700** (sole proprietorship), **USD 800** (partnership or limited partnership), **USD 900** (LLC or business corporation), **USD 450** (branch) and **USD 500** (foreign company applying to do business), plus Articles of Incorporation share filing fees of **20 / 100 / 200** (in LRD for Liberian applicants or USD for non-Liberian applicants) for 100 / 500 / 1,000 shares. [MoCI LBR Fee Schedule][lbr-fees]
- **Processing timeline and annual renewal** — LBR business registrations are valid for **12 months** and must be renewed annually. Live LBR processing timelines and the current annual renewal fee schedule are not published outside the LBR website (`lbr.gov.lr`, inaccessible as of 15 December 2026); MoCI's March 2025 Service Delivery Charter covers only petty-trade registration (3 working days) and does not specify corporate turnaround times. [LRA Business Tax Kinds][lra-biz] · [MoCI Service Delivery Charter 2025][moci-sdc]
- **Core annual compliance** — Maintain annual LBR renewal, file the annual income tax return by **31 March** (`s 902`, `s 50(b)` 11:59 PM electronic cutoff), pay quarterly advance tax (`15 April, 15 July, 15 October, 15 January`, `s 904(d)`), remit monthly PAYE by the **10th** (`s 905(j)`), file monthly GST by the **21st** (`ss 1008, 1029`), and settle monthly NASSCORP contributions and e-Payroll (`Act §89.16(h)`, `GenReg Reg. 18A(1)`). [Revenue Code ss 902, 904(d) and 905(j)][lrc-s902] · [NASSCORP General Regulations 2023, reg 18A(1)][nasscorp-reg]

## Worked examples

**Example 1 — Non-Liberian business corporation initial LBR fee.** A non-Liberian applicant incorporating a business corporation with 500 authorised shares pays the USD 900 application fee plus the USD 100 Articles of Incorporation share filing fee, totalling **USD 1,000** (excluding any USD 15 name-reservation fee).

```oa-check
name: Liberia non-Liberian corporation LBR initial fee (500 shares)
inputs:
  application_fee_usd: 900
  articles_500_shares_usd: 100
steps:
  - total_initial_fee_usd: application_fee_usd + articles_500_shares_usd
expected:
  total_initial_fee_usd: 1000
```

**Example 2 — Liberian-owned LLC initial LBR fee.** A Liberian applicant registering an LLC pays the **LRD 4,000** application fee under the MoCI fee schedule (no share-filing fee applies to an LLC).

```oa-check
name: Liberia Liberian-owned LLC LBR initial fee
inputs:
  llc_application_fee_lrd: 4000
  extra_share_fee_lrd: 0
steps:
  - total_initial_fee_lrd: llc_application_fee_lrd + extra_share_fee_lrd
expected:
  total_initial_fee_lrd: 4000
```

[bca]: https://admin.liscr.com/LISCR/media/Resources/Pages/corporate_registry/resources/pdf/bca-consolidated-published-april-6,-2020-(1).pdf
[bca-cap]: https://admin.liscr.com/LISCR/media/Resources/Pages/corporate_registry/resources/pdf/bca-consolidated-published-april-6,-2020-(1).pdf#page=55
[bca-name]: https://admin.liscr.com/LISCR/media/Resources/Pages/corporate_registry/resources/pdf/bca-consolidated-published-april-6,-2020-(1).pdf#page=234
[invest-act]: https://www.moci.gov.lr/sites/default/files/documents/The%20Investment%20Act%20of%202010.pdf#page=10
[lbr-fees]: https://www.moci.gov.lr/sites/default/files/documents/LBR_Fee_Schedule.pdf#page=1
[moci-sdc]: https://moci.gov.lr/sites/default/files/documents/Abridged%20Version%2C%20MoCI%20SDC%2C%20March%2028%2C%202025%201.pdf
[nic]: https://nic.gov.lr/pages/starting-a-business/
[lra-biz]: https://www.lra.gov.lr/domestic-tax-profile/businesstaxkinds/
[lra-edu]: https://revenue.lra.gov.lr/domestic-tax/tax-education/
[lrc-s53]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=30
[lrc-s801]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=86
[lrc-s902]: https://revenue.lra.gov.lr/wp-content/uploads/2021/08/REVENUE-CODE-LIBERIA-REVENUE-CODE-AMENDEMENT-2020-min.pdf#page=90
[nasscorp-reg]: https://www.nasscorp.org.lr/wp-content/uploads/2024/06/GenReg-2023.pdf#page=14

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
