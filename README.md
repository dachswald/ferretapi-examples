# FerretAPI — Official SDKs, Remote MCP, n8n Template & Migration Examples

**Search + Clean Markdown Fetch for AI agents.** Hard daily spend caps (atomic Redis), 0-credit dry-run mode (`X-Ferret-Dry-Run: true`), stateless Remote MCP, and prepaid GBP credits that never expire.

- **Free Sandbox:** 3,000 non-expiring credits (no card) at https://ferretapi.dev
- **Python SDK (PyPI):** `pip install ferretapi`
- **JavaScript / TypeScript SDK (npm):** `npm install ferretapi`
- **Remote MCP Endpoint:** `https://api.ferretapi.dev/mcp` (tools: `web_search`, `read_webpage`)
- **LLM Docs:** https://ferretapi.dev/llms.txt | https://ferretapi.dev/llms-full.txt
- **First Pack Promo:** `FERRET2027` doubles your first pack (auto-applied at checkout)

## 1. Official SDKs (0-Credit Dry-Run Ready)

### Python (`pip install ferretapi`)
```python
from ferretapi import FerretClient

with FerretClient(dry_run=True) as client:
    res = client.search("google custom search 2027 alternative", num=5)
    print(res["organic"][0])
```

### Node.js / TypeScript (`npm install ferretapi`)
```js
import { FerretClient } from "ferretapi";

const client = new FerretClient({ dryRun: true });
const res = await client.search("google custom search 2027 alternative", { num: 5 });
console.log(res.organic[0]);
```

## 2. Remote MCP (Claude Code / Claude Desktop / Cursor / Cline)
Zero local install required — use `.mcp.json` / `mcp_config.json`, or run:
```bash
claude mcp add --transport http ferretapi https://api.ferretapi.dev/mcp --header "X-API-KEY: frt_live_YOUR_KEY"
```

## 3. 1-Line Serper.dev & Google CSE 2027 Migration
- **Serper.dev:** Swap `https://google.serper.dev/search` to `https://api.ferretapi.dev/search` (`examples/migrate_serper.py`).
- **Google Custom Search JSON API (Jan 1, 2027 shutdown):** See `examples/migrate_google_cse_2027.py` and https://ferretapi.dev/vs/google-cse-2027.

## 4. n8n Workflow Template
Import `n8n_ferret_workflow.json` into n8n. It includes sticky-note setup instructions, an **Edit Fields** node for query parameters, and `X-Ferret-Dry-Run: true` pre-configured so you can test it immediately before dropping in your `frt_live_...` key.
