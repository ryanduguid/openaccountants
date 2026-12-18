# Verification log

Dated, first-person entries from the September 2026 verification pass over this corpus: what was checked against which outside source, what turned out to be wrong, what the checkers could and could not see, and the false starts. The methodology they apply is [ACCURACY-METHODOLOGY.md](../ACCURACY-METHODOLOGY.md), which held all of them as one 7,000-line file until 2026-09-28; each entry is the text as written on the day, under its own heading, dated by the commit that added it (one entry came from [COVERAGE.md](../COVERAGE.md)). Nothing here is re-verified when the guides change: an entry describes the tree on its date, and the guides and `docs/guide-migrations.json` say what happened since.

To add an entry, write `YYYY-MM-DD-<topic>.md` in this directory with the entry's title as its `#` heading, and add a row below; `tests/test_docs_links.py` fails on an entry that is not listed here, on a listed file that does not exist, and on any link that does not resolve.

| Date | Entry |
|---|---|
| 2026-12-15 | [Hong Kong SAR 2026 tax, MPF, indirect tax and company formation verification](2026-12-15-hk-coverage.md) |
| 2026-12-15 | [Mozambique 2026 tax overview, income tax, payroll, social contributions and VAT verification](2026-12-15-mz-coverage.md) |
| 2026-12-15 | [Malawi 2026 tax, payroll, VAT and company formation](2026-12-15-mw-coverage.md) |
| 2026-12-15 | [Liberia income tax, corporate tax, GST/VAT, payroll and company formation in 2026](2026-12-15-lr-coverage.md) |
| 2026-12-15 | [Eswatini 2026 tax, payroll, VAT and company-formation guides](2026-12-15-sz-coverage.md) |
| 2026-12-15 | [Eritrea 2026 tax, payroll and company formation](2026-12-15-er-coverage.md) |
| 2026-12-15 | [Algeria 2026 income tax, payroll, social contributions and VAT verification](2026-12-15-dz-coverage.md) |
| 2026-12-15 | [Macao corporate income tax, indirect tax and company formation in 2026](2026-12-15-mo-cit-vat-formation.md) |
| 2026-12-15 | [Macao employer contributions and salaries tax in 2026](2026-12-15-mo-payroll-social.md) |
| 2026-12-15 | [Burundi, Côte d’Ivoire and Benin tax and compliance guides](2026-12-15-bi-ci-bj-coverage.md) |
| 2026-12-15 | [Burkina Faso, The Gambia and Cameroon tax and compliance coverage](2026-12-15-bf-gm-cm-coverage.md) |
| 2026-12-15 | [Marshall Islands tax-system orientation](2026-12-15-mh-tax-system.md) |
| 2026-12-15 | [Ethiopia 2026 tax, payroll, formation, reporting, property and special regimes](2026-12-15-et-coverage.md) |
| 2026-12-15 | [Madagascar 2026 tax, formation, compliance and special regimes](2026-12-15-mg-coverage.md) |
| 2026-12-15 | [Togo, Sierra Leone, Tuvalu and Kiribati tax-system claims and portal recheck](2026-12-15-tg-sl-tv-ki-tax-systems.md) |
| 2026-12-15 | [Republic of the Congo, Guinea and Chad tax systems](2026-12-15-cg-gn-td-tax-systems.md) |
| 2026-12-15 | [Liberia, Mauritania and São Tomé and Príncipe tax systems](2026-12-15-lr-mr-st-tax-systems.md) |
| 2026-12-10 | [Tunisia and Djibouti tax systems](2026-12-10-tunisia-djibouti-tax-systems.md) |
| 2026-12-05 | [Singapore reporting and filing compliance](2026-12-05-singapore-reporting-and-compliance.md) |
| 2026-12-04 | [Singapore’s first accounts and meeting dates](2026-12-04-singapore-first-meetings.md) |
| 2026-12-04 | [Singapore partnership records, Indian savings and filing checks](2026-12-04-singapore-partnerships-indian-savings-and-filing.md) |
| 2026-12-03 | [Singapore partnership size and LLP controllers](2026-12-03-singapore-partnerships-and-llp-controllers.md) |
| 2026-12-03 | [Hong Kong duty on small liquor consignments](2026-12-03-hong-kong-small-liquor-consignments.md) |
| 2026-12-03 | [Hong Kong MPF contribution periods](2026-12-03-hong-kong-mpf-contribution-periods.md) |
| 2026-12-03 | [Hong Kong declaration values, property and filing](2026-12-03-hong-kong-declaration-valuation-and-filing.md) |
| 2026-12-03 | [Singapore company formation and regional reporting](2026-12-03-singapore-formation-and-regional-reporting.md) |
| 2026-12-03 | [Hong Kong MPF contributions and Asian tax systems](2026-12-03-hong-kong-mpf-and-asian-tax-systems.md) |
| 2026-12-03 | [Hong Kong consumption and regional tax guides](2026-12-03-hong-kong-consumption-and-regional-tax-guides.md) |
| 2026-11-20 | [Bermuda corporate services tax](2026-11-20-bermuda-corporate-services-tax.md) |
| 2026-11-20 | [Bouvet Island VAT, customs and excise scope](2026-11-20-bouvet-vat-customs-excise-scope.md) |
| 2026-11-20 | [Grenada tax-system source reference](2026-11-20-grenada-tax-system-source-reference.md) |
| 2026-11-20 | [Western Sahara EU import origin and labelling](2026-11-20-western-sahara-eu-import-origin.md) |
| 2026-11-15 | [Bermuda: selected original Bahrain tax-agreement controls](2026-11-15-bermuda-bahrain-original-treaty-controls.md) |
| 2026-11-15 | [Dated Saint Kitts and Nevis tax-system classification controls](2026-11-15-saint-kitts-and-nevis-tax-system-controls.md) |
| 2026-11-15 | [Dated Montserrat tax-system classification controls](2026-11-15-montserrat-tax-system-controls.md) |
| 2026-11-15 | [Bermuda foreign-currency purchase tax and residence controls](2026-11-15-bermuda-foreign-currency-controls.md) |
| 2026-11-15 | [Bermuda conveyance stamp-duty, relief and stamping controls](2026-11-15-bermuda-stamp-duty-controls.md) |
| 2026-11-15 | [Bermuda land-tax assessment, calculation and payment controls](2026-11-15-bermuda-land-tax-controls.md) |
| 2026-11-15 | [Bermuda customs classification, value and relief controls](2026-11-15-bermuda-customs-classification-controls.md) |
| 2026-11-15 | [Bermuda economic substance classification and declaration controls](2026-11-15-bermuda-economic-substance-controls.md) |
| 2026-11-15 | [Bermuda company records, statements and audit controls](2026-11-15-bermuda-company-reporting-controls.md) |
| 2026-11-15 | [Bermuda company fee, capital and declaration controls](2026-11-15-bermuda-company-fee-controls.md) |
| 2026-11-15 | [Bermuda company-formation and Registrar controls](2026-11-15-bermuda-company-formation-controls.md) |
| 2026-11-14 | [Antarctica: US employee pay, sourcing and the foreign earned income exclusion](2026-11-14-antarctica-us-employment-reference.md) |
| 2026-11-14 | [Bermuda occupational-pension contribution controls](2026-11-14-bermuda-occupational-pension-controls.md) |
| 2026-11-14 | [Bermuda social-insurance contribution controls](2026-11-14-bermuda-social-insurance-controls.md) |
| 2026-11-14 | [Bermuda payroll rate and filing controls](2026-11-14-bermuda-payroll-controls.md) |
| 2026-11-14 | [Bermuda loss carryforward designation controls](2026-11-14-bermuda-loss-controls.md) |
| 2026-11-14 | [Bermuda ETA eligibility, limits and unresolved illustration](2026-11-14-bermuda-eta-controls.md) |
| 2026-11-14 | [Bermuda CIT registration, filing and payment controls](2026-11-14-bermuda-cit-filing-payment.md) |
| 2026-11-14 | [Bermuda tax-system screening and evidence boundaries](2026-11-14-bermuda-tax-system-screening.md) |
| 2026-11-14 | [Cayman economic substance notification and return procedures](2026-11-14-cayman-es-filing-procedures.md) |
| 2026-11-14 | [Cayman holding-company economic substance classifications](2026-11-14-cayman-holding-company-es.md) |
| 2026-11-14 | [New Zealand company imputation account and IR4J reconciliation](2026-11-14-new-zealand-company-ica-ir4j.md) |
| 2026-11-14 | [New Zealand company cash dividends and resident withholding](2026-11-14-new-zealand-company-dividend-rwt-core.md) |
| 2026-11-14 | [New Zealand company reporting, audit and annual reports](2026-11-14-new-zealand-company-reporting-core.md) |
| 2026-11-14 | [New Zealand company capital, records and shareholder decisions](2026-11-14-new-zealand-company-capital-records.md) |
| 2026-11-13 | [New Zealand company incorporation and register annual return](2026-11-13-new-zealand-company-register-core.md) |
| 2026-11-13 | [New Zealand ordinary company income tax and 2026 IR4](2026-11-13-new-zealand-company-ir4.md) |
| 2026-11-13 | [New Zealand GST registration, timing and return boxes](2026-11-13-new-zealand-gst-core.md) |
| 2026-11-13 | [New Zealand annual IR3 reconciliation and standard provisional handoff](2026-11-13-new-zealand-annual-ir3-provisional.md) |
| 2026-11-13 | [New Zealand exempt ESS share and trustee meanings](2026-11-13-new-zealand-exempt-ess-share-trustee.md) |
| 2026-11-13 | [New Zealand exempt employee share scheme conditions and disclosure](2026-11-13-new-zealand-exempt-employee-share-schemes.md) |
| 2026-11-13 | [New Zealand CAE and EDW eligibility correction](2026-11-13-new-zealand-cae-edw-eligibility.md) |
| 2026-11-13 | [New Zealand ordinary NSW, CAE and EDW payroll methods](2026-11-13-new-zealand-ordinary-special-codes.md) |
| 2026-11-13 | [New Zealand employee share schemes, funding and timing](2026-11-13-new-zealand-employee-share-schemes.md) |
| 2026-11-12 | [New Zealand payroll records, corrections and penalty boundaries](2026-11-12-new-zealand-payroll-records-corrections-penalties.md) |
| 2026-11-12 | [New Zealand KiwiSaver administration and source qualifications](2026-11-12-new-zealand-kiwisaver-administration.md) |
| 2026-11-12 | [New Zealand deduction notices and protected earnings](2026-11-12-new-zealand-deduction-notices-protected-earnings.md) |
| 2026-11-12 | [New Zealand tailored codes and extra-pay calculations](2026-11-12-new-zealand-tailored-codes-extra-pay.md) |
| 2026-11-12 | [New Zealand ordinary PAYE and student-loan calculations](2026-11-12-new-zealand-ordinary-paye-student-loans.md) |
| 2026-11-12 | [New Zealand 2026-27 employer payroll and contribution boundaries](2026-11-12-new-zealand-employer-payroll.md) |
| 2026-11-12 | [Andorra minimum-wage periods and CASS supplement limits](2026-11-12-andorra-minimum-wage-cass-supplement.md) |
| 2026-11-12 | [Andorra payroll withholding and CASS workflow](2026-11-12-andorra-payroll-cass-workflow.md) |
| 2026-11-12 | [Selected provisions in the retrieved OHADA Code](2026-11-12-ohada-code-practice-independence.md) |
| 2026-11-12 | [Retrieved OHADA ethics and quality tools](2026-11-12-ohada-ethics-quality-tools.md) |
| 2026-11-12 | [Selected OHADA professional standards, ethics and quality assurance](2026-11-12-ohada-professional-framework.md) |
| 2026-11-12 | [Selected OHADA statutory audit appointment rules](2026-11-12-ohada-statutory-audit-appointments.md) |
| 2026-11-12 | [Selected OHADA accounting regimes, timetables and records](2026-11-12-ohada-accounting-regimes-records.md) |
| 2026-11-12 | [Kiribati business-statute data-protection amendments](2026-11-12-kiribati-company-data-amendments.md) |
| 2026-11-12 | [Annual company reporting in Cameroon, Côte d’Ivoire and Comoros](2026-11-12-ohada-reporting-cameroon-cote-divoire-comoros.md) |
| 2026-11-11 | [Kiribati KPF original amendments and employer-source conflicts](2026-11-11-kiribati-kpf-law-and-employer-conflicts.md) |
| 2026-11-11 | [Kiribati foreign-investment law, fees and certificate conditions](2026-11-11-kiribati-foreign-investment-law.md) |
| 2026-11-11 | [Kiribati business and employer registration scope](2026-11-11-kiribati-business-and-employer-registration.md) |
| 2026-11-11 | [Ghana overview and property source scope](2026-11-11-ghana-overview-and-property-scope.md) |
| 2026-11-11 | [Ghana corporate income, withholding and period scope](2026-11-11-ghana-corporate-income-withholding-and-period-scope.md) |
| 2026-11-11 | [Ghana formation and reporting scope](2026-11-11-ghana-formation-and-reporting-scope.md) |
| 2026-11-11 | [Ghana VAT Free Zone and imported-service scope](2026-11-11-ghana-vat-free-zone-and-imported-service-scope.md) |
| 2026-11-11 | [Ghana VAT and pension source reconciliation](2026-11-11-ghana-vat-pension-reconciliation.md) |
| 2026-11-11 | [Gabon payroll and social contribution reconciliation](2026-11-11-gabon-payroll-reconciliation.md) |
| 2026-11-11 | [Gabon overview and historical VAT reconciliation](2026-11-11-gabon-overview-vat-reconciliation.md) |
| 2026-11-11 | [Gabon corporate tax reconciliation against CGI 2025](2026-11-11-gabon-cgi-2025-reconciliation.md) |
| 2026-11-11 | [Gabon provisions enacted for 2026](2026-11-11-gabon-2026-finance-law.md) |
| 2026-11-11 | [Gabon national SARL capital and statutes](2026-11-11-gabon-national-sarl-capital.md) |
| 2026-11-11 | [Senegal and Congo national SARL capital rules](2026-11-11-senegal-congo-national-sarl-capital.md) |
| 2026-11-11 | [OHADA annual decisions and registry deposits](2026-11-11-ohada-annual-reporting-and-benin-capital.md) |
| 2026-11-11 | [Armenia R&D salary withholding period and eligibility](2026-11-11-armenia-rd-salary-period.md) |
| 2026-11-11 | [Laos reduced profit-tax rates under the revised Income Tax Law](2026-11-11-laos-reduced-profit-tax-rates.md) |
| 2026-11-11 | [Laos enterprise social security contributions](2026-11-11-laos-enterprise-social-security.md) |
| 2026-11-11 | [Turkmenistan VAT reporting and payment exceptions](2026-11-11-turkmenistan-vat-payment-exceptions.md) |
| 2026-11-11 | [Turkmenistan youth-enterprise relief and corporate reporting](2026-11-11-turkmenistan-youth-relief-and-reporting.md) |
| 2026-11-11 | [Turkmenistan enterprise registration and joint-stock reporting](2026-11-11-turkmenistan-enterprise-registration.md) |
| 2026-11-11 | [Oman social protection commencement and employer contributions](2026-11-11-oman-social-protection-commencement.md) |
| 2026-11-11 | [Spain and Croatia top-up tax scope and filing](2026-11-11-spain-and-croatia-top-up-tax.md) |
| 2026-11-11 | [Thailand top-up tax scope, reporting and payment](2026-11-11-thailand-top-up-tax.md) |
| 2026-11-11 | [Vanuatu financial account reporting and filing dates](2026-11-11-vanuatu-financial-account-reporting.md) |
| 2026-11-11 | [Vanuatu VAT, local company incorporation and reporting](2026-11-11-vanuatu-vat-formation-and-reporting.md) |
| 2026-11-11 | [Vanuatu ordinary income tax, rent tax and provident fund contributions](2026-11-11-vanuatu-income-rent-tax-and-vnpf.md) |
| 2026-11-11 | [Jersey crypto-asset reporting from 1 January 2026](2026-11-11-jersey-carf-reporting.md) |
| 2026-11-11 | [Montserrat customs, consumption tax and investment incentives](2026-11-11-montserrat-customs-and-incentives.md) |
| 2026-11-11 | [Montserrat property tax, landholding and stamp duty](2026-11-11-montserrat-property-and-landholding.md) |
| 2026-11-11 | [Montserrat income tax, PAYE and withholding](2026-11-11-montserrat-income-and-withholding.md) |
| 2026-11-11 | [Montserrat company formation and reporting](2026-11-11-montserrat-formation-reporting.md) |
| 2026-11-11 | [Spain's reduced RETA contribution in 2025 and 2026](2026-11-11-spain-reta-reduced-contribution.md) |
| 2026-11-11 | [Saint Kitts and Nevis special regimes](2026-11-11-saint-kitts-and-nevis-special-regimes.md) |
| 2026-11-11 | [Saint Kitts and Nevis VAT, customs, property and formation](2026-11-11-saint-kitts-and-nevis-vat-customs-property-formation.md) |
| 2026-11-11 | [Saint Kitts and Nevis income tax and payroll](2026-11-11-saint-kitts-and-nevis-income-and-payroll.md) |
| 2026-11-11 | [British Virgin Islands income tax, payroll and company reporting](2026-11-11-bvi-income-payroll-and-reporting.md) |
| 2026-11-11 | [Cayman Islands public pension funding](2026-11-11-cayman-public-pension-funding.md) |
| 2026-11-11 | [Cayman Islands property filings, appeals and concessions](2026-11-11-cayman-property-filings-and-concessions.md) |
| 2026-11-11 | [Cayman Islands customs and visitor charges](2026-11-11-cayman-customs-and-visitor-charges.md) |
| 2026-11-11 | [Cayman Islands withholding and cross-border rules](2026-11-11-cayman-withholding-and-cross-border.md) |
| 2026-11-11 | [Cayman Islands formation and reporting](2026-11-11-cayman-formation-and-reporting.md) |
| 2026-11-11 | [Cayman Islands payroll and mandatory contributions](2026-11-11-cayman-payroll-and-contributions.md) |
| 2026-11-11 | [Cayman Islands tax-system scope](2026-11-11-cayman-tax-system-scope.md) |
| 2026-11-11 | [Niue registration, licensing and ownership notices](2026-11-11-niue-registration-and-ownership.md) |
| 2026-11-10 | [Anguilla income tax scope and Social Security guidance](2026-11-10-anguilla-income-and-contributions.md) |
| 2026-11-10 | [Domestic income tax scope in Bermuda and the Turks and Caicos Islands](2026-11-10-domestic-income-tax-scope.md) |
| 2026-11-10 | [Cayman Islands property and equity transfer duties](2026-11-10-cayman-property-duties.md) |
| 2026-11-10 | [Bahamas National Insurance rates, ceilings and reporting](2026-11-10-bahamas-national-insurance.md) |
| 2026-11-10 | [Bahamas domestic personal income tax scope](2026-11-10-bahamas-personal-income-tax.md) |
| 2026-11-04 | [Tokelau: historical source and monetary reference](2026-11-04-tokelau-historical-source-reference.md) |
| 2026-11-03 | [Bolivia: ordinary-company corporate income tax reference](2026-11-03-bolivia-corporate-reference.md) |
| 2026-11-02 | [Australia: resident rate cases and minimum-wage timing](2026-11-02-australia-rates-worked-cases.md) |
| 2026-10-31 | [IO, UM and HM: conditional territorial source references](2026-10-31-absent-territory-scope-references.md) |
| 2026-10-30 | [Saint-Martin: conditional individual investment reference](2026-10-30-saint-martin-individual-investment-reference.md) |
| 2026-10-30 | [French Polynesia: conditional salary CST reference](2026-10-30-polynesia-salary-cst-reference.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: recovered employer declaration sources](2026-10-30-saint-pierre-recovered-employer-sources.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: territorial versions and assessment branches](2026-10-30-saint-pierre-territorial-assessment.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: self-employed income declaration intake](2026-10-30-saint-pierre-independent-income-intake.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: professional income provisional contributions](2026-10-30-saint-pierre-professional-income.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: annual contribution reconciliation](2026-10-30-saint-pierre-annual-reconciliation.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: pension references and dated CPS procedures](2026-10-30-saint-pierre-contribution-mechanics.md) |
| 2026-10-30 | [Saint Pierre and Miquelon: conditional social contributions reference](2026-10-30-saint-pierre-social-contributions-reference.md) |
| 2026-10-30 | [South Georgia and South Sandwich Islands: conditional ordinary income tax reference](2026-10-30-south-georgia-ordinary-income-tax-reference.md) |
| 2026-10-28 | [Guernsey: conditional personal allowance withdrawal reference](2026-10-28-guernsey-personal-allowance-reference.md) |
| 2026-10-28 | [Solomon Islands: conditional monthly NPF contribution reference](2026-10-28-solomon-npf-contribution-reference.md) |
| 2026-10-28 | [Tuvalu: conditional ordinary monthly NPF contribution reference](2026-10-28-tuvalu-npf-contribution-reference.md) |
| 2026-10-28 | [Marshall Islands: selected amended Retirement Fund reference](2026-10-28-marshall-retirement-contribution-reference.md) |
| 2026-10-29 | [French overseas DOM and decote: separate rounded component](2026-10-29-french-dom-decote-rounded-component.md) |
| 2026-10-29 | [Faroe Islands: conditional municipal income tax reference](2026-10-29-faroe-municipal-income-tax-reference.md) |
| 2026-10-29 | [New Caledonia: conditional ordinary one-part IRPP reference](2026-10-29-new-caledonia-ordinary-irpp-reference.md) |
| 2026-10-27 | [Svalbard: conditional annual wage-band reference](2026-10-27-svalbard-annual-wage-reference.md) |
| 2026-10-27 | [Greenland: conditional scale income reference](2026-10-27-greenland-scale-income-reference.md) |
| 2026-10-27 | [Faroe Islands: conditional national income tax table reference](2026-10-27-faroe-national-income-tax-table-reference.md) |
| 2026-10-27 | [Aruba: conditional annual income tax table reference](2026-10-27-aruba-annual-income-tax-table-reference.md) |
| 2026-10-27 | [French overseas reductions: retained statutory bodies and amendment reconciliation](2026-10-27-french-overseas-statutory-sources.md) |
| 2026-10-27 | [French Guiana, Martinique, Mayotte and Réunion: conditional overseas income tax reduction references](2026-10-27-other-dom-overseas-income-tax-reduction-references.md) |
| 2026-10-27 | [Guadeloupe: conditional overseas income tax reduction reference](2026-10-27-guadeloupe-overseas-income-tax-reduction-reference.md) |
| 2026-10-27 | [Grenada: conditional annual employment income reference](2026-10-27-grenada-annual-employment-income-reference.md) |
| 2026-10-27 | [Nauru: conditional corporate annual-return date reference](2026-10-27-nauru-corporate-annual-return-reference.md) |
| 2026-10-27 | [Antigua and Barbuda: annual Education Levy source worksheet](2026-10-27-antigua-education-levy-reference.md) |
| 2026-10-26 | [Guam, NMI and US Virgin Islands: ordinary employer Additional Medicare payment reference](2026-10-26-territorial-additional-medicare-payment-reference.md) |
| 2026-10-26 | [Palau: conditional corporate records and annual report reference](2026-10-26-palau-corporate-records-annual-report-reference.md) |
| 2026-10-26 | [Montserrat: nominal monthly Social Security reference](2026-10-26-montserrat-monthly-social-security-reference.md) |
| 2026-10-25 | [Guam, NMI and US Virgin Islands: annual Additional Medicare references](2026-10-25-territorial-additional-medicare-references.md) |
| 2026-10-25 | [Puerto Rico: separate ordinary OASDI and Medicare references](2026-10-25-puerto-rico-ordinary-fica-references.md) |
| 2026-10-25 | [American Samoa: ordinary Medicare reference](2026-10-25-american-samoa-ordinary-medicare-reference.md) |
| 2026-10-25 | [Guam, NMI and US Virgin Islands: ordinary Medicare references](2026-10-25-guam-nmi-usvi-ordinary-medicare-references.md) |
| 2026-10-25 | [Guam, NMI and US Virgin Islands: ordinary OASDI references](2026-10-25-guam-nmi-usvi-oasdi-annual-wage-base-references.md) |
| 2026-10-25 | [American Samoa: ordinary OASDI annual wage-base reference](2026-10-25-american-samoa-oasdi-annual-wage-base-reference.md) |
| 2026-10-25 | [Gibraltar: ordinary weekly Social Insurance published-profile reference](2026-10-25-gibraltar-weekly-social-insurance-reference.md) |
| 2026-10-24 | [Falkland Islands: ordinary weekly retirement-pension reference](2026-10-24-falkland-retirement-pensions-weekly-reference.md) |
| 2026-10-24 | [Falkland Islands: ordinary annual employment income reference](2026-10-24-falkland-annual-employment-income.md) |
| 2026-10-24 | [Saint Lucia monthly National Insurance administrative reference](2026-10-24-saint-lucia-national-insurance-reference.md) |
| 2026-10-24 | [Saint Kitts and Nevis monthly Social Security source reconciliation](2026-10-24-saint-kitts-social-security-reconciliation.md) |
| 2026-10-24 | [Antigua and Barbuda monthly medical-benefits reference](2026-10-24-antigua-medical-benefits-reference.md) |
| 2026-10-24 | [Antigua and Barbuda monthly Social Security reference](2026-10-24-antigua-social-security-reference.md) |
| 2026-10-24 | [St Helena island conditional annual salary reference](2026-10-24-st-helena-employment-income-reference.md) |
| 2026-10-24 | [Niue private company annual reporting reference](2026-10-24-niue-company-reporting-reference.md) |
| 2026-10-24 | [Cook Islands ordinary PAYE reference](2026-10-24-cook-islands-paye-reference.md) |
| 2026-10-24 | [Cook Islands: ordinary CINSF contribution reference](2026-10-24-cook-islands-cinsf-reference.md) |
| 2026-10-24 | [Cook Islands: ordinary company tax and VAT components](2026-10-24-cook-islands-company-tax-vat.md) |
| 2026-10-24 | [Cook Islands: domestic company registry and reporting](2026-10-24-cook-islands-company-registry.md) |
| 2026-10-24 | [Christmas Island and Cocos: ordinary PAYG withholding and reporting](2026-10-24-indian-ocean-payg-withholding.md) |
| 2026-10-23 | [Christmas Island and Cocos: ordinary personal-super deduction worksheet](2026-10-23-indian-ocean-personal-super-deduction.md) |
| 2026-10-23 | [Christmas Island and Cocos: ordinary concessional-cap and excess worksheet](2026-10-23-indian-ocean-concessional-cap.md) |
| 2026-10-23 | [Christmas Island and Cocos: reportable super input reconciliation](2026-10-23-indian-ocean-reportable-super.md) |
| 2026-10-23 | [Christmas Island and Cocos: surviving-spouse Medicare surcharge](2026-10-23-indian-ocean-survivor-surcharge.md) |
| 2026-10-23 | [Christmas Island and Cocos: family and period Medicare surcharge](2026-10-23-indian-ocean-family-surcharge.md) |
| 2026-10-23 | [Christmas Island and Cocos: ordinary single-person Medicare surcharge](2026-10-23-indian-ocean-surcharge.md) |
| 2026-10-23 | [Christmas Island and Cocos: ordinary Medicare levy reductions](2026-10-23-indian-ocean-medicare.md) |
| 2026-10-23 | [Christmas Island and Cocos: restored reviewed examples and SG routing](2026-10-23-indian-ocean-restored-review.md) |
| 2026-10-20 | [Norfolk Island and Australian transfer pricing](2026-10-20-norfolk-transfer-pricing.md) |
| 2026-10-21 | [Norfolk Island: selected UK treaty conditions and MLI matching](2026-10-21-norfolk-uk-treaty-relief.md) |
| 2026-10-21 | [Christmas Island and Cocos employer super operations](2026-10-21-indian-ocean-super-operations.md) |
| 2026-10-21 | [Christmas Island and Cocos employer super guarantee](2026-10-21-indian-ocean-super-guarantee.md) |
| 2026-10-21 | [Christmas Island and Cocos work expenses and zone relief](2026-10-21-indian-ocean-deductions-zone.md) |
| 2026-10-21 | [Christmas Island and Cocos selected individual income tax](2026-10-21-indian-ocean-income-tax.md) |
| 2026-10-21 | [Christmas Island and Cocos tax-system boundaries](2026-10-21-indian-ocean-tax-scope.md) |
| 2026-10-18 | [Shared transfer-pricing method selection and evidence gates](2026-10-18-transfer-pricing-workflow.md) |
| 2026-10-18 | [Norfolk Island tax records and retention](2026-10-18-norfolk-tax-records.md) |
| 2026-10-18 | [Norfolk tax interest and shared Australian compliance corrections](2026-10-18-norfolk-tax-interest.md) |
| 2026-10-18 | [Norfolk Island tax penalties, disclosure and remission](2026-10-18-norfolk-tax-penalties-remission.md) |
| 2026-10-18 | [Norfolk assessment amendments, objections and shared Australian routing](2026-10-18-norfolk-tax-amendments-objections.md) |
| 2026-10-18 | [Norfolk Island annual income-tax returns and filing controls](2026-10-18-norfolk-return-filing.md) |
| 2026-10-18 | [Norfolk Island capital gains, losses and foreign-resident property](2026-10-18-norfolk-cgt.md) |
| 2026-10-18 | [Norfolk Island dividend, interest and royalty withholding](2026-10-18-norfolk-investment-withholding.md) |
| 2026-10-18 | [Australian foreign-income mandatory fact gates](2026-10-18-au-foreign-income-fact-gates.md) |
| 2026-10-18 | [Norfolk foreign income and shared Australian offset corrections](2026-10-18-norfolk-foreign-income.md) |
| 2026-10-18 | [Norfolk Island employer fringe benefits tax](2026-10-18-norfolk-fbt.md) |
| 2026-10-18 | [Norfolk Island ordinary rates and annual waste charges](2026-10-18-norfolk-annual-rates.md) |
| 2026-10-18 | [Norfolk Island local and federal review routes](2026-10-18-norfolk-review-routes.md) |
| 2026-10-18 | [Norfolk Island land fees and business transaction levies](2026-10-18-norfolk-property-transfers.md) |
| 2026-10-18 | [Norfolk Island company registration, records and reporting](2026-10-18-norfolk-company-administration.md) |
| 2026-10-18 | [Norfolk Island imports, entry and biosecurity costs](2026-10-18-norfolk-imports.md) |
| 2026-10-17 | [Norfolk Island employment pay, leave and payslips](2026-10-17-norfolk-employment-pay.md) |
| 2026-10-17 | [Norfolk Island PAYG withholding and payroll reporting](2026-10-17-norfolk-payg-withholding.md) |
| 2026-10-17 | [Norfolk Island company rates, losses and franking](2026-10-17-norfolk-company-tax.md) |
| 2026-10-17 | [Norfolk Island Medicare levy, surcharge and low income offset](2026-10-17-norfolk-medicare-offsets.md) |
| 2026-10-17 | [Norfolk Island individual income tax, deductions and zone offset](2026-10-17-norfolk-income-tax.md) |
| 2026-10-17 | [Norfolk Island GST: connection, registration and exports](2026-10-17-norfolk-gst.md) |
| 2026-10-17 | [Norfolk Island tax application and employer super](2026-10-17-norfolk-tax-scope-super.md) |
| 2026-10-17 | [BES warehouses and HDE: permissions, tax bridges and export pointers](2026-10-17-bes-warehouses-hde.md) |
| 2026-10-17 | [BES penalties: statutory ceilings, policy and correction boundaries](2026-10-17-bes-penalties-corrections.md) |
| 2026-10-17 | [BES personal imports: separate reliefs, ages and indivisible goods](2026-10-17-bes-personal-import-relief.md) |
| 2026-10-17 | [BES customs debt and remedies: events, permissions and separate clocks](2026-10-17-bes-customs-debt-remedies.md) |
| 2026-10-17 | [BES customs clearance: separate declarations, storage and permissions](2026-10-17-bes-customs-clearance.md) |
| 2026-10-17 | [BES customs valuation and excise: distinct bases and delegated controls](2026-10-17-bes-customs-excise.md) |
| 2026-10-17 | [Sint Eustatius tourism tax: separate branches, exemptions and clocks](2026-10-17-bes-statia-tourist-tax.md) |
| 2026-10-17 | [BES tax-system scope, local powers and inheritance connections](2026-10-17-bes-system-inheritance-scope.md) |
| 2026-10-17 | [Cross-border coordination: source precedence and unresolved conditions](2026-10-17-cross-border-source-contract.md) |
| 2026-10-17 | [BES gambling tax: distinct persons, bases and collection branches](2026-10-17-bes-gambling-tax.md) |
| 2026-10-17 | [BES double-tax relief: separate instruments and directional methods](2026-10-17-bes-double-tax-relief.md) |
| 2026-10-17 | [BES compliance: distinct deadlines and older collection policy](2026-10-17-bes-tax-compliance.md) |
| 2026-10-17 | [BES transfers: market value, ABB and document registration](2026-10-17-bes-transfer-tax.md) |
| 2026-10-17 | [BES entities: residence decisions, distributions and minimum-tax scope](2026-10-17-bes-corporate-distributions.md) |
| 2026-10-17 | [BES contributions and payroll: separate bases and source discrepancies](2026-10-17-bes-social-payroll.md) |
| 2026-10-17 | [BES personal income tax: tariff, credits and unresolved home relief](2026-10-17-bes-personal-income-reference.md) |
| 2026-10-17 | [BES property references: accepted revision and own-home policy scope](2026-10-17-bes-property-references.md) |
| 2026-10-17 | [BES company references: accepted revision and verification limits](2026-10-17-bes-company-references.md) |
| 2026-10-16 | [Finland: 2025 income, contribution and business corrections](2026-10-16-finland-2025-income-corrections.md) |
| 2026-10-16 | [Åland charges and Finland collection corrections](2026-10-16-aland-charges-finland-collection.md) |
| 2026-10-16 | [Åland income tax: separate bases and statutory settlement](2026-10-16-aland-income-bases.md) |
| 2026-10-16 | [Åland: territorial exceptions and operative periods](2026-10-16-aland-tax-scope.md) |
| 2026-10-16 | [Jersey: annual parish rates, assessed quarters and liability](2026-10-16-jersey-parish-rates.md) |
| 2026-10-16 | [Jersey: property transaction and probate mechanisms](2026-10-16-jersey-property-transactions.md) |
| 2026-10-15 | [Jersey: Class 1 earnings, rounding and ITIS conditions](2026-10-15-jersey-class1-earnings.md) |
| 2026-10-15 | [Jersey: GST recovery, enacted Pillar Two and formation conditions](2026-10-15-jersey-gst-mcit-formation.md) |
| 2026-10-15 | [Jersey: corporate adjustments, company payments and income-tax compliance](2026-10-15-jersey-corporate-compliance.md) |
| 2026-10-15 | [Palau: land-fee scope and filing sources remain unresolved](2026-10-15-palau-land-fee-source-boundaries.md) |
| 2026-10-15 | [Palau: corporation regulations and commencement sources](2026-10-15-palau-corporations-source-chain.md) |
| 2026-10-14 | [Foundation guides: fork provenance and review status](2026-10-14-foundation-provenance.md) |
| 2026-10-13 | [Palau: investment and reporting source boundaries](2026-10-13-palau-investment-source-boundaries.md) |
| 2026-10-12 | [Falkland Islands: correction order and defence-employment source chain](2026-10-12-falkland-correction-designation-sources.md) |
| 2026-10-12 | [Anguilla: registration references and publication controls](2026-10-12-anguilla-publication-controls.md) |
| 2026-10-12 | [Falkland Islands: payroll formula and Medical Services Tax source limits](2026-10-12-falkland-payroll-formula-sources.md) |
| 2026-10-12 | [Falkland Islands: pension wording, dated amounts and applied company law](2026-10-12-falkland-source-boundaries.md) |
| 2026-10-12 | [Palau: healthcare and pension source boundaries](2026-10-12-palau-healthcare-pension-sources.md) |
| 2026-10-12 | [Source evidence: PDF omissions and document identity](2026-10-12-source-evidence-limits.md) |
| 2026-10-11 | [Jersey: Class 2 contribution branches and startup reconciliation](2026-10-11-jersey-class2.md) |
| 2026-10-11 | [Jersey: ordinary pension-holder contribution deduction](2026-10-11-jersey-pension-deduction.md) |
| 2026-10-11 | [Jersey: first sourced tax-topic pack](2026-10-11-jersey-core-pack.md) |
| 2026-10-08 | [Digital services tax: repeal, cut-offs and UK mechanics](2026-10-08-digital-services-tax-status.md) |
| 2026-10-06 | [US treaties: Israel rules](2026-10-06-us-israel-treaty-rules.md) |
| 2026-10-06 | [US treaties: South Korea rules](2026-10-06-us-south-korea-treaty-rules.md) |
| 2026-10-06 | [US treaties: Mexico rules](2026-10-06-us-mexico-treaty-rules.md) |
| 2026-10-06 | [US treaties: Switzerland rules](2026-10-06-us-switzerland-treaty-rules.md) |
| 2026-10-06 | [US payments to Singapore: withholding defaults](2026-10-06-us-singapore-withholding-rules.md) |
| 2026-10-06 | [US treaties: Ireland rules](2026-10-06-us-ireland-treaty-rules.md) |
| 2026-10-06 | [US treaties: Netherlands rules](2026-10-06-us-netherlands-treaty-rules.md) |
| 2026-10-06 | [US treaties: Australia rules](2026-10-06-us-australia-treaty-rules.md) |
| 2026-10-05 | [US treaties: France rules](2026-10-05-us-france-treaty-rules.md) |
| 2026-10-05 | [US treaties: Germany rules](2026-10-05-us-germany-treaty-rules.md) |
| 2026-10-05 | [US treaties: UK rules](2026-10-05-us-uk-treaty-rules.md) |
| 2026-10-05 | [US treaties: Japan rules](2026-10-05-us-japan-treaty-rules.md) |
| 2026-10-05 | [US treaties: Canada and India rules](2026-10-05-us-canada-india-treaty-rules.md) |
| 2026-09-09 | [Where the defects actually were](2026-09-09-where-the-defects-actually-were.md) |
| 2026-09-09 | [What the six VAT errors had in common](2026-09-09-what-the-six-vat-errors-had-in-common.md) |
| 2026-09-09 | [What "verified" means here, and what it does not](2026-09-09-what-verified-means-here-and-what-it-does-not.md) |
| 2026-09-09 | [A "last verified" date is a falsifiable claim](2026-09-09-a-last-verified-date-is-a-falsifiable-claim.md) |
| 2026-09-09 | [A guide can cite its source faithfully and still be incomplete](2026-09-09-a-guide-can-cite-its-source-faithfully-and-still-be.md) |
| 2026-09-09 | [Three ways a guide comes to name three heads, and what each costs to fix](2026-09-09-three-ways-a-guide-comes-to-name-three-heads-and-what-each.md) |
| 2026-09-09 | [Fixing a figure once is not fixing it](2026-09-09-fixing-a-figure-once-is-not-fixing-it.md) |
| 2026-09-09 | [One defect that needs no script](2026-09-09-one-defect-that-needs-no-script.md) |
| 2026-09-09 | [The article you find first may not be the article that governs](2026-09-09-the-article-you-find-first-may-not-be-the-article-that.md) |
| 2026-09-10 | [Most of the corpus's citations are secondary, and it shows](2026-09-10-most-of-the-corpus-s-citations-are-secondary-and-it-shows.md) |
| 2026-09-10 | [An allowlist can be wrong upwards, and that error never reports itself](2026-09-10-an-allowlist-can-be-wrong-upwards-and-that-error-never.md) |
| 2026-09-10 | [A citation can name the right statute and still mislead](2026-09-10-a-citation-can-name-the-right-statute-and-still-mislead.md) |
| 2026-09-10 | [The queue read 1, and that was the strongest evidence it was broken](2026-09-10-the-queue-read-1-and-that-was-the-strongest-evidence-it-was.md) |
| 2026-09-10 | [Reading the statute changes the answer, and twice it nearly changed it wrongly](2026-09-10-reading-the-statute-changes-the-answer-and-twice-it-nearly.md) |
| 2026-09-10 | [A second heuristic tried and discarded: denied-but-still-asserted](2026-09-10-a-second-heuristic-tried-and-discarded-denied-but-still.md) |
| 2026-09-10 | [A cited domain can stop being what the citation says it is](2026-09-10-a-cited-domain-can-stop-being-what-the-citation-says-it-is.md) |
| 2026-09-10 | [Legal information institutes are not a class](2026-09-10-legal-information-institutes-are-not-a-class.md) |
| 2026-09-10 | [Why so much of this corpus cites PwC: some authorities cannot be read](2026-09-10-why-so-much-of-this-corpus-cites-pwc-some-authorities.md) |
| 2026-09-10 | [When every number in a guide comes from one place](2026-09-10-when-every-number-in-a-guide-comes-from-one-place.md) |
| 2026-09-10 | [A total and its parts, asserted twice, in the shape nothing was reading](2026-09-10-a-total-and-its-parts-asserted-twice-in-the-shape-nothing.md) |
| 2026-09-10 | [A blind spot fixed, that turned out to be empty](2026-09-10-a-blind-spot-fixed-that-turned-out-to-be-empty.md) |
| 2026-09-10 | [Togo: five guides, one PDF, and eleven figures that did not survive it](2026-09-10-togo-five-guides-one-pdf-and-eleven-figures-that-did-not.md) |
| 2026-09-10 | [And the checker called the revenue authority a commercial host](2026-09-10-and-the-checker-called-the-revenue-authority-a-commercial.md) |
| 2026-09-10 | [The reader that said a document was empty when it had not read it](2026-09-10-the-reader-that-said-a-document-was-empty-when-it-had-not.md) |
| 2026-09-10 | [Cote d'Ivoire: the same levy, counted at two levels of the same tax](2026-09-10-cote-d-ivoire-the-same-levy-counted-at-two-levels-of-the.md) |
| 2026-09-10 | [The same checker, tried a second time, discarded a second time](2026-09-10-the-same-checker-tried-a-second-time-discarded-a-second-time.md) |
| 2026-09-10 | [Guinea-Bissau: a guide filed under a tax the country does not have](2026-09-10-guinea-bissau-a-guide-filed-under-a-tax-the-country-does.md) |
| 2026-09-10 | [Myanmar: the bands were right and three whole charges were missing](2026-09-10-myanmar-the-bands-were-right-and-three-whole-charges-were.md) |
| 2026-09-10 | [Armenia, again: the second reviewer finding that was wrong](2026-09-10-armenia-again-the-second-reviewer-finding-that-was-wrong.md) |
| 2026-09-10 | [Vietnam: the guide named a ministry that had been abolished](2026-09-10-vietnam-the-guide-named-a-ministry-that-had-been-abolished.md) |
| 2026-09-10 | [San Marino: the file said its own totals were wrong, and it was right](2026-09-10-san-marino-the-file-said-its-own-totals-were-wrong-and-it.md) |
| 2026-09-10 | [San Marino again: the framing was right, the tax was half-described, and the citations pointed at a law that does not set the rates](2026-09-10-san-marino-again-the-framing-was-right-the-tax-was-half.md) |
| 2026-09-11 | [Six-jurisdiction source review, September 2026](2026-09-11-six-jurisdiction-source-review-september-2026.md) |
| 2026-09-11 | [Sierra Leone concurrent update and review](2026-09-11-sierra-leone-concurrent-update-and-review.md) |
| 2026-09-11 | [Armenia — the authority was one form submission away](2026-09-11-armenia-the-authority-was-one-form-submission-away.md) |
| 2026-09-11 | [Guinea — reaching the authority and finding it does not publish the law](2026-09-11-guinea-reaching-the-authority-and-finding-it-does-not.md) |
| 2026-09-11 | [A source-availability register for the rest of the queue](2026-09-11-a-source-availability-register-for-the-rest-of-the-queue.md) |
| 2026-09-11 | [Cape Verde — the operator contradicts the summary, and the code stays out of reach](2026-09-11-cape-verde-the-operator-contradicts-the-summary-and-the.md) |
| 2026-09-11 | [Two ways to manufacture a false "unreachable", both hit in one sitting](2026-09-11-two-ways-to-manufacture-a-false-unreachable-both-hit-in-one.md) |
| 2026-09-11 | [Nicaragua — the legal database is live, and it is not the one the links point at](2026-09-11-nicaragua-the-legal-database-is-live-and-it-is-not-the-one.md) |
| 2026-09-11 | [Nicaragua — five layers to the text, and the Code contradicts the guide](2026-09-11-nicaragua-five-layers-to-the-text-and-the-code-contradicts.md) |
| 2026-09-11 | [What the Code says that the guide did not](2026-09-11-what-the-code-says-that-the-guide-did-not.md) |
| 2026-09-11 | [OHADA capital rules require the national provisions too](2026-09-11-ohada-capital-rules-require-the-national-provisions-too.md) |
| 2026-09-11 | [Myanmar — three sources, all dead, so the entry is closed rather than open](2026-09-11-myanmar-three-sources-all-dead-so-the-entry-is-closed.md) |
| 2026-09-11 | [Two countries were being governed by a treaty they never joined](2026-09-11-two-countries-were-being-governed-by-a-treaty-they-never.md) |
| 2026-09-11 | [The membership check, run against every other régime — and what it turned up instead](2026-09-11-the-membership-check-run-against-every-other-regime-and.md) |
| 2026-09-11 | [The corpus contains its VAT guides twice, and three of the copies disagree about who reviewed them](2026-09-11-the-corpus-contains-its-vat-guides-twice-and-three-of-the.md) |
| 2026-09-11 | [Delaware's income tax guide was the gross receipts guide](2026-09-11-delaware-s-income-tax-guide-was-the-gross-receipts-guide.md) |
| 2026-09-11 | [Reading article 24 without articles 25 to 28](2026-09-11-reading-article-24-without-articles-25-to-28.md) |
| 2026-09-11 | [Cape Verde, resolved — the missing document was a repealed one](2026-09-11-cape-verde-resolved-the-missing-document-was-a-repealed-one.md) |
| 2026-09-11 | [The gazette can be wrong, and the digits-and-words rule caught it first](2026-09-11-the-gazette-can-be-wrong-and-the-digits-and-words-rule.md) |
| 2026-09-11 | [The repeal check, generalised — and what it found in Nigeria](2026-09-11-the-repeal-check-generalised-and-what-it-found-in-nigeria.md) |
| 2026-09-11 | [India — the same check, and two errors that predate the new Act](2026-09-11-india-the-same-check-and-two-errors-that-predate-the-new-act.md) |
| 2026-09-11 | [OHADA — one uniform act, fourteen guides, six mutually exclusive answers](2026-09-11-ohada-one-uniform-act-fourteen-guides-six-mutually.md) |
| 2026-09-11 | [PR 21 review corrections, 11 September 2026](2026-09-11-pr-21-review-corrections-11-september-2026.md) |
| 2026-09-12 | [Kuwait — a contradiction about *treatment*, which no rate check can see](2026-09-12-kuwait-a-contradiction-about-treatment-which-no-rate-check.md) |
| 2026-09-12 | [The OHADA sweep over-claimed twice, and the review caught both](2026-09-12-the-ohada-sweep-over-claimed-twice-and-the-review-caught.md) |
| 2026-09-12 | [Generalising the Kuwait defect into a detector, and what it cost to make honest](2026-09-12-generalising-the-kuwait-defect-into-a-detector-and-what-it.md) |
| 2026-09-12 | [Oman — the mechanism was named, and the name was the wrong one](2026-09-12-oman-the-mechanism-was-named-and-the-name-was-the-wrong-one.md) |
| 2026-09-12 | [Source-availability register — Oman](2026-09-12-source-availability-register-oman.md) |
| 2026-09-12 | [`category` — the spec requires it, CI does not check it, and the docs already say so](2026-09-12-category-the-spec-requires-it-ci-does-not-check-it-and-the.md) |
| 2026-09-12 | [The review caught a defect the correction introduced — for the second time](2026-09-12-the-review-caught-a-defect-the-correction-introduced-for.md) |
| 2026-09-12 | [Netherlands — the detector's second hit, and the title year is not the commencement year](2026-09-12-netherlands-the-detector-s-second-hit-and-the-title-year-is.md) |
| 2026-09-12 | [591 guides carry two "Talk to a verified accountant" sections](2026-09-12-591-guides-carry-two-talk-to-a-verified-accountant-sections.md) |
| 2026-09-12 | [Spain — the guide had the statute in hand and read one thing out of it](2026-09-12-spain-the-guide-had-the-statute-in-hand-and-read-one-thing.md) |
| 2026-09-12 | [Thailand — the authority's own account, and three different ways a source fails](2026-09-12-thailand-the-authority-s-own-account-and-three-different.md) |
| 2026-09-12 | [Two small corpus-wide defects, one fixed and one measured](2026-09-12-two-small-corpus-wide-defects-one-fixed-and-one-measured.md) |
| 2026-09-12 | [North Macedonia — a citation that named no instrument, and a date wrong by a year](2026-09-12-north-macedonia-a-citation-that-named-no-instrument-and-a.md) |
| 2026-09-12 | [The Pillar Two sweep, closed out](2026-09-12-the-pillar-two-sweep-closed-out.md) |
| 2026-09-12 | [The detector, pointed somewhere else — and the guard that came from reading](2026-09-12-the-detector-pointed-somewhere-else-and-the-guard-that-came.md) |
| 2026-09-12 | [24 VAT guides give no signal that their jurisdiction has an e-invoicing regime](2026-09-12-24-vat-guides-give-no-signal-that-their-jurisdiction-has-an.md) |
| 2026-09-12 | [Germany — checking a guide that turned out to be right, and the one thing it did not cite](2026-09-12-germany-checking-a-guide-that-turned-out-to-be-right-and.md) |
| 2026-09-12 | [Running the repository's own checkers, and what their output is now worth](2026-09-12-running-the-repository-s-own-checkers-and-what-their-output.md) |
| 2026-09-12 | [A tier-1 guide, and where this work stops](2026-09-12-a-tier-1-guide-and-where-this-work-stops.md) |
| 2026-09-12 | [A scan that would have produced five findings, all of them wrong](2026-09-12-a-scan-that-would-have-produced-five-findings-all-of-them.md) |
| 2026-09-12 | [Where the defects actually were, measured rather than asserted](2026-09-12-where-the-defects-actually-were-measured-rather-than.md) |
| 2026-09-12 | [The seven jurisdictions citing no authority — four of them had never been tried](2026-09-12-the-seven-jurisdictions-citing-no-authority-four-of-them.md) |
| 2026-09-12 | [Angola — the authority was live all along, and it corroborated twelve rows](2026-09-12-angola-the-authority-was-live-all-along-and-it-corroborated.md) |
| 2026-09-12 | [Angola, part two — article 20(3) settled it, and the hold was worth three pages](2026-09-12-angola-part-two-article-20-3-settled-it-and-the-hold-was.md) |
| 2026-09-12 | [Croatia — the guess was right and the detector still gets no credit](2026-09-12-croatia-the-guess-was-right-and-the-detector-still-gets-no.md) |
| 2026-09-12 | [Madagascar — the Angola move, tried and failed, which is also a result](2026-09-12-madagascar-the-angola-move-tried-and-failed-which-is-also-a.md) |
| 2026-09-12 | [North Macedonia — closing an open flag turned into the largest single-guide upgrade yet](2026-09-12-north-macedonia-closing-an-open-flag-turned-into-the.md) |
| 2026-09-12 | [Burundi — the negative result was the point, and the recitals page paid for the trip](2026-09-12-burundi-the-negative-result-was-the-point-and-the-recitals.md) |
| 2026-09-12 | [The "no DNS at all" list was partly measured against the wrong hostnames](2026-09-12-the-no-dns-at-all-list-was-partly-measured-against-the.md) |
| 2026-09-12 | [Central African Republic — a 442-page tax code behind a hostname nobody had tried](2026-09-12-central-african-republic-a-442-page-tax-code-behind-a.md) |
| 2026-09-12 | [Djibouti — reachable, and frozen in 2011, which is the Mauritania result got right first time](2026-09-12-djibouti-reachable-and-frozen-in-2011-which-is-the.md) |
| 2026-09-12 | [Vanuatu — the guides cited a dead host for years, and two live authorities were never tried](2026-09-12-vanuatu-the-guides-cited-a-dead-host-for-years-and-two-live.md) |
| 2026-09-12 | [Nothing in this repo asked whether a cited host exists, so 1,254 of them were resolved](2026-09-12-nothing-in-this-repo-asked-whether-a-cited-host-exists-so-1.md) |
| 2026-09-12 | [South Africa — a previous correction moved the URL to a host that does not exist](2026-09-12-south-africa-a-previous-correction-moved-the-url-to-a-host.md) |
| 2026-09-12 | [Chasing the eleven dead hosts, and declining to fix nine of them the fast way](2026-09-12-chasing-the-eleven-dead-hosts-and-declining-to-fix-nine-of.md) |
| 2026-09-12 | [Myanmar — the IRD publishes its rates in Burmese, and the CT guide had only the middle of the range](2026-09-12-myanmar-the-ird-publishes-its-rates-in-burmese-and-the-ct.md) |
| 2026-09-12 | [Four of the repo's own checkers, four hits, zero defects — and one of them defends a correct table](2026-09-12-four-of-the-repo-s-own-checkers-four-hits-zero-defects-and.md) |
| 2026-09-12 | [Guinea: the door was unlocked, and the register said the building was empty](2026-09-12-guinea-the-door-was-unlocked-and-the-register-said-the.md) |
| 2026-09-12 | [Turkmenistan: the guide's highest rate was 20%, and the statute's is 50%](2026-09-12-turkmenistan-the-guide-s-highest-rate-was-20-and-the.md) |
| 2026-09-12 | [Laos: five guides built on a law that was repealed part-way through their tax year](2026-09-12-laos-five-guides-built-on-a-law-that-was-repealed-part-way.md) |
| 2026-09-12 | [Myanmar formation: the ministry serves nothing, its registry serves the statute](2026-09-12-myanmar-formation-the-ministry-serves-nothing-its-registry.md) |
| 2026-09-12 | [Correction: the "39-byte empty document" was two different numbers, and I merged them](2026-09-12-correction-the-39-byte-empty-document-was-two-different.md) |
| 2026-09-12 | [Laos: the personal income tax scale, and what "two rate tables" turned out to mean](2026-09-12-laos-the-personal-income-tax-scale-and-what-two-rate-tables.md) |
| 2026-09-12 | [Andorra: the half that was wrong, and the statute that never held the answer](2026-09-12-andorra-the-half-that-was-wrong-and-the-statute-that-never.md) |
| 2026-09-12 | [Croatia: the safe harbours are not in the Act, and the formulas are JPEGs](2026-09-12-croatia-the-safe-harbours-are-not-in-the-act-and-the.md) |
| 2026-09-12 | [North Macedonia: a gap that was bibliographic, not substantive](2026-09-12-north-macedonia-a-gap-that-was-bibliographic-not-substantive.md) |
| 2026-09-12 | [Oman: a deadline with no support, and an authority that cannot answer its own question](2026-09-12-oman-a-deadline-with-no-support-and-an-authority-that.md) |
| 2026-09-12 | [Djibouti: four rates right, both totals wrong, and a whole regime missing](2026-09-12-djibouti-four-rates-right-both-totals-wrong-and-a-whole.md) |
| 2026-09-12 | [Turkmenistan: the gate on a rate lives in a different statute](2026-09-12-turkmenistan-the-gate-on-a-rate-lives-in-a-different-statute.md) |
| 2026-09-12 | [Oman, second pass: a row this branch wrote was already over-general](2026-09-12-oman-second-pass-a-row-this-branch-wrote-was-already-over.md) |
| 2026-09-12 | [Oman, fourth pass: the correction was made in one guide and the error was still in the other](2026-09-12-oman-fourth-pass-the-correction-was-made-in-one-guide-and.md) |
| 2026-09-12 | [Oman payroll: five branches, three carried, and a 9% charge nobody mentioned](2026-09-12-oman-payroll-five-branches-three-carried-and-a-9-charge.md) |
| 2026-09-12 | [Oman amendment check, 12 September 2026](2026-09-12-oman-amendment-check-12-september-2026.md) |
| 2026-09-12 | [Turkmenistan pension, deduction and company-law follow-up, 12 September 2026](2026-09-12-turkmenistan-pension-deduction-and-company-law-follow-up-12.md) |
| 2026-09-12 | [Angola, Burundi and Djibouti statutory follow-up, 12 September 2026](2026-09-12-angola-burundi-and-djibouti-statutory-follow-up-12.md) |
| 2026-09-12 | [12 September 2026: CAR Finance Acts and North Macedonian return forms](2026-09-12-12-september-2026-car-finance-acts-and-north-macedonian.md) |
| 2026-09-12 | [12 September 2026: Andorra form 900 and correction of the earlier IGI correction](2026-09-12-12-september-2026-andorra-form-900-and-correction-of-the.md) |
| 2026-09-12 | [12 September 2026: Pakistan, UK and Ireland repeal and transition checks](2026-09-12-12-september-2026-pakistan-uk-and-ireland-repeal-and.md) |
| 2026-09-12 | [Kuwait Zakat consistency correction, 13 September 2026](2026-09-12-kuwait-zakat-consistency-correction-13-september-2026.md) |
| 2026-09-29 | [South Africa: the reviewed 2026/27 table did not match SARS](2026-09-29-south-africa-the-reviewed-2026-27-table-did-not-match-sars.md) |
| 2026-10-11 | [Anguilla: GST and monthly employer/employee Universal Social Levy](2026-10-11-anguilla-gst-usl.md) |
| 2026-10-12 | [Country source readiness: Cook Islands, Niue and Caribbean Netherlands](2026-10-12-country-source-readiness.md) |
| 2026-10-12 | [Palau, Solomon Islands and Turks and Caicos: source readiness](2026-10-12-palau-solomon-tci-source-readiness.md) |
