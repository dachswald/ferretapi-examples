# FerretAPI — Remote MCP, n8n Template & Migration Examples

**Search + Clean Markdown Fetch for AI agents.** Hard Anti-Clanker daily spend caps, 0-credit dry-run mode (`X-Ferret-Dry-Run: true`), Remote MCP, and prepaid GBP credits that never expire.

- **Free Sandbox:** 3,000 non-expiring credits (no card) at https://ferretapi.dev
- **Remote MCP Endpoint:** `https://api.ferretapi.dev/mcp` (tools: `web_search`, `read_webpage`)
- **LLM Docs:** https://ferretapi.dev/llms.txt | https://ferretapi.dev/llms-full.txt
- **First Pack Promo:** `FERRET2027` doubles your first pack (auto-applied on checkout)

## 1. Remote MCP (Claude Desktop / Cursor / Cline)
Zero local install required — copy `mcp_config.json` into your MCP client config and replace `frt_live_YOUR_KEY`.

## 2. 1-Line Serper.dev Migration
Swap `https://google.serper.dev/search` to `https://api.ferretapi.dev/search` (see `examples/migrate_serper.py`).

## 3. Google Custom Search JSON API (Jan 1, 2027 Shutdown)
See `examples/migrate_google_cse_2027.py` and https://ferretapi.dev/vs/google-cse-2027.

## 4. n8n Workflow
Import `n8n_ferret_workflow.json` into n8n and replace `frt_live_YOUR_KEY` with your API key.
