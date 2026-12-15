# Claims for ivory-coast-social-contributions

Read and reverified on 15 December 2026 against Law 99-477 of 2 August 1999 (Code de Prévoyance Sociale, arts. 5, 23, 26, 30), Decree 2022-986 of 21 December 2022 (SMIG XOF 75,000; pension ceiling 45 × SMIG = XOF 3,375,000), [CNPS Employeur](https://www.cnps.ci/employeur) (live HTTP 200 verified 15 December 2026) and [CLEISS 1 January 2025 schedule](https://www.cleiss.fr/docs/cotisations/cotedivoire.html). Effective period: tax_year 2025 salaried régime général rules (effective 1 January 2023 SMIG/pension ceiling and 1 January 2025 CLEISS table).

> - **Ceiling Legislation** — Décret n° 2022-986 du 21 décembre 2022 (sets SMIG XOF 75,000; pension ceiling 45 × SMIG), in force 1 Jan 2023
> - **Tax / Social Authority** — Caisse Nationale de Prévoyance Sociale (CNPS) — www.cnps.ci; portal e.cnps.ci
> - **Currency** — West African CFA franc (XOF / FCFA) — **XOF only**
> - **SMIG (minimum wage)** — XOF 75,000/month (since 1 Jan 2023, 40h/week) — used as the contribution floor (plancher)
> - **Pension (vieillesse) rate** — 6.3% employee + 7.7% employer = 14%
> - **Pension monthly ceiling (assiette max)** — **XOF 3,375,000** (= 45 × SMIG) — NOT 1,647,315, NOT 2,700,000
> - **Family benefits (prestations familiales)** — 5% employer only
> - **Maternity (assurance maternité)** — 0.75% employer only
> - **Work injury (AT/MP)** — 2%–5% employer only, by sector risk category
> - **PF / Maternity / AT-MP monthly ceiling** — XOF 70,000 (XOF 840,000 a year), below the XOF 75,000 SMIG floor, so these branches are always computed on 70,000  _(CNPS, Employeur, 'Les Salaires Plafonds': 840 000 F par an (70 000 FCFA par mois) pour les prestations familiales, l'assurance maternité, les accidents du travail, https://www.cnps.ci/employeur; CLEISS, taux au 1er janvier 2025, https://www.cleiss.fr/docs/cotisations/cotedivoire.html)_
> - **CMU (Couverture Maladie Universelle, health)** — XOF 500/month employee + XOF 500/month employer, per person (flat, no % base)
> - **Payment frequency** — Monthly if ≥20 employees; quarterly if <20 employees
> - **Payment deadline** — Within the first 15 days following the month/quarter ended
> - **Annual regularisation** — DISA + DASC by 31 March of the following year (art. 26)
> - **Late penalty** — 10% of contributions due, plus majorations de retard

> | Branch | Employee | Employer | Total | Monthly ceiling (assiette max) |
> | --- | --- | --- | --- | --- |
> | Assurance Vieillesse (pension/retraite) | 6.3% | 7.7% | 14% | XOF 3,375,000 |
> | Prestations Familiales (family benefits) | — | 5% | 5% | XOF 70,000 |
> | Assurance Maternité (maternity) | — | 0.75% | 0.75% | XOF 70,000 |
> | Accidents du Travail / Maladies Pro. (work injury) | — | 2%–5% | 2%–5% | XOF 70,000 |
> | CMU (health, flat per capita) | XOF 500/mo | XOF 500/mo | XOF 1,000/mo | flat per person, no % base |

> | Ambiguity | Default |
> | --- | --- |
> | Unknown AT/MP risk category | Use 2% (lowest band); flag for reviewer to confirm employer's assigned category |
> | Unknown headcount (monthly vs quarterly) | Assume <20 → quarterly; flag to confirm |
> | Salary below SMIG (XOF 75,000) | Apply the SMIG floor (plancher) to the pension base; PF/Maternité/AT-MP use the XOF 70,000 ceiling; do not contribute on the lower figure |
> | Pension ceiling in any source citing 1,647,315 or 2,700,000 | REJECT — use XOF 3,375,000 (current since 1 Jan 2023) |
> | Unknown number of CMU dependants | Compute CMU on the employee only (500 + 500); flag to confirm covered persons |
> | Benefits-in-kind / indemnities | Include in the assiette (art. 23) UNLESS they are genuine expense reimbursements |
> | Self-employed (RSTI) query | STOP — this skill is the régime général (salaried); RSTI uses different rates/bases. Flag for reviewer |

> - **R-CI-CNPS-1 — Self-employed / RSTI** — Trigger: query concerns a self-employed person, independent worker, or RSTI registrant. Message: "This skill covers the salaried régime général only. The Régime Social des Travailleurs Indépendants (RSTI) uses category-based floors (XOF 30,000–150,000), a 12% rate (9% retirement + 3% other risks), and a different supplementary retirement rule. Do not apply régime général rates. Escalate to a warranted Ivorian accountant."
> - **R-CI-CNPS-2 — Outdated ceiling** — Trigger: a source, prior workpaper, or the user states the pension ceiling is XOF 1,647,315 or XOF 2,700,000. Message: "Those are defunct ceilings. 1,647,315 is a legacy pre-2014 figure; 2,700,000 was 45 × 60,000 (2018 leaflet). The current pension ceiling since 1 January 2023 (décret 2022-986) is XOF 3,375,000 = 45 × SMIG (75,000). Use 3,375,000."
> - **R-CI-CNPS-3 — Contribution arrears / penalties** — Trigger: client has unpaid CNPS contributions from prior periods. Message: "Arrears attract a 10% penalty plus majorations de retard, computed from the CNPS appel and statement. Do not estimate arrears without the official CNPS statement. Escalate to a warranted accountant."
> - **R-CI-CNPS-4 — AT/MP risk category determination** — Trigger: user asks you to assign the work-injury risk category (and thus the 2%–5% rate). Message: "The AT/MP category is set per employer by CNPS based on sector/activity (4 categories). It cannot be self-assigned from the skill. Use 2% as a conservative placeholder and flag for reviewer to confirm the employer's official category."
> - **R-CI-CNPS-5 — Public-sector / IPS-CGRAE** — Trigger: employee is a civil servant or state employee. Message: "State employees fall under IPS-CGRAE, not CNPS régime général. This skill does not cover that scheme. Escalate to a warranted accountant."

## Evidence still required

Confirm the employer's official CNPS AT/MP risk category (1–4, governing 2%–5% rate), headcount threshold (≥ 20 monthly vs < 20 quarterly), and covered CMU dependants (XOF 500 employee + XOF 500 employer per covered person). Obtain the primary Gazette text of Decree 2022-986 and Law 99-477, note that the CNPS public Employeur page continues to display an older 1,647,315 FCFA pension figure alongside the post-2023 3,375,000 FCFA CLEISS-corroborated ceiling, and complete sign-off by a warranted Ivorian accountant / expert-comptable (Tier 2 pending).
