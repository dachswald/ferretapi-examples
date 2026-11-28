import os
import httpx

# 1-line drop-in replacement for Serper.dev (keep your exact JSON parser)
# - URL = "https://google.serper.dev/search"
URL = "https://api.ferretapi.dev/search"

resp = httpx.post(
    URL,
    headers={
        "X-API-KEY": os.getenv("FERRET_API_KEY", "frt_live_YOUR_KEY"),
        "Content-Type": "application/json",
        # Uncomment for 0-credit deterministic testing (no key needed):
        # "X-Ferret-Dry-Run": "true",
    },
    json={"q": "open source ai agents", "gl": "gb", "hl": "en", "num": 5},
    timeout=15.0,
)
resp.raise_for_status()
for item in resp.json().get("organic", []):
    print(f"{item['position']}. {item['title']} — {item['link']}")
