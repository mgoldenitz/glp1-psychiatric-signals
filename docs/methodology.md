# Methodology

This page holds the method details, rules and validation tables. The summary and findings are in the [README](../README.md).

## Data

FAERS quarterly ASCII files, 2019 Q1 to the latest published quarter, and the Canada Vigilance extract dated 30 June 2026. Both are the same downloads used by [Safety Signal Explorer](https://github.com/mgoldenitz/safety-signal-explorer). This pipeline reads them from `~/ssx_data/raw` and builds its own database in `~/glp1_data`.

## Pipeline rules

The pipeline is adapted from Safety Signal Explorer. It uses:

* FAERS de-duplication by latest case version.
* Removal of FDA-deleted cases.
* Primary and secondary suspect drugs only.
* Whole-word drug matching on active ingredient and brand name.
* Reporting odds ratio (ROR), proportional reporting ratio (PRR, Evans criteria) and information component (IC025) from 2 x 2 tables.

## Exposures

Semaglutide, liraglutide and tirzepatide. Each is split by the indication on the drug row: type 2 diabetes, weight management, other, or unknown. When no indication is given, the brand decides (Wegovy, Saxenda and Zepbound are weight-management brands).

Compounded semaglutide and tirzepatide. No FAERS drug name in the first run said "compounded", so this subgroup is empty.

The GLP-1 class. This adds dulaglutide, exenatide and lixisenatide.

## Backgrounds

All other reports.

SGLT2 inhibitors: empagliflozin, dapagliflozin, canagliflozin, ertugliflozin and bexagliflozin.

SGLT2 inhibitors given for type 2 diabetes only. Empagliflozin and dapagliflozin are also used for heart failure and kidney disease, so this background removes those indications.

SGLT2 inhibitors are the active comparator. They treat the same disease and have no known psychiatric effect.

## Outcomes

Three groups of MedDRA preferred terms were written before any data were loaded. The terms are listed in `scripts/common.py` (`TERM_GROUPS`). Each term is also analysed on its own. MedDRA's Standardised MedDRA Queries need a licence, so the groups are an approximation.

Suicidal and self-injurious behaviour: suicidal ideation, suicide attempt, completed suicide, suicidal behaviour, intentional self-injury, self-injurious ideation, depression suicidal, suicide threat, intentional overdose, poisoning deliberate, self-destructive behaviour.

Depression: depression, depressed mood, major depression, depressive symptom, persistent depressive disorder, anhedonia, feeling of despair, dysthymic disorder.

Anxiety: anxiety, anxiety disorder, generalised anxiety disorder, panic attack, panic disorder, nervousness, fear, tension.

A report counts once per group, however many of its terms match.

Counts overlap. One report can count in more than one group, and it can count in a group and also in one of that group's terms. Do not add group counts together, and do not add group counts to term counts.

## Notoriety bias

The EMA review opened in July 2023 and media coverage followed. Media coverage can raise reporting by itself. The psychiatric results are therefore repeated for reports first received before July 2023 and from July 2023 onward. The background is limited to the same period.

## Reporter type

Most GLP-1 reports come from consumers, while SGLT2 inhibitor reports come more often from physicians. The FAERS psychiatric results are repeated within health-professional reports and within consumer reports. This subset analysis was added after the first run, when the depression result raised the question.

## Validation

Validation ran before any psychiatric result was read. Step 05 stops the run if a positive control fails.

Positive controls, GLP-1 drugs: nausea, vomiting, decreased appetite, pancreatitis, gallbladder disease and injection site reactions. Nausea is also checked for semaglutide, liraglutide and tirzepatide on their own.

Positive controls, SGLT2 inhibitors: ketoacidosis, genital fungal infection and Fournier's gangrene.

Comparator checks: nausea should be flagged against SGLT2 inhibitors. Ketoacidosis should not.

Negative controls: four reactions picked from a fixed candidate list of ten terms. The first four terms in list order with at least 10 GLP-1 reports in All FAERS are used. The list and the rule were fixed on 3 November 2026, before data were loaded. The four chosen were seasonal allergy, ligament sprain, Sunburn and rotator cuff syndrome.

The same four negative controls were added against the SGLT2 inhibitor background on 4 November 2026, after the first run. This calibration check shows how far that background moves the ROR of an unrelated reaction away from 1. It did not choose any control.

### Validation results

These rows are copied from `outputs/validation.csv`. Each ROR has a 95% confidence interval. "Reports" is the number of reports for the exposure and reaction pair. "Flagged" means the signal rule (ROR lower limit above 1, at least 3 reports) was met.

| Kind | Reaction | Exposure | Background | ROR (95% CI) | Reports | Flagged |
|---|---|---|---|---|---|---|
| Positive | Nausea | GLP-1 RA (any) | All FAERS | 4.00 (3.96 to 4.05) | 40,486 | True |
| Positive | Vomiting | GLP-1 RA (any) | All FAERS | 3.57 (3.52 to 3.62) | 22,464 | True |
| Positive | Decreased appetite | GLP-1 RA (any) | All FAERS | 3.22 (3.16 to 3.28) | 11,526 | True |
| Positive | Pancreatitis | GLP-1 RA (any) | All FAERS | 8.48 (8.20 to 8.77) | 5,625 | True |
| Positive | Gallbladder disease | GLP-1 RA (any) | All FAERS | 5.68 (5.41 to 5.96) | 3,076 | True |
| Positive | Injection site reactions | GLP-1 RA (any) | All FAERS | 6.31 (6.22 to 6.40) | 43,457 | True |
| Positive | Nausea | semaglutide | All FAERS | 5.31 (5.21 to 5.40) | 13,927 | True |
| Positive | Nausea | liraglutide | All FAERS | 4.04 (3.83 to 4.26) | 1,577 | True |
| Positive | Nausea | tirzepatide | All FAERS | 3.65 (3.60 to 3.71) | 19,200 | True |
| Positive | Ketoacidosis | SGLT2 inhibitor (any) | All FAERS | 764.89 (701.77 to 833.70) | 10,204 | True |
| Positive | Genital fungal infection | SGLT2 inhibitor (any) | All FAERS | 132.40 (106.79 to 164.15) | 753 | True |
| Positive | Fournier's gangrene | SGLT2 inhibitor (any) | All FAERS | 613.69 (553.85 to 680.00) | 1,979 | True |
| Comparator check | Nausea | GLP-1 RA (any) | SGLT2 inhibitors | 4.21 (4.04 to 4.39) | 40,486 | True |
| Comparator check | Ketoacidosis | GLP-1 RA (any) | SGLT2 inhibitors | 0.03 (0.02 to 0.03) | 1,653 | False |
| Negative | Seasonal allergy | GLP-1 RA (any) | All FAERS | 0.54 (0.46 to 0.63) | 165 | False |
| Negative | Ligament sprain | GLP-1 RA (any) | All FAERS | 0.53 (0.43 to 0.65) | 94 | False |
| Negative | Sunburn | GLP-1 RA (any) | All FAERS | 1.70 (1.44 to 1.99) | 155 | True |
| Negative | Rotator cuff syndrome | GLP-1 RA (any) | All FAERS | 0.79 (0.67 to 0.94) | 137 | False |
| Negative (SGLT2 calibration) | Seasonal allergy | GLP-1 RA (any) | SGLT2 inhibitors | 1.24 (0.84 to 1.83) | 165 | False |
| Negative (SGLT2 calibration) | Ligament sprain | GLP-1 RA (any) | SGLT2 inhibitors | 1.11 (0.68 to 1.82) | 94 | False |
| Negative (SGLT2 calibration) | Sunburn | GLP-1 RA (any) | SGLT2 inhibitors | 3.17 (1.72 to 5.85) | 155 | True |
| Negative (SGLT2 calibration) | Rotator cuff syndrome | GLP-1 RA (any) | SGLT2 inhibitors | 1.19 (0.78 to 1.80) | 137 | False |

## Indication groups

Each drug row gets one indication group. The rules run in this order:

1. If the indication text names a rule below, that rule decides. The rules are checked in this order: weight management, type 2 diabetes, then heart failure or kidney disease. Matching is by part of a word, in upper case. Weight management matches OBES, OVERWEIGHT, WEIGHT, BODY MASS INDEX or DIET. Type 2 diabetes matches DIABET, GLYCAEMI, GLYCEMI, BLOOD GLUCOSE, GLYCOSYLATED, HAEMOGLOBIN A1C, HEMOGLOBIN A1C, HYPERGLYC or INSULIN RESISTANCE. Heart failure or kidney disease matches HEART FAILURE, CARDIAC FAILURE, KIDNEY, RENAL, NEPHROPATHY or EJECTION FRACTION.
2. Indication text that matches no rule gives the group "other".
3. If the indication text is empty or reads "product used for unknown indication", the brand decides. Wegovy, Saxenda and Zepbound give weight management. Ozempic, Rybelsus, Victoza, Xultophy, Mounjaro, Trulicity, Byetta, Bydureon, Adlyxin, Lyxumia, Soliqua and Suliqua give type 2 diabetes.
4. A row with no usable indication and no known brand gives the group "unknown".

## Output files

`outputs/psych_signals.csv` is the main Tableau source. It holds the psychiatric terms and groups, both databases, and all backgrounds and subsets.

`outputs/signals.csv` and `outputs/cv_signals.csv` hold every drug-reaction pair with at least 3 reports.

Other files: `validation.csv`, `drugs.csv`, `term_groups.csv`, `reports_by_quarter.csv`, `reporters.csv`, `demographics.csv`, `outcomes.csv`, `cv_reports_by_year.csv`, `pt_soc.csv`, `data_summary.csv`, `search_vs_reports.csv`.
