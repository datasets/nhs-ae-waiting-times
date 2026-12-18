# Fact check: nhs-ae-waiting-times

Claims to check: the README lede, "What stands out" and caveats, the `description` and the two `views` (titles, descriptions, end labels).

Rebuild from the archive and confirm `data/` is unchanged: `pip install xlrd && python3 scripts/build.py && git diff --stat data/`.

Independent checks in the archived workbook (`archive/Monthly-AE-Time-Series-November-2026-GR37dc.xls`): sheet Performance, row for November 2026: "Percentage in 4 hours or less (all)" 0.7300, "(type 1)" 0.5907; November 2010: 0.9719 and 0.9588; July 2015 is the last month with "(all)" at or above 0.95; December 2022 is the minimum (0.6520 all, 0.4964 type 1). Sheet Activity: ">12 hours from decision to admit" is 71,517 in January 2026 (the maximum); Total Attendances 2,500,999 in October 2026 (the maximum).

Claims not in the data: the licence (NHS England terms and conditions, archived as `archive/nhs-england-terms-and-conditions.json`); the 78% interim target for March 2026 (NHS England, 2025/26 priorities and operational planning guidance); the trial and cyber-attack notes (Notes sheet of the workbook).
