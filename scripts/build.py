"""Build data/us-average-prices.csv from the BLS Average Price files in archive/.

Keeps the U.S. city average series (area 0000) for every item, monthly, in long format.
Months with no published price ('-', such as October 2025 for almost every item, during the federal shutdown) are left out.

    python3 scripts/build.py
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
FILES = {"ap.data.3.Food": "Food", "ap.data.2.Gasoline": "Motor fuel", "ap.data.1.HouseholdFuels": "Household energy"}


def tsv(name):
    with open(ARCHIVE / name, newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            yield {k.strip(): (v or "").strip() for k, v in r.items()}


def main():
    items = {r["item_code"]: " ".join(r["item_name"].split()).replace(",per", ", per") for r in tsv("ap.item")}
    rows = {}
    for name, category in FILES.items():
        for r in tsv(name):
            sid = r["series_id"]
            if sid[3:7] != "0000" or not r["period"].startswith("M") or r["period"] == "M13":
                continue
            if r["value"] in ("", "-"):
                continue
            code = sid[7:]
            date = f"{r['year']}-{r['period'][1:]}-01"
            rows[(code, date)] = {"date": date, "item_code": code, "item": items[code], "category": category,
                                  "price": f"{float(r['value']):.3f}"}
    out = ROOT / "data" / "us-average-prices.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["date", "item_code", "item", "category", "price"], lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(rows.values(), key=lambda r: (r["category"], r["item_code"], r["date"])))
    print(len(rows), "rows,", len({k[0] for k in rows}), "items")


if __name__ == "__main__":
    main()
