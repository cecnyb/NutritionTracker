import requests

BASE_URL = "https://dataportal.livsmedelsverket.se/livsmedel/api/v1"

response = requests.get(f"{BASE_URL}/livsmedel", params={"offset": 0, "limit": 5})

import requests

BASE_URL = "https://dataportal.livsmedelsverket.se/livsmedel/api/v1"
PAGE_SIZE = 500


def fetch_all_foods():
    all_foods = []
    offset = 0

    while True:
        response = requests.get(
            f"{BASE_URL}/livsmedel",
            params={"offset": offset, "limit": PAGE_SIZE},
        )
        response.raise_for_status()
        page = response.json()["livsmedel"]

        all_foods.extend(page)
        print(f"Fetched {len(all_foods)} foods so far")

        if len(page) < PAGE_SIZE:
            break

        offset += PAGE_SIZE

    return all_foods


# foods = fetch_all_foods()

response = requests.get(f"{BASE_URL}/livsmedel/1/naringsvarden")
response.raise_for_status()
data = response.json()

print(type(data))