"""Import a CSV with columns: business_name,category,city,address,phone,source."""
import csv, os, sys, requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/api/listings/bulk")
if len(sys.argv) != 2:
    raise SystemExit("Usage: python scripts/import_csv.py path/to/listings.csv")
rows = []
with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        rows.append({key: (row.get(key) or "").strip() or None for key in
                     ["business_name", "category", "city", "address", "phone", "source"]})
        if rows[-1]["phone"] is None:
            rows[-1]["phone"] = None
        if any(rows[-1][key] is None for key in ["business_name", "category", "city", "address", "source"]):
            rows.pop()
for start in range(0, len(rows), 500):
    response = requests.post(API_URL, json={"listings": rows[start:start+500]}, timeout=60)
    response.raise_for_status()
    print(response.json())
print(f"Processed {len(rows)} valid rows.")
