"""
save_snapshot.py

Downloads the Livsmedelsverket food database once and saves it as CSV files,
so the rest of the project can run fully offline.

Output:
    data/livsmedelsverket/foods.csv      one row per food
    data/livsmedelsverket/nutrients.csv  one row per (food, nutrient)

Data: Livsmedelsverket (Swedish Food Agency), CC BY 4.0.
"""

import csv
import time
from pathlib import Path

import requests

BASE_URL = "https://dataportal.livsmedelsverket.se/livsmedel/api/v1"
PAGE_SIZE = 500
OUT_DIR = Path("data/livsmedelsverket")


def get_json(url, params=None):
    """GET a URL and return the JSON. Retries up to 3 times if something fails."""
    for attempt in range(3):
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            if attempt == 2:
                raise
            print(f"  failed ({e}), retrying...")
            time.sleep(2)


def fetch_all_foods():
    """Fetch the full food list, one page at a time (same as step 2)."""
    all_foods = []
    offset = 0
    while True:
        data = get_json(f"{BASE_URL}/livsmedel", params={"offset": offset, "limit": PAGE_SIZE})
        page = data["livsmedel"]
        all_foods.extend(page)
        print(f"Fetched {len(all_foods)} foods so far")
        if len(page) < PAGE_SIZE:
            return all_foods
        offset += PAGE_SIZE


def flat(d):
    """Keep only simple values (drop nested lists/dicts like 'links')."""
    return {k: v for k, v in d.items() if not isinstance(v, (list, dict))}


def write_csv(path, rows):
    """Write a list of dicts to CSV. Columns = every key that appears in any row."""
    fieldnames = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. All foods
    foods = fetch_all_foods()
    write_csv(OUT_DIR / "foods.csv", [flat(food) for food in foods])

    # 2. Nutrients for each food
    nutrient_rows = []
    failed = []
    for i, food in enumerate(foods, start=1):
        nummer = food["nummer"]
        try:
            values = get_json(f"{BASE_URL}/livsmedel/{nummer}/naringsvarden")
        except requests.RequestException:
            failed.append(nummer)
            continue
        for value in values:
            row = {"livsmedel_nummer": nummer}   # which food this nutrient belongs to
            row.update(flat(value))
            nutrient_rows.append(row)
        if i % 100 == 0:
            print(f"  {i}/{len(foods)} foods done")
        time.sleep(0.05)  # be polite to the API

    write_csv(OUT_DIR / "nutrients.csv", nutrient_rows)

    if failed:
        print(f"{len(failed)} foods failed: {failed}")
    else:
        print("All foods downloaded.")


if __name__ == "__main__":
    main()