---
name: my-epf-socso
description: Use this skill whenever asked about Malaysia EPF (KWSP), SOCSO (PERKESO), or EIS contributions. Trigger on phrases like "EPF Malaysia", "KWSP", "Kumpulan Wang Simpanan Pekerja", "SOCSO", "PERKESO", "EIS", "Employment Insurance System", "employer contribution Malaysia", "employee contribution Malaysia", "i-Saraan", "self-employed EPF", "social security Malaysia", or any question about mandatory employment contributions in Malaysia. Covers EPF rates, SOCSO rates, EIS rates, LINDUNG 24 Jam, voluntary EPF and registration. ALWAYS read this skill before advising on Malaysian employment contributions.
version: 1.2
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

# Malaysia EPF, SOCSO and EIS

Prepare Malaysian employment contributions for the pay month. Use separate wage rules and contribution tables for the Employees Provident Fund (EPF or KWSP), the Employees' Social Security Act 1969 (Act 4, administered by PERKESO) and the Employment Insurance System Act 2017 (Act 800). Record the employee's status, age, work authority, applicable contribution history and wages before classifying the case.

| Review record | Status |
| --- | --- |
| Validated by | Pending |
| Validation date | Pending |

The guide retains the attribution to MUHAMMAD HANIS MAT HUSSIN, CA-53636. Practitioner review of these amendments remains pending.

## EPF

