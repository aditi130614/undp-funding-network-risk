
import requests
import json
import time

url = "https://api.open.undp.org/api/donor-index.json"
output_path = "data/raw/donor-index.json"

total_size = 37071606
chunk_size = 1_000_000

downloaded = bytearray()
start = 0

while start < total_size:
    end = min(start + chunk_size - 1, total_size - 1)

    headers = {
        "Range": f"bytes={start}-{end}"
    }

    response = requests.get(url, headers=headers, timeout=120)
    response.raise_for_status()

    expected = end - start + 1

    if len(response.content) != expected:
        raise RuntimeError(
            f"Expected {expected} bytes, received {len(response.content)}"
        )

    downloaded.extend(response.content)
    start = end + 1

    print(f"Downloaded {start:,} / {total_size:,} bytes")

    time.sleep(0.2)

data = json.loads(downloaded.decode("utf-8"))

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\nDownload complete!")
print("Donor records:", len(data))
print("Saved to:", output_path)
