
import json
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = "https://api.open.undp.org/api/"

session = requests.Session()

retries = Retry(
    total=5,
    connect=5,
    read=5,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

session.mount("https://", HTTPAdapter(max_retries=retries))

sources = {
    "Donors": "donor-index.json",
    "Regions": "region-index.json",
    "SDGs": "sdg-index.json"
}

for label, filename in sources.items():
    print("\n" + "=" * 60)
    print(label)
    print("=" * 60)

    url = BASE + filename

    try:
        response = session.get(url, timeout=(20, 300), stream=True)
        response.raise_for_status()

        chunks = []
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                chunks.append(chunk)

        data = json.loads(b"".join(chunks).decode("utf-8"))

        print("Data type:", type(data).__name__)

        if isinstance(data, list):
            print("Number of records:", len(data))
            print("First 3 records:")
            print(json.dumps(data[:3], indent=2, ensure_ascii=False)[:6000])

        elif isinstance(data, dict):
            print("Top-level keys:", list(data.keys()))
            print(json.dumps(data, indent=2, ensure_ascii=False)[:6000])

        # Save verified response locally
        output_path = f"data/raw/{filename}"

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print("Saved to:", output_path)

    except Exception as e:
        print("ERROR:", repr(e))
