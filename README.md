# GLP-1 drugs and psychiatric adverse event reports

Status: first full run 3 November 2026. Findings below.

Interactive dashboard: [GLP-1 Drugs and Psychiatric Adverse Event Reports on Tableau Public](https://public.tableau.com/app/profile/michael.goldenitz/viz/GLP-1DrugsandPsychiatricAdverseEventReports/GLP-1psychiatricsignals). The packed workbook is `dashboard/glp1_psych_signals.twbx`.

![Tableau dashboard: reporting odds ratios before and after July 2023, and reports by quarter](docs/images/dashboard.png)

## Question

Are suicidal thoughts and behaviour, depression or anxiety reported more often than expected for semaglutide, liraglutide and tirzepatide? These are glucagon-like peptide-1 (GLP-1) drugs: semaglutide (Ozempic, Wegovy, Rybelsus), liraglutide (Victoza, Saxenda) and tirzepatide (Mounjaro, Zepbound). The study compares them with sodium-glucose cotransporter 2 (SGLT2) inhibitors and with All FAERS (every other report). The data come from the U.S. Food and Drug Administration (FDA) Adverse Event Reporting System (FAERS) and Health Canada's Canada Vigilance database. Do differences appear after July 2023? The European Medicines Agency (EMA) began its review that month, and the question reached the news.

## Reference results

The Icelandic Medicines Agency reported cases of suicidal thoughts and self-injury with liraglutide and semaglutide. In July 2023, EMA's Pharmacovigilance Risk Assessment Committee (PRAC) opened a review. In April 2024, PRAC concluded that the evidence from non-clinical studies, clinical trials and post-marketing surveillance did not support a causal link. PRAC also decided that no change to the product information was needed.

FDA's preliminary evaluation (Drug Safety Communication, 11 January 2024) found no evidence of a causal link in FAERS reports or trials. It noted that it could not rule out a small risk. On 13 January 2026, FDA asked for the removal of a warning from the Saxenda, Wegovy and Zepbound labels. The warning covers suicidal behaviour and ideation. FDA based this on a meta-analysis of 91 placebo-controlled trials (107,910 patients) and a Sentinel cohort of 2,243,138 new users. The cohort compared GLP-1 receptor agonists with SGLT2 inhibitors and found no increased risk of intentional self-harm.

A disproportionality study of the World Health Organization (WHO) database found a reporting signal for semaglutide and suicidal ideation against all other drugs. The reporting odds ratio (ROR) was 1.45 (95% CI 1.18 to 1.77). The study is Schoretsanitis et al., JAMA Network Open 2024;7(8), [doi:10.1001/jamanetworkopen.2024.23385](https://doi.org/10.1001/jamanetworkopen.2024.23385). It also found larger RORs against dapagliflozin, metformin and orlistat.

## Data and method

The data are FAERS quarterly ASCII files, 2019 Q1 to the latest published quarter. They also include the Canada Vigilance extract dated 30 June 2026. The pipeline is adapted from [Safety Signal Explorer](https://github.com/mgoldenitz/safety-signal-explorer). It computes ROR, PRR (Evans criteria) and IC025 from 2 x 2 tables. SGLT2 inhibitors are the active comparator.

[docs/methodology.md](docs/methodology.md) describes the exposures, backgrounds, term groups, indication rules, notoriety and reporter splits, and validation controls.

## Findings

All figures are RORs with 95% confidence intervals. They come from the first full run. FAERS covers 2019 Q1 to 2026 Q3, with 13,324,077 report versions (from the run log, `~/glp1_data/run_log.txt`, which is not in the repo) and 11,186,330 cases after de-duplication. Canada Vigilance covers reports received from 2019 to 30 June 2026 (567,733 reports). FAERS has 90,020 semaglutide, 12,604 liraglutide, 172,597 tirzepatide and 81,554 SGLT2 inhibitor cases. Each ratio is followed by its case count.

Counts overlap. The psychiatric groups and their terms can share reports, so one report can count in several of them. Do not add these counts together.

Validation: All 12 positive controls and both comparator checks behaved as expected. For example, nausea with GLP-1 drugs had an ROR of 4.00 (3.96 to 4.05; 40,486 reports) against All FAERS. Ketoacidosis with SGLT2 inhibitors had an ROR of 765 (702 to 834; 10,204 reports). Against SGLT2 inhibitors, three of the four negative controls had RORs of 1.11 to 1.24. These were seasonal allergy (165 reports), ligament sprain (94) and rotator cuff syndrome (137). None was significant, so that background raises the ROR of an unrelated reaction by roughly 10 to 25 percent. The fourth control, Sunburn, is discussed under Limitations.

Semaglutide and suicidality: Against SGLT2 inhibitors, the suicidal and self-injurious behaviour group shows no signal in reports received before July 2023. The ROR is 1.10 (0.86 to 1.40), from 101 reports. From July 2023 onward, it shows a signal (3.16, 2.67 to 3.73; 894 reports). Semaglutide reports in this group rose from 26 in 2023 Q2 to 93 in 2023 Q3. EMA's review began in that same quarter. Over the same two periods, the ROR of SGLT2 inhibitors for this group against All FAERS stayed flat. It was 0.39 (0.33 to 0.44; 192 reports) before July 2023 and 0.34 (0.29 to 0.40; 171 reports) after. The rise therefore belongs to the GLP-1 drugs. FAERS as a whole did not show the same pattern. This supports the explanation of stimulated reporting after publicity. The suicidality signal against SGLT2 inhibitors also appears within health-professional reports (3.16, 2.71 to 3.69; 466 reports, all years). This subset was not split by period.

Search interest: US Google searches for Ozempic and Wegovy (both semaglutide) rose through 2022 and the first half of 2023. The chart adds the two terms and averages them by quarter. In 2023 Q3, this value fell by 17%, from 107 in 2023 Q2 to 89. It rose again later and peaked at 122 in 2024 Q2 (`outputs/search_vs_reports.csv`). Over the same quarter, semaglutide suicidality reports rose 3.6 times (26 to 93). If more use alone had caused the rise, searches would also have risen. The data agree with stimulated reporting after the July 2023 news. Google Trends values are relative. 100 is the busiest month for any term in the request. The values show public attention, not prescriptions. The project fetched the values once, on 25 November 2026. They are in `data/google_trends_us.csv`.

![Semaglutide US search interest and FAERS suicidality reports by quarter](docs/images/search_vs_reports.png)

Ideation and acts: Suicidal ideation carries the group signal. Semaglutide against SGLT2 inhibitors, all years, gives 6.07 (4.96 to 7.42; 735 reports). Completed suicide does not carry it (0.75, 0.53 to 1.06; 58 reports). Suicide attempt is borderline (1.24, 0.91 to 1.70; 93 reports). Against All FAERS, semaglutide's group ROR is below 1 (0.91, 0.85 to 0.97; 995 reports). That background includes reports for antidepressants and other psychiatric drugs.

Tirzepatide: EMA's review did not cover this drug. Against SGLT2 inhibitors given for diabetes, it shows no suicidality signal (1.05, 0.86 to 1.29; 614 reports).

Liraglutide: Liraglutide already had a suicidality signal against SGLT2 inhibitors before July 2023 (2.36, 1.82 to 3.05; 83 reports). The signal is led by the weight-management subgroup. One possible reason is the Saxenda label. It carried a suicidal behaviour and ideation warning until FDA asked for its removal in January 2026.

Depression and anxiety: Semaglutide-depression reports are raised against SGLT2 inhibitors even before July 2023 (2.53, 2.10 to 3.03; 254 reports). That is above the 1.1 to 1.2 range that the negative controls give. Most GLP-1 reports come from consumers, while SGLT2 reports more often come from physicians. The analysis was therefore repeated within each reporter type. The depression signal holds in both. It is 3.19 (2.74 to 3.72; 483 reports) in health-professional reports and 4.14 (3.48 to 4.92; 1,108 reports) in consumer reports. Reporter type does not explain it. In health-professional reports, the weight-management subgroup has a higher ROR than the type 2 diabetes subgroup. Weight management: 3.87 (3.24 to 4.62; 218 reports). Type 2 diabetes: 2.03 (1.69 to 2.43; 208 reports). The two report populations also differ by sex. Of semaglutide reports, 60% are for women, against 39% for SGLT2 inhibitors. These shares include reports with no sex recorded: 11% of semaglutide reports (10,190 of 90,020) and 13% of SGLT2 inhibitor reports (10,508 of 81,554). Among reports with sex recorded, the shares are 68.0% and 44.3%. This is not adjusted for. The depression signal survives the comparator and the reporter split. This design cannot separate a drug effect from differences between people treated for weight and people treated for diabetes.

![Reporting odds ratio against SGLT2 inhibitors by reporter type](docs/images/who_reported.png)

![Reporting odds ratio by indication against SGLT2 inhibitors given for diabetes](docs/images/by_indication.png)

Canada Vigilance: Semaglutide's suicidality group is raised against all Canadian reports (2.87, 2.24 to 3.69; 64 reports). The group is also raised before July 2023 (1.75, 1.01 to 3.03; 13 reports). Canada Vigilance has only 2,368 SGLT2 inhibitor reports, and 13 of them fall in the suicidality group. The SGLT2 comparison is therefore too unstable to use for Canada.

EMA (April 2024) and FDA (January 2026) found no evidence that semaglutide causes suicidal acts. The results of this study agree with that finding. The WHO database study reported an ROR of 1.45 against all drugs. That study covered reports to August 2023 and used a different background database, so the two results differ.

## Diagrams

![Pipeline workflow](docs/images/diagram-workflow.svg)

The FAERS lane and the Canada Vigilance lane join at `07_export.py` in `run_all.sh`.

![Entity-relationship diagram of the glp1.sqlite database. Its tables are grouped into FAERS load, terms, deduplicated, signals and Canada Vigilance, and primary, foreign and unique keys are marked.](docs/images/diagram-erd.svg)

The diagram shows the FAERS and Canada Vigilance tables and their keys.

![Report funnel](docs/images/diagram-funnel.svg)

The funnel runs from 13,324,077 report versions to 9,273 GLP-1 RA reports with a psychiatric term. Both numbers come from the run log (`~/glp1_data/run_log.txt`), which is not in the repo. The sum of `outputs/data_summary.csv` is 13,324,281, which is 204 more. The difference comes from 204 primaryids that appear in 2 quarterly files. `data_summary.csv` counts them in each file, but the demo table keeps one row per primaryid.

## Quick start

Use WSL, from a folder outside OneDrive. SQLite builds fail in OneDrive. Step-by-step notes are in [docs/RUN_STEPS.md](docs/RUN_STEPS.md).

```
cd ~ && git clone https://github.com/mgoldenitz/glp1-psychiatric-signals
cd glp1-psychiatric-signals
~/brainenv/bin/python -m pip install -r requirements.txt
~/brainenv/bin/python -m pytest -q tests
```

The tests take about 2 seconds and use small inline fixtures. The expected result is `23 passed`. The workflow in `.github/workflows/tests.yml` runs `ruff check` and the tests on each push.

## How to reproduce

1. Install the Python packages. The pipeline ran with Python 3.12 and the versions in `requirements.txt`.
2. Get the raw data. The pipeline reads FAERS zips from `~/ssx_data/raw/faers` and the Canada Vigilance extract from `~/ssx_data/raw/canada_vigilance`. Step 01 downloads any FAERS quarter that is missing. You download the Canada Vigilance extract by hand from Health Canada. To use other folders, set `GLP_FAERS_RAW`, `GLP_CV_RAW` or `GLP_DATA`.
3. Run the whole pipeline: `mkdir -p ~/glp1_data && bash run_all.sh ~/brainenv/bin/python 2>&1 | tee ~/glp1_data/run_log.txt`. The script runs `01_download_faers.py`, `02_load_faers.py`, `03_deduplicate.py`, `04_signals.py`, `05_validate.py`, `06_canada_vigilance.py`, `07_export.py` and `09_sunburn_terms.py` in order. It writes the database to `~/glp1_data`. Step 05 stops the run if a positive control fails. Step 06 is skipped if the Canada Vigilance folder is missing.
4. Make the search interest chart: `~/brainenv/bin/python scripts/08_search_interest.py`. It uses committed files only and needs no raw data.
5. Open the dashboard, either through the Tableau Public link above or from `dashboard/glp1_psych_signals.twbx`.

## Outputs

The results are in `outputs/`. All CSV files are committed. The main Tableau source is `outputs/psych_signals.csv`. The full file list and the column rules are in [docs/methodology.md](docs/methodology.md#output-files). The largest file, `outputs/signals.csv`, is 32 MB.

Disk space: The raw files are shared with Safety Signal Explorer. On the first run (3 November 2026), the 31 FAERS quarterly zips used 2.0 GB, and the unzipped Canada Vigilance extract used 2.8 GB. The run wrote 2.7 GB more to `~/glp1_data`. Keep these folders on a local disk, not in OneDrive, because SQLite builds fail there.

## Limitations

Spontaneous reports only indicate a correlation. They cannot measure incidence or show causation, and there is no count of people exposed. Most GLP-1 reports come from consumers: 62% of semaglutide reports before July 2023, and 80% to 93% of tirzepatide reports. SGLT2 inhibitor reports come more often from physicians. The weight-management subgroups are compared with a diabetes comparator. Differences between the two patient groups, including their psychiatric history, therefore mix with any drug effect. Media coverage from July 2023 can raise reporting by itself. No FAERS drug name in this run said "compounded", so this run cannot separate reports for compounded semaglutide or tirzepatide. The term groups and indication rules approximate the Medical Dictionary for Regulatory Activities (MedDRA).

Some drug rows give no indication. For those rows, the brand sets the group. A row with no indication and no known brand goes to the unknown group.

The psychiatric groups overlap, and their counts must not be added up. The Canada Vigilance SGLT2 comparison is too small for a firm result (see Findings).

Sunburn was the fourth negative control. It was flagged for GLP-1 drugs: 155 reports, ROR 1.70, 95% CI 1.44 to 1.99. Sunburn reports most often include these skin terms: sensitive skin in 22 reports, pain of skin in 15, allodynia in 12, paraesthesia in 11 and hyperaesthesia in 6. The full list is in `outputs/sunburn_cooccurring_terms.csv`, from `scripts/09_sunburn_terms.py`. These look like reports of altered skin sensation coded as Sunburn. New Zealand's Medsafe lists altered skin sensations, including dysaesthesia, for semaglutide and tirzepatide (Prescriber Update, March 2026). For semaglutide, the rate was 2.1% in Wegovy trial patients, against 1.2% on placebo. A fixed rule chose this control before anyone read the results, so the run kept it.

## Future work

Adjust for sex. The two report populations differ by sex (see Findings), and the current results are not adjusted.

Check the compounded subgroup in later FAERS quarters. The first run found no drug name that says "compounded", so that subgroup is empty.

Replace the approximate term groups with MedDRA Standardised MedDRA Queries if the project obtains a MedDRA licence.

Update the analysis when new FAERS quarters are published. Step 01 already downloads missing quarters.

## Licence

The code is MIT licensed (see LICENSE). Each data source keeps its own licence and terms: the FAERS files (FDA), the Canada Vigilance extract (Health Canada) and the Google Trends values.
