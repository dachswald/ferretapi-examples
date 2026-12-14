import os
import httpx

# Migrate off Google Custom Search JSON API ($5/1k, shutting down Jan 1, 2027)
# to FerretAPI (£0.30-£0.64/1k; £0.21/1k first Bossman pack w/ FERRET2027 through Jan 31, 2027).
API_KEY = os.getenv("FERRET_API_KEY", "frt_live_YOUR_KEY")

# Google CSE pagination uses 1-indexed `start`; FerretAPI uses `page`:
start = 1
num = 10
page = ((start - 1) // num) + 1

resp = httpx.post(
    "https://api.ferretapi.dev/search",
    headers={"X-API-KEY": API_KEY, "Content-Type": "application/json"},
    json={"q": "google custom search 2027 alternative", "gl": "gb", "hl": "en", "num": num, "page": page},
    timeout=15.0,
)
resp.raise_for_status()
data = resp.json()
for hit in data.get("organic", []):
    print(f"- {hit['title']}: {hit['link']}")
