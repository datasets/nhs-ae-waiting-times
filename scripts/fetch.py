"""Download NHS England's latest Monthly A&E Time Series workbook into archive/.

The file name changes every month (for example Monthly-AE-Time-Series-November-2026-GR37dc.xls), and the
HTML page sits behind a bot challenge, so the link is read from the WordPress API for the page. Writes
archive/source.json (url, file, sha256, retrieved). Fails loudly if no link or not an Excel file.

    python3 scripts/fetch.py
"""
import datetime, hashlib, json, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://www.england.nhs.uk/statistics/wp-json/wp/v2/pages?slug=ae-waiting-times-and-activity"
UA = "datahub.io data bot (https://datahub.io/core/nhs-ae-waiting-times)"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    page = json.loads(get(API))[0]["content"]["rendered"]
    links = sorted(set(re.findall(r'href="(https://www\.england\.nhs\.uk/statistics/wp-content/uploads/[^"]*/Monthly-AE-Time-Series-[^"]*\.xls)"', page)))
    if len(links) != 1:
        raise SystemExit(f"expected one Monthly A&E Time Series link, found {links}")
    url = links[0]
    body = get(url)
    src = ROOT / "archive" / "source.json"
    if src.exists() and json.loads(src.read_text())["sha256"] == hashlib.sha256(body).hexdigest():
        print("unchanged", url)
        return
    if not body.startswith(b"\xd0\xcf\x11\xe0") or len(body) < 200_000:
        raise SystemExit(f"{url}: not the expected .xls workbook")
    for old in (ROOT / "archive").glob("Monthly-AE-Time-Series-*.xls"):
        old.unlink()
    name = url.rsplit("/", 1)[1]
    (ROOT / "archive" / name).write_bytes(body)
    (ROOT / "archive" / "source.json").write_text(json.dumps({
        "url": url, "file": name, "sha256": hashlib.sha256(body).hexdigest(),
        "retrieved": datetime.date.today().isoformat()}, indent=2) + "\n")
    print("fetched", name)


if __name__ == "__main__":
    main()
