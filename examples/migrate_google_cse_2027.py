import os
import httpx

# Migrate off Google Custom Search JSON API ($5/1k, shutting down Jan 1, 2027)
# to FerretAPI (£0.425/1k, non-expiring GBP credits, hard daily spend caps).
API_KEY = os.getenv("FERRET_API_KEY", "frt_live_YOUR_KEY")

resp = httpx.post(
    "https://api.ferretapi.dev/search",
    headers={"X-API-KEY": API_KEY, "Content-Type": "application/json"},
    json={"q": "google custom search 2027 alternative", "num": 10},
    timeout=15.0,
)
resp.raise_for_status()
data = resp.json()
for hit in data.get("organic", []):
    print(f"- {hit['title']}: {hit['link']}")
