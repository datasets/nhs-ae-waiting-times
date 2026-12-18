In November 2026 only 59% of patients at England's major A&E departments were admitted, transferred or discharged within four hours of arriving. In November 2010 it was 96%. Across all A&E departments, including urgent treatment centres and minor injury units, it was 73%, against an NHS standard of 95% last met in July 2015. This dataset has every month since 2010 from NHS England: attendances by type of department, the four-hour figures, emergency admissions and trolley waits.

## What stands out

- **The four-hour standard has not been met for more than ten years.** 95% of patients should leave A&E within four hours; the last month it was met was July 2015. The worst month was December 2022: 65% overall and 50% at major departments, so half of their patients waited longer (during the standards trial, when 14 trusts are left out of the figures).
- **The interim target was missed too.** NHS England aimed for 78% by March 2026; March reached 77%, and no month has reached 78% since June 2021.
- **12-hour trolley waits went from a handful to tens of thousands.** In 2010 a few patients a month waited more than 12 hours between the decision to admit them and getting a bed. In January 2026, 71,517 did, a record; in November 2026, 62,535.
- **Major A&E departments are busier than ever.** October 2026 had 1.55 million attendances at type 1 departments, the most in any month, against 1.16 million in October 2010 (2.5 million at all departments, partly because booked appointments are counted from August 2020).

## Data

`data/ae-monthly.csv`: one row per month for England since August 2010 (four-hour figures since November 2010): attendances in total and at type 1 (major, consultant-led 24-hour), type 2 (single specialty) and type 3 (urgent treatment centres, minor injury units) departments; attendances within and over four hours and the percent within four hours, for all departments and for type 1; emergency admissions via A&E, other emergency admissions and the total; patients waiting more than 4 and more than 12 hours from the decision to admit to admission; and a flag for the months of the standards trial.

## Caveats

- **May 2019 to May 2023 leave out 14 trusts from the four-hour figures.** They were testing new standards, so the percentages in those months are not strictly comparable (flagged in `crs_trial`).
- **Figures from November 2010 to May 2015 are estimates** NHS England made from weekly returns, apportioned to calendar months; they are rounded to whole numbers here.
- **Booked appointments are included from August 2020,** which adds attendances that were not counted before. A cyber-attack on several type 3 providers means type 3 and total attendances are short from August 2022 to February 2023.
- **The 12-hour figure starts at the decision to admit,** not at arrival, so it undercounts long stays in A&E. NHS England publishes time from arrival in a separate supplementary analysis, which is not in this table.

## Source and licence

NHS England, [A&E Attendances and Emergency Admissions](https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/), Monthly A&E Time Series (published 10 December 2026, covering to November 2026), retrieved 18 December 2026; the workbook is archived in `archive/` with its URL and SHA-256 in `archive/source.json`.

Open Government Licence v3.0. NHS England's [terms and conditions](https://www.england.nhs.uk/terms-and-conditions/): "You may use and re-use the information featured on this website (not including logos or photographs) unless identified as another party's copyright free of charge in any format or medium, under the terms of the Open Government Licence." Attribution: "Source: NHS England, A&E Attendances and Emergency Admissions. Contains public sector information licensed under the Open Government Licence v3.0."

Changes made here: the England-level rows of the Activity and Performance sheets joined into one table, counts rounded to whole numbers, shares shown as percentages (2 decimals) and the trial months flagged. NHS England has not endorsed these changes.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) runs on the 16th of each month, after NHS England's release on the second Thursday: it finds the new workbook through the NHS England website's API, rebuilds `data/`, runs the data gate and commits. When the data changes it opens an issue so the figures quoted here and in the charts are updated.
