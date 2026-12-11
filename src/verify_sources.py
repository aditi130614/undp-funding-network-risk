
import requests
import csv
from pathlib import Path
from datetime import datetime, timezone

BASE_URL = "https://api.open.undp.org/api/"

master_endpoints = {
    "donor_index": "donor-index.json",
    "operating_unit_index": "operating-unit-index.json",
    "region_index": "region-index.json",
    "sdg_index": "sdg-index.json"
}

results = []

def check_endpoint(name, url):

    print(f"\nChecking: {name}")

    try:
        response = requests.get(
            url,
            timeout=60,
            stream=True
        )

        result = {
            "dataset": name,
            "url": url,
            "status": response.status_code,
            "content_type": response.headers.get("Content-Type"),
            "size_bytes": response.headers.get("Content-Length"),
            "checked_at_utc": datetime.now(timezone.utc).isoformat()
        }

        print("Status:", response.status_code)
        print("Content type:", result["content_type"])
        print("Size:", result["size_bytes"])

        response.close()
        return result

    except requests.RequestException as error:

        print("ERROR:", error)

        return {
            "dataset": name,
            "url": url,
            "status": "ERROR",
            "content_type": "",
            "size_bytes": "",
            "checked_at_utc": datetime.now(timezone.utc).isoformat()
        }


# Check master datasets
for name, endpoint in master_endpoints.items():

    results.append(
        check_endpoint(name, BASE_URL + endpoint)
    )


# Check annual project summaries
for year in range(2010, 2026):

    endpoint = f"project_summary_{year}.json"

    results.append(
        check_endpoint(
            f"projects_{year}",
            BASE_URL + endpoint
        )
    )


# Save results
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "source_verification.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

print("\n" + "=" * 45)
print("VERIFICATION COMPLETED")
print("Report saved to:", output_file)
print("=" * 45)
