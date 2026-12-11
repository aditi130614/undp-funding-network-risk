
import requests

url = "https://api.open.undp.org/api/donor-index.json"

headers = {"Range": "bytes=0-999999"}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=60
    )

    print("Status code:", response.status_code)
    print("Content-Range:", response.headers.get("Content-Range"))
    print("Content-Length:", response.headers.get("Content-Length"))
    print("Bytes received:", len(response.content))
    print("First 200 characters:")
    print(response.text[:200])

except Exception as e:
    print("Error:", repr(e))
