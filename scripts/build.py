"""Build data/ae-monthly.csv from the NHS England Monthly A&E Time Series workbook in archive/.

Reads the England-level Activity and Performance sheets, checks their column headings, and writes one row
per month. Counts before June 2015 are NHS England's estimates from weekly data (fractional); they are
rounded to whole numbers here. Percentages are recomputed from the rounded-free source ratios.

Needs xlrd (pip install xlrd):

    python3 scripts/build.py
"""
import csv, datetime, json, pathlib
import xlrd

ROOT = pathlib.Path(__file__).resolve().parent.parent
ACTIVITY = {  # column index -> (output field, expected heading)
    2: ("attendances_type1", "Type 1 Departments - Major A&E"),
    3: ("attendances_type2", "Type 2 Departments - Single Specialty"),
    4: ("attendances_type3", "Type 3 Departments - Other A&E/Minor Injury Unit"),
    5: ("attendances", "Total Attendances"),
    9: ("emergency_admissions_via_ae", "Total Emergency Admissions via A&E"),
    10: ("emergency_admissions_other", "Other Emergency Admissions (i.e not via A&E)"),
    11: ("emergency_admissions", "Total Emergency Admissions"),
    12: ("waits_over_4h_decision_to_admit", "Number of patients spending >4 hours from decision to admit to admission"),
    13: ("waits_over_12h_decision_to_admit", "Number of patients spending >12 hours from decision to admit to admission"),
}
PERFORMANCE = {
    2: ("within_4h_type1", "Type 1 Departments - Major A&E"),
    5: ("within_4h", "Total Attendances < 4 hours"),
    6: ("over_4h_type1", "Type 1 Departments - Major A&E"),
    9: ("over_4h", "Total Attendances > 4 hours"),
    10: ("pct_within_4h", "Percentage in 4 hours or less (all)"),
    11: ("pct_within_4h_type1", "Percentage in 4 hours or less (type 1)"),
}
FIELDS = ["month", "attendances", "attendances_type1", "attendances_type2", "attendances_type3",
          "within_4h", "over_4h", "pct_within_4h", "within_4h_type1", "over_4h_type1", "pct_within_4h_type1",
          "emergency_admissions_via_ae", "emergency_admissions_other", "emergency_admissions",
          "waits_over_4h_decision_to_admit", "waits_over_12h_decision_to_admit", "crs_trial"]


def read(sheet, cols, book):
    head = [str(v).strip() for v in sheet.row_values(13)]
    assert head[1] == "Period", head
    for i, (_, expected) in cols.items():
        assert head[i] == expected, (sheet.name, i, head[i], expected)
    out = {}
    for r in range(14, sheet.nrows):
        row = sheet.row_values(r)
        if row[1] in ("", None):
            continue
        y, m, *_ = xlrd.xldate_as_tuple(row[1], book.datemode)
        month = f"{y}-{m:02d}"
        vals = {}
        for i, (name, _) in cols.items():
            v = row[i]
            if v in ("", "-"):
                vals[name] = ""
            elif name.startswith("pct_"):
                vals[name] = round(100 * v, 2)
            else:
                vals[name] = int(round(v))
        out[month] = vals
    return out


def main():
    src = json.loads((ROOT / "archive" / "source.json").read_text())
    book = xlrd.open_workbook(ROOT / "archive" / src["file"])
    act = read(book.sheet_by_name("Activity"), ACTIVITY, book)
    perf = read(book.sheet_by_name("Performance"), PERFORMANCE, book)
    assert set(perf) <= set(act)
    rows = []
    for month in sorted(act):
        row = {"month": month, **act[month], **perf.get(month, {k: "" for k, _ in PERFORMANCE.values()})}
        # May 2019 to May 2023: 14 trusts in the Clinical Review of Standards trial are left out of the 4-hour figures.
        row["crs_trial"] = "true" if "2019-05" <= month <= "2023-05" else "false"
        rows.append(row)
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "ae-monthly.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "months", rows[0]["month"], "to", rows[-1]["month"])


if __name__ == "__main__":
    main()