- **Ordinary EPF contributions.** For eligible Malaysian citizens below age 60, the Third Schedule from October 2025 uses 11% for the employee and 13% for the employer at wages up to RM5,000, or 12% for the employer above RM5,000. Use the actual statutory wage band where the schedule specifies one, and the percentage and rounding instructions where the schedule directs that calculation. [KWSP Third Schedule](https://www.kwsp.gov.my/documents/d/guest/third_schedule_from_-1-october-2025) and [KWSP employer contributions](https://www.kwsp.gov.my/en/employer/responsibilities/mandatory-contribution).
- **Later age and other membership categories.** The schedule has distinct parts for Malaysian citizens aged 60 and over, permanent residents and non-citizens with earlier membership. Select the Part that applies to the worker's age and membership record. Where the applicable schedule calculation has cents, follow its next-ringgit rule. [KWSP Third Schedule, Parts A–F](https://www.kwsp.gov.my/documents/d/guest/third_schedule_from_-1-october-2025).
- **Non-Malaysian employees.** From October 2025 wages, Part F ordinarily requires 2% of wages from the employee and 2% from the employer for covered non-citizen employees. KWSP describes coverage for employees with valid work passes and excludes domestic workers from this mandatory rule. Permanent residents and earlier members have separate rules. [KWSP non-Malaysian employee guidance](https://www.kwsp.gov.my/en/employer/responsibilities/non-malaysian-citizen-employees) and [KWSP Third Schedule, Part F](https://www.kwsp.gov.my/documents/d/guest/third_schedule_from_-1-october-2025#page=55).
- **EPF registration and payment.** Register the employer within 7 days from becoming liable to contribute. Reconcile the salary record and contribution form, remit both shares by the 15th of the following month and keep proof of acceptance and payment. [KWSP employer registration](https://www.kwsp.gov.my/en/employer/responsibilities/registration) and [KWSP mandatory contributions](https://www.kwsp.gov.my/en/member/savings/mandatory-contribution).

## PERKESO Act 4 and LINDUNG 24 Jam

- **Act 4 categories.** From 1 June 2026, the first Act 4 category includes invalidity, employment injury and non-employment injury. The second includes employment injury and non-employment injury. Identify the category from the person's eligibility and contribution record before using the applicable schedule. [Act A1788 s 3](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3387077_BI/Act%20A1788%20-%20EMPLOYEES%20SOCIAL%20SECURITY%20%28AMENDMENT%29%20ACT%202026.pdf) and [PERKESO contribution categories](https://perkeso.gov.my/en/our-services/employer-employee/kadar-caruman.html).
- **Covered foreign employees.** Verify the employee's work pass and Act 4 category. PERKESO describes employer and employee invalidity shares where the worker falls in the first category, and separate arrangements for workers in the second category. Both categories include non-employment injury from 1 June 2026. [PERKESO foreign worker rules](https://www.perkeso.gov.my/en/our-services/protection/foreign-worker) and [Act A1788 s 3](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3387077_BI/Act%20A1788%20-%20EMPLOYEES%20SOCIAL%20SECURITY%20%28AMENDMENT%29%20ACT%202026.pdf).
- **Non-employment injury contribution.** The worker funds this contribution and the employer remits it with the applicable Act 4 payment. The statutory phases are 0.75% from 1 June 2026 to 31 May 2028, 1.00% from 1 June 2028 to 31 May 2031 and 1.25% from 1 June 2031. Use the wage-band amount in the applicable part of the Third Schedule. [P.U. (B) 196/2026](https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/3521924/PUB%20196%20%282026%29.pdf#page=3) and [PERKESO employer circular 2-2026, para 5](https://www.perkeso.gov.my/images/arahan/290426-PEKELILING%20MAJIKAN%20BIL.%2002-2026%20-%20PERLUASAN%20PERLINDUNGAN%20SKIM%20LINDUNG%2024%20JAM.pdf#page=3).
- **Act 4 wage ceiling.** The wage ceiling is RM6,000 a month from 1 October 2024. For 2026 wages use the row for the person's schedule and wage band. The amended first-phase schedule includes a row for wages above the ceiling. [PERKESO employer circular 3-2024](https://www.perkeso.gov.my/images/arahan/011024%20-%20EMPLOYERS%20CIRCULAR%20NO.%203%20YEAR%202024%20-%20INCREMENT%20OF%20THE%20WAGE%20CEILING%20FOR%20MONTHLY%20CONTRIBUTIONS%20FROM%20RM5K%20TO%20RM6K.pdf#page=1) and [Act A1788, Third Schedule, Part I](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3387077_BI/Act%20A1788%20-%20EMPLOYEES%20SOCIAL%20SECURITY%20%28AMENDMENT%29%20ACT%202026.pdf#page=15).

## Employment Insurance System

- **Act 800 coverage.** Check ordinary private-sector enrolment for Malaysian citizens and permanent residents. The statutory exclusion includes an employee who reaches age 57 and had no contribution payable under Act 800 before that age. Check the separate scope provisions and exclusions before classifying a case, especially foreign employment, public positions or self-employment. [Employment Insurance System Act 2017, s 4 and First Schedule](https://www.perkeso.gov.my/images/imej/akta_dan_peraturan/EMPLOYMENT_INSURANCE_SYSTEM_ACT_2017_Act_800.pdf#page=57) and [PERKESO contributions](https://www.perkeso.gov.my/en/our-services/employer-employee/contributions.html).
- **Act 800 shares.** For a covered worker, the ordinary employer and employee rates used for the Act 800 scale are 0.2% each. Use the Second Schedule amounts. The wage ceiling is RM6,000 from 1 October 2024 and the table assigns RM11.90 to each share in the highest band. [PERKESO contribution rates](https://perkeso.gov.my/en/our-services/employer-employee/kadar-caruman.html), [Act A1725 Second Schedule amendment](https://perkeso.gov.my/images/akta/ACT%20800/ACT%20A1725%20%28BI%29_EMPLOYMENT%20INSURANCE%20SYSTEM%20%28AMENDMENT%29%20ACT%202024.pdf#page=5) and [PERKESO employer circular 3-2024](https://www.perkeso.gov.my/images/arahan/011024%20-%20EMPLOYERS%20CIRCULAR%20NO.%203%20YEAR%202024%20-%20INCREMENT%20OF%20THE%20WAGE%20CEILING%20FOR%20MONTHLY%20CONTRIBUTIONS%20FROM%20RM5K%20TO%20RM6K.pdf#page=1).
- **PERKESO registration and remittance.** Register through ASSIST and confirm the applicable Act 4 and Act 800 account and worker records. The employer must remit the applicable contributions by the 15th of the following month. Check the submission format and retain payroll, submitted contribution records and payment confirmation. [PERKESO employer registration](https://www.perkeso.gov.my/en/our-services/employer-employee/employer-registration.html), [PERKESO contribution payment](https://www.perkeso.gov.my/en/our-services/employer-employee/pembayaran.html) and [Act 800 registration and contribution regulations](https://www.perkeso.gov.my/images/akta/ACT%20800/P.U%28A%29/P.U.%20%28A%29%20452%20-%20PP%20SIP%20%28Pendaftaran%20dan%20Caruman%29%202017_PERATURAN-PERATURAN%20SISTEM%20INSURANS%20PEKERJAAN%20%28PENDAFTARAN%20DAN%20CARUMAN%29%202017.pdf#page=15).

## Voluntary EPF

- **i-Saraan.** For eligible self-employed or gig-worker members in 2026, the government incentive is 20% of eligible voluntary contributions, capped at RM500 for the year and RM5,000 over the member's life or until age 60, whichever comes first. Confirm personal eligibility and any overlapping incentive claims. [KWSP i-Saraan](https://www.kwsp.gov.my/en/member/savings/i-saraan) and [KWSP 2026 budget guidance](https://www.kwsp.gov.my/en/w/news/budget-2026-drives-inclusive-growth-and-long-term-financial-security-for-malaysians).
- **i-Saraan Plus.** The 2026 scheme for eligible e-hailing and p-hailing drivers has a separate incentive cap of RM600 a year and RM6,000 over the member's life or until age 60, whichever comes first. Check KWSP's conditions for platforms, election and earlier i-Saraan incentives. [KWSP i-Saraan Plus](https://www.kwsp.gov.my/en/member/savings/i-saraan-plus).

## Example for one ordinary worker

The example uses November 2026 wages of RM8,000 for an eligible Malaysian citizen under 60, in the first Act 4 category and enrolled under Act 800. Use the full wage amount specified for EPF and the highest Act 4 and Act 800 rows. The amounts are in ringgit.

- **EPF example.** The employer share is RM960 and the employee share is RM880. [KWSP Third Schedule, Part A](https://www.kwsp.gov.my/documents/d/guest/third_schedule_from_-1-october-2025#page=15).
- **Act 4 example.** The first-phase employer share is RM104.15 and the employee share is RM74.40. These include employer invalidity of RM29.75 and employment injury of RM74.40, and employee invalidity of RM29.75 and non-employment injury of RM44.65. [Act A1788, Third Schedule, Part I, row 65](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3387077_BI/Act%20A1788%20-%20EMPLOYEES%20SOCIAL%20SECURITY%20%28AMENDMENT%29%20ACT%202026.pdf#page=15).
- **Act 800 example and total.** Act 800 adds RM11.90 to each side. The employer total is RM1,076.05 and the employee total is RM966.30. [Act A1725 Second Schedule](https://perkeso.gov.my/images/akta/ACT%20800/ACT%20A1725%20%28BI%29_EMPLOYMENT%20INSURANCE%20SYSTEM%20%28AMENDMENT%29%20ACT%202024.pdf#page=5), [KWSP Part A](https://www.kwsp.gov.my/documents/d/guest/third_schedule_from_-1-october-2025#page=15) and [Act A1788 Part I](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3387077_BI/Act%20A1788%20-%20EMPLOYEES%20SOCIAL%20SECURITY%20%28AMENDMENT%29%20ACT%202026.pdf#page=15).

## Evidence outstanding

Confirm actual wages and inclusions, age, citizenship, work pass, membership and contribution history, classification, assessment and accepted portal files. Hold benefits, specialised employment or self-employment schemes, refund and late-payment decisions, tax relief and employer deductions until the case and applicable law have been checked. Obtain practitioner review of the amended guide.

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
