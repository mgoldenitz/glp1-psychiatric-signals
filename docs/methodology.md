# Methodology

This page gives the method details, the grouping rules and the validation results. The summary and findings are in the [README](../README.md).

## Data

The data are FAERS quarterly ASCII files, 2019 Q1 to the latest published quarter, and the Canada Vigilance extract dated 30 June 2026. Both are the same downloads used by [Safety Signal Explorer](https://github.com/mgoldenitz/safety-signal-explorer). The pipeline reads them from `~/ssx_data/raw` and builds its own database in `~/glp1_data`.

## Pipeline rules

The pipeline is adapted from Safety Signal Explorer. The pipeline de-duplicates FAERS reports by the latest case version and removes FDA-deleted cases. Only primary and secondary suspect drugs count. Drug names match on whole words, in the active ingredient or the brand name. Disproportionality uses three measures. Each comes from a 2 x 2 table. The measures are the reporting odds ratio (ROR), the proportional reporting ratio (PRR, Evans criteria) and the information component (IC025).

## Exposures

The study drugs are semaglutide, liraglutide and tirzepatide. Each drug is split by the indication on its drug row: type 2 diabetes, weight management, other, or unknown. The indication rules are in the section Indication groups below.

Compounded semaglutide and tirzepatide form a subgroup. No FAERS drug name in the first run said "compounded", so this subgroup is empty.

The glucagon-like peptide-1 (GLP-1) class exposure adds dulaglutide, exenatide and lixisenatide.

## Backgrounds

The backgrounds are All FAERS (every other report) and SGLT2 inhibitors. The SGLT2 inhibitors are empagliflozin, dapagliflozin, canagliflozin, ertugliflozin and bexagliflozin.

A second SGLT2 background keeps only reports where the SGLT2 inhibitor was given for type 2 diabetes. Empagliflozin and dapagliflozin are also used for heart failure and kidney disease, so this background removes those indications.

SGLT2 inhibitors are the active comparator. They treat the same disease, and they have no known psychiatric effect.

## Outcomes and term groups

Before loading any data, the project wrote three groups of preferred terms from the Medical Dictionary for Regulatory Activities (MedDRA). `scripts/common.py` lists them as `TERM_GROUPS`. The analysis also covers each term on its own. MedDRA's Standardised MedDRA Queries need a licence, so these groups are an approximation.

The suicidal and self-injurious behaviour group holds 11 terms:

- suicidal ideation
- suicide attempt
- completed suicide
- suicidal behaviour
- intentional self-injury
- self-injurious ideation
- depression suicidal
- suicide threat
- intentional overdose
- poisoning deliberate
- self-destructive behaviour

The depression group holds 8 terms:

- depression
- depressed mood
- major depression
- depressive symptom
- persistent depressive disorder
- anhedonia
- feeling of despair
- dysthymic disorder

The anxiety group holds anxiety, anxiety disorder, generalised anxiety disorder, panic attack, panic disorder, nervousness, fear and tension.

A report counts once per group, however many of its terms match.

Counts overlap. One report can count in more than one group. It can also count in a group and in one of that group's terms. Do not add group counts together. Do not add group counts to term counts.

## Notoriety bias

The EMA review opened in July 2023, and media coverage followed. Media coverage can raise reporting by itself. The analysis therefore repeats the psychiatric results for reports first received before July 2023 and for reports from July 2023 onward. The background covers the same period only.

## Reporter type

Most GLP-1 reports come from consumers. SGLT2 inhibitor reports come more often from physicians. The analysis repeats the psychiatric results within health-professional reports and within consumer reports. The depression result raised a question after the first run, so the project added this subset analysis.

## Validation

The validation ran before anyone read a psychiatric result. Step 05 stops the run if a positive control fails.

The positive controls for GLP-1 drugs are nausea, vomiting, decreased appetite, pancreatitis, gallbladder disease and injection site reactions. Nausea is also checked for semaglutide, liraglutide and tirzepatide on their own. The positive controls for SGLT2 inhibitors are ketoacidosis, genital fungal infection and Fournier's gangrene.

The comparator checks ask two questions, both against SGLT2 inhibitors. Is nausea flagged? It should be. Is ketoacidosis flagged? It should not be.

A fixed rule selects four negative controls from a list of ten candidate terms. The rule takes the first four terms, in list order, that have at least 10 GLP-1 reports in All FAERS. The project fixed the list and the rule on 3 November 2026, before it loaded any data. The rule selected seasonal allergy, ligament sprain, Sunburn and rotator cuff syndrome.

On 4 November 2026, after the first run, the same four negative controls were also run against the SGLT2 inhibitor background. This calibration check shows how far that background moves the ROR of an unrelated reaction away from 1. It did not choose any control.

### Validation results

The results below come from `outputs/validation.csv`. Each ROR has a 95% confidence interval in brackets. The report count is the number of reports for that exposure and reaction pair. A control is flagged when its ROR lower limit is above 1 and it has at least 3 reports.

All 12 positive controls behaved as expected. Nausea with GLP-1 RA (any) against All FAERS gave an ROR of 4.00 (3.96 to 4.05) from 40,486 reports. Vomiting gave 3.57 (3.52 to 3.62) from 22,464 reports. Decreased appetite gave 3.22 (3.16 to 3.28) from 11,526 reports. Pancreatitis gave 8.48 (8.20 to 8.77) from 5,625 reports. Gallbladder disease gave 5.68 (5.41 to 5.96) from 3,076 reports. Injection site reactions gave 6.31 (6.22 to 6.40) from 43,457 reports. Nausea with semaglutide gave 5.31 (5.21 to 5.40) from 13,927 reports. With liraglutide it gave 4.04 (3.83 to 4.26) from 1,577 reports. With tirzepatide it gave 3.65 (3.60 to 3.71) from 19,200 reports.

Against All FAERS, the SGLT2 inhibitor positive controls gave three results. Ketoacidosis gave 764.89 (701.77 to 833.70) from 10,204 reports. Genital fungal infection gave 132.40 (106.79 to 164.15) from 753 reports. Fournier's gangrene gave 613.69 (553.85 to 680.00) from 1,979 reports.

Both comparator checks behaved as expected. Nausea with GLP-1 RA (any) against SGLT2 inhibitors gave 4.21 (4.04 to 4.39) from 40,486 reports, and the check flagged it. Ketoacidosis with GLP-1 RA (any) against SGLT2 inhibitors gave 0.03 (0.02 to 0.03) from 1,653 reports, and the check did not flag it.

Against All FAERS, the check flagged only Sunburn among the negative controls. Seasonal allergy gave 0.54 (0.46 to 0.63) from 165 reports. Ligament sprain gave 0.53 (0.43 to 0.65) from 94 reports. Rotator cuff syndrome gave 0.79 (0.67 to 0.94) from 137 reports. Sunburn gave 1.70 (1.44 to 1.99) from 155 reports, and the check flagged it. `outputs/sunburn_cooccurring_terms.csv` lists the other terms on these 155 reports.

Against SGLT2 inhibitors, the calibration rows gave three results. Seasonal allergy gave 1.24 (0.84 to 1.83) from 165 reports. Ligament sprain gave 1.11 (0.68 to 1.82) from 94 reports. Rotator cuff syndrome gave 1.19 (0.78 to 1.80) from 137 reports. The check flagged none of these. Sunburn gave 3.17 (1.72 to 5.85) from 155 reports, and the check flagged it.

## Indication groups

Each drug row gets one indication group. The indication text is checked first. The brand decides only when the text gives no usable answer.

Matching is by part of a word, in upper case. The rules are checked in this order. Weight management matches OBES, OVERWEIGHT, WEIGHT, BODY MASS INDEX or DIET. Type 2 diabetes matches DIABET, GLYCAEMI, GLYCEMI, BLOOD GLUCOSE, GLYCOSYLATED, HAEMOGLOBIN A1C, HEMOGLOBIN A1C, HYPERGLYC or INSULIN RESISTANCE. Heart failure or kidney disease matches HEART FAILURE, CARDIAC FAILURE, KIDNEY, RENAL, NEPHROPATHY or EJECTION FRACTION. Indication text that matches none of these rules gives the group "other".

If the indication text is empty or reads "product used for unknown indication", the brand decides. Wegovy, Saxenda and Zepbound give weight management. Ozempic, Rybelsus, Victoza, Xultophy, Mounjaro, Trulicity, Byetta, Bydureon, Adlyxin, Lyxumia, Soliqua and Suliqua give type 2 diabetes. A row with no usable indication and no known brand gives the group "unknown".

## Output files

`outputs/psych_signals.csv` is the main Tableau source. It holds the psychiatric terms and groups, both databases, and all backgrounds and subsets. `outputs/signals.csv` and `outputs/cv_signals.csv` hold every drug-reaction pair with at least 3 reports, plus the psychiatric target terms at any count.

The other files are `validation.csv`, `drugs.csv`, `term_groups.csv`, `reports_by_quarter.csv`, `reporters.csv`, `demographics.csv`, `outcomes.csv`, `cv_reports_by_year.csv`, `pt_soc.csv`, `data_summary.csv`, `search_vs_reports.csv` and `sunburn_cooccurring_terms.csv`.
