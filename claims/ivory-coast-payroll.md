# Claims for ivory-coast-payroll

Read and verified on 15 December 2026 against [DGI Code général des Impôts 2026 edition](https://cgici.com/) (arts. 119 bis, 120, 120 bis, 134, 138, 146; LPF arts. 161–162), [2025 Fiscal Annex to Law 2024-1109](https://www.dgbf.ci/wp-content/uploads/2025/01/Annexe1-Annexe-Fiscale.pdf) (art. 16), [CNPS Employeur](https://www.cnps.ci/employeur) (live HTTP 200 verified 15 December 2026), [CLEISS 1 January 2025 schedule](https://www.cleiss.fr/docs/cotisations/cotedivoire.html), and [FDFP presentation (Wayback capture of 13 July 2026; live endpoint returned HTTP 500 on 15 December 2026)](https://web.archive.org/web/20260713090313/https://fdfp.ci/presentation-du-fdfp/). Effective periods: tax_year 2025 payroll guide covering the 1 January 2024 ITS/RICF reform, 2025 employer payroll-tax reset, and 1 January 2025 CNPS ceilings.

> The employer withholds the **ITS** monthly at source on each employee's gross taxable salary (cash pay plus benefits in kind), applies the progressive scale, then deducts the fixed RICF family-charge reduction, and remits the net to the DGI.

> | Monthly taxable income (XOF) | Marginal rate | Cumulative ITS at top of band (XOF) |
> | --- | --- | --- |
> | 0 — 75,000 | 0% | 0 |
> | 75,001 — 240,000 | 16% | 26,400 |
> | 240,001 — 800,000 | 21% | 144,000 |
> | 800,001 — 2,400,000 | 24% | 528,000 |
> | 2,400,001 — 8,000,000 | 28% | 2,096,000 |
> | Above 8,000,000 | 32% | — (no ceiling) |
>
> The 0% floor of 75,000 XOF coincides exactly with the SMIG.

> **Professional abatement: abolished — confirmed from the statute.** The pre-reform regime applied a 20% professional abatement before the old scale. Article 16 of the *annexe fiscale* to Loi de Finances n° 2024-1109 du 18 décembre 2024 states it plainly: Ordonnance n° 2023-719 *« a supprimé l'abattement de 20 % prévu pour la détermination de la base imposable en matière d'impôts sur les traitements et salaires retenus aux salariés. Ainsi, cette base est désormais constituée par le revenu brut imposable. »* Apply the scale to **gross** taxable salary; there is no standalone abatement. CGI art. 134-3° gives the employer contribution the same art. 119 base, and the consolidated art. 146 (cgici.com) carries the reset rates. This closes what was an open research gap in v0.1.  _(Annexe fiscale à la Loi de Finances n° 2024-1109 du 18 décembre 2024, art. 16 — https://www.dgbf.ci/wp-content/uploads/2025/01/Annexe1-Annexe-Fiscale.pdf)_

> - **RICF definition** — The Réduction d'Impôt pour Charges de Famille (RICF) replaces the old family-quotient system. It is a fixed XOF amount subtracted from the gross monthly ITS — NOT a percentage. Parts run from 1 to 5: the employee receives 1 part, +0.5 part per dependent child (and the configuration of the household), up to a maximum of 5 parts.  _(CGI Art. 120)_

> | Parts | Monthly reduction (XOF) | Annual reduction (XOF) |
> | --- | --- | --- |
> | 1 | 0 | 0 |
> | 1.5 | 5,500 | 66,000 |
> | 2 | 11,000 | 132,000 |
> | 2.5 | 16,500 | 198,000 |
> | 3 | 22,000 | 264,000 |
> | 3.5 | 27,500 | 330,000 |
> | 4 | 33,000 | 396,000 |
> | 4.5 | 38,500 | 462,000 |
> | 5 | 44,000 | 528,000 |
>
> - **RICF increment rule** — 11,000 XOF/month per additional full part, 5,500 XOF per half-part.  _(CGI Art. 120 1°, DGI online consolidated edition (https://cgici.com/))_

> - **Net ITS formula** — Net ITS = gross ITS (from §2.1 scale) − RICF reduction (from §2.2 table), floored at 0.  _(CGI Art. 120)_

> - **Dockers are not on the §2.1 scale at all** — CGI Art. 120 bis, created by art. 16(1) of the 2025 *annexe fiscale*, reads: *« Pour le calcul de l'impôt dû par les dockers et dockers transit, il est fait application d'un taux de 1,5 % au total des rémunérations tel que défini à l'article 118 précédent. »* A flat **1.5%** of total remuneration, with no progressive scale and no RICF. The measure exists because the merger of the three cédulaire taxes would otherwise have brought this occupation into IGR and CN for the first time. Applying the progressive scale to a docker overstates the tax  _(Annexe fiscale à la Loi de Finances n° 2024-1109 du 18 décembre 2024, art. 16(1) — CGI art. 120 bis — https://www.dgbf.ci/wp-content/uploads/2025/01/Annexe1-Annexe-Fiscale.pdf)_

> | Item | Detail | Source |
> | --- | --- | --- |
> | Withholding | Monthly at source by employer | CGI Art. 119 bis / DGI |
> | Declaration & payment | By the **15th of the following month** for employers attached to a centre des impôts, the **10th** for TEE and microenterprise taxpayers, and for DGE/DME taxpayers the **10th** (industrial, oil and mining), **15th** (commercial) or **20th** (services), via e-Impôts ([e-impots.gouv.ci](https://e-impots.gouv.ci/)) | DGI, Calendrier des obligations fiscales, pp. 17-19 (https://www.dgi.gouv.ci/assets/documents/CALENDRIER.pdf) |
> | Small-withholding option | If the monthly ITS withheld is at most 10,000 XOF, payment may be made for the half-year by 15 July and 15 January; if in any month the amount exceeds 5,000 XOF, all sums due since the start of the half-year fall due within the first 15 days of the following month. CGI art. 138 sets the same mechanism for the employer contribution with a 1,000 XOF threshold | DGI calendar pp. 18-19; CGI Art. 138 |
> | Late payment | Interest of **10%** plus **1%** per month or part month for withheld ITS (5% plus 0.5% for other taxes); understatement surcharges of 30%, 60% or 150% for withheld taxes | LPF arts. 161 and 162 (https://cgici.com/) |

> CNPS contributions are split across five branches. Two distinct monthly base ceilings apply: **3,375,000 XOF** for retirement; **70,000 XOF** for family allowances, maternity, and work-injury. CMU is a flat per-person amount.

> | Branch | Employee | Employer | Total | Monthly base ceiling (XOF) |
> | --- | --- | --- | --- | --- |
> | Retirement / old-age (assurance vieillesse) | 6.30% | 7.70% | 14.00% | 3,375,000 |
> | Family allowances (prestations familiales) | 0% | 5.00% | 5.00% | 70,000 |
> | Maternity (assurance maternité) | 0% | 0.75% | 0.75% | 70,000 |
> | Work injury / occupational disease (AT/MP) | 0% | 2%–5% (by sector risk) | 2%–5% | 70,000 |
> | CMU (universal health coverage) | 500 XOF/person/mo (flat) | 500 XOF/person/mo (flat) | 1,000 XOF/person/mo | flat (no %) |

> > `[RESEARCH GAP — reviewer to confirm]` The **AT/MP work-injury rate is sector-specific (2%–5%)**, set by the employer's CNPS risk classification. The exact rate for a given employer must be confirmed from its CNPS notification before payroll is finalised. Worked examples below assume a placeholder; reviewer to substitute the real rate.

> | Item | Detail | Source |
> | --- | --- | --- |
> | Periodicity | **Monthly** if ≥ 20 employees; **quarterly** if < 20 employees | CLEISS |
> | Deadline | Within the first **15 days** following the month/quarter end | CLEISS |
> | Filing channel | Online via e-CNPS (https://e.cnps.ci/) | CNPS |
> | DISA (Déclaration Individuelle des Salaires Annuels) | Annual salary declaration due **by 31 March** of the following year | CNPS DISA form |

## Evidence still required

Confirm the employer's CNPS-assigned AT/MP work-injury risk category (2%–5%), confirm primary Decree 2022-986 text for SMIG/SMAG (75,000 / 39,960 XOF), verify expatriate AEJ contract classification for the 12% vs 2.8% employer payroll tax, confirm primary ministerial threshold for exempt transport allowances, re-verify live FDFP portal availability (`fdfp.ci/presentation-du-fdfp/` returned HTTP 500 on 15 December 2026; corroborated via Wayback 13 July 2026), and complete sign-off by a warranted Ivorian expert-comptable (Tier 2 pending).
