"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
T1 = "type 1 (major, consultant-led 24-hour) A&E departments"
fields = [
    F("month", "yearmonth", "Calendar month (YYYY-MM)."),
    F("attendances", "integer", "All A&E attendances in England, booked and unbooked, NHS and independent providers."),
    F("attendances_type1", "integer", f"Attendances at {T1}."),
    F("attendances_type2", "integer", "Attendances at type 2 (single-specialty, for example eye) A&E departments."),
    F("attendances_type3", "integer", "Attendances at type 3 departments (urgent treatment centres, minor injury units, walk-in centres)."),
    F("within_4h", "integer", "Attendances that ended (admission, transfer or discharge) within 4 hours of arrival. Blank before November 2010."),
    F("over_4h", "integer", "Attendances that took more than 4 hours from arrival to admission, transfer or discharge."),
    F("pct_within_4h", "number", "Percent of all attendances that ended within 4 hours (the standard is 95%), 2 decimals, as NHS England computes it."),
    F("within_4h_type1", "integer", f"Attendances at {T1} that ended within 4 hours."),
    F("over_4h_type1", "integer", f"Attendances at {T1} that took more than 4 hours."),
    F("pct_within_4h_type1", "number", f"Percent of attendances at {T1} that ended within 4 hours, 2 decimals."),
    F("emergency_admissions_via_ae", "integer", "Emergency admissions to hospital through A&E."),
    F("emergency_admissions_other", "integer", "Emergency admissions not through A&E (for example direct from a GP)."),
    F("emergency_admissions", "integer", "All emergency admissions."),
    F("waits_over_4h_decision_to_admit", "integer", "Patients who waited more than 4 hours from the decision to admit them to being admitted (trolley waits)."),
    F("waits_over_12h_decision_to_admit", "integer", "Patients who waited more than 12 hours from the decision to admit them to being admitted (12-hour trolley waits)."),
    F("crs_trial", "boolean", "True from May 2019 to May 2023, when 14 trusts testing new standards are left out of the 4-hour figures (but not the attendance counts), so the percentages are not strictly comparable with other months."),
]
pkg = {
    "name": "nhs-ae-waiting-times",
    "title": "NHS England A&E Waiting Times",
    "description": "In November 2026 only 59% of patients at England's major A&E departments left A&E within four hours of arriving, against 96% in November 2010; across all departments it was 73%, against the 95% standard last met in July 2015. Monthly A&E attendances, four-hour performance, emergency admissions and trolley waits in England since 2010, from NHS England. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "NHS A&E waiting times", "A&E four hour target", "A&E performance by month", "NHS England A&E attendances",
        "12 hour trolley waits", "emergency admissions England", "A&E 95% standard", "NHS winter crisis data",
        "accident and emergency statistics", "type 1 A&E performance", "NHS 78% target", "A&E waits since 2010",
    ],
    "licenses": [{
        "name": "OGL-UK-3.0",
        "title": "Open Government Licence v3.0: NHS England: \"You may use and re-use the information featured on this website (not including logos or photographs) ... free of charge in any format or medium, under the terms of the Open Government Licence\"",
        "path": "https://www.england.nhs.uk/terms-and-conditions/",
    }],
    "sources": [
        {"title": "NHS England, A&E Attendances and Emergency Admissions: Monthly A&E Time Series (November 2026 release)",
         "path": "https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/"},
        {"title": "NHS England, Monthly A&E Time Series workbook (file as downloaded)",
         "path": "https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/Monthly-AE-Time-Series-November-2026-GR37dc.xls"},
        {"title": "NHS England, terms and conditions (Open Government Licence)", "path": "https://www.england.nhs.uk/terms-and-conditions/"},
    ],
    "upkeep": {
        "mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 70,
        "gate": {"resources": {"ae-monthly": {"key": "month", "dateField": "month", "maxKeyLoss": 0, "minRows": 196}}},
    },
    "resources": [{
        "path": "data/ae-monthly.csv", "name": "ae-monthly",
        "title": "A&E attendances, four-hour performance and emergency admissions in England, monthly since August 2010",
        "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": fields, "primaryKey": ["month"]},
    }],
    "views": [
        {
            "name": "four-hour-performance",
            "title": "Only 59% of patients at major A&E departments left A&E within four hours in November 2026, against 96% in 2010",
            "description": "Percent of A&E attendances in England that ended in admission, transfer or discharge within four hours of arrival, each month: all departments (grey) and major, type 1 departments (black). The standard is 95%; it was last met in July 2015. Figures from May 2019 to May 2023 leave out 14 trusts testing new standards.",
            "resourceName": "ae-monthly",
            "specType": "plot",
            "spec": {
                "height": 380, "marginLeft": 50, "dateFields": ["month"],
                "x": {"label": None},
                "y": {"grid": True, "label": "Admitted, transferred or discharged within 4 hours (%)", "domain": [40, 100]},
                "marks": [
                    {"type": "ruleY", "staticData": [{"y": 95}], "y": "y", "stroke": "#9ca3af", "strokeDasharray": "4,3"},
                    {"type": "text", "staticData": [{"month": "2011-01-01", "y": 95, "label": "95% standard"}],
                     "x": "month", "y": "y", "text": "label", "dy": -8, "textAnchor": "start"},
                    {"type": "line", "x": "month", "y": "pct_within_4h", "stroke": "#9ca3af"},
                    {"type": "line", "x": "month", "y": "pct_within_4h_type1", "stroke": "#111827"},
                    {"type": "text", "staticData": [{"month": "2026-11-01", "y": 73.0, "label": "All: 73%"}],
                     "x": "month", "y": "y", "text": "label", "dy": -10, "textAnchor": "end"},
                    {"type": "text", "staticData": [{"month": "2026-11-01", "y": 59.07, "label": "Major A&E: 59%"}],
                     "x": "month", "y": "y", "text": "label", "dy": 14, "textAnchor": "end"},
                ],
            },
        },
        {
            "name": "twelve-hour-waits",
            "title": "In January 2026, 71,500 patients waited more than 12 hours in A&E after the decision to admit them",
            "description": "Patients in England who waited more than 12 hours from the decision to admit them to being admitted, each month. In 2010 there were a handful a month; the record is 71,517 in January 2026.",
            "resourceName": "ae-monthly",
            "specType": "plot",
            "spec": {
                "height": 320, "marginLeft": 60, "dateFields": ["month"],
                "x": {"label": None},
                "y": {"grid": True, "label": "Waits over 12 hours", "tickFormat": "~s"},
                "marks": [{"type": "areaY", "x": "month", "y": "waits_over_12h_decision_to_admit", "fill": "#111827"}],
            },
        },
    ],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
