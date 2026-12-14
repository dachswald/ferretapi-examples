# FerretAPI MCP Server (`mcp_stdio.py`) & Examples

This repository contains the official **FerretAPI stdio MCP server implementation** (`mcp_stdio.py` + `Dockerfile`), along with hosted Remote MCP client configs (`https://api.ferretapi.dev/mcp`), Google CSE / Serper migration scripts, and an n8n workflow.

## MCP Server Implementation (Local Stdio / Docker)

`mcp_stdio.py` is a zero-dependency Python 3.12 stdio JSON-RPC 2.0 MCP server exposing two tools:
- `web_search` — Web search (Serper-compatible JSON, 1 credit/search)
- `read_webpage` — Clean LLM-ready Markdown page extraction (1 credit/page)

### Run with Docker
```bash
docker build -t ferretapi-mcp .
docker run -i --rm -e FERRET_API_KEY="frt_live_YOUR_KEY" ferretapi-mcp
```

### Run Directly with Python
```bash
FERRET_API_KEY="frt_live_YOUR_KEY" python3 mcp_stdio.py
```

### Environment Variables
- `FERRET_API_KEY` — Your FerretAPI key (3,000 free non-expiring credits at https://ferretapi.dev; omit to run in 0-credit dry-run mode)
- `FERRET_MCP_URL` — Optional override (defaults to `https://api.ferretapi.dev/mcp`)

---

# FerretAPI — Remote MCP, n8n Template & Migration Examples

**Search + Clean Markdown Fetch for AI agents.** Hard Anti-Clanker daily spend caps, 0-credit dry-run mode (`X-Ferret-Dry-Run: true`), Remote MCP, and prepaid GBP credits that never expire.

- **Free Sandbox:** 3,000 non-expiring credits (no card) at https://ferretapi.dev
- **Quickstart & API Docs:** https://ferretapi.dev/docs
- **Remote MCP Endpoint:** `https://api.ferretapi.dev/mcp` (tools: `web_search`, `read_webpage`)
- **LLM Docs:** https://ferretapi.dev/llms.txt | https://ferretapi.dev/llms-full.txt
- **First Pack Promo:** `FERRET2027` doubles your first pack through **31 January 2027** (auto-applied on checkout)

## 1. Remote MCP (Claude Code / Cursor / Cline / Gemini CLI)
Zero local install required:

    claude mcp add --transport http ferretapi https://api.ferretapi.dev/mcp \
      --header "X-API-KEY: frt_live_YOUR_KEY"

Or copy `mcp_config.json` into your MCP client config and replace `frt_live_YOUR_KEY`.

## 2. 1-Line Serper.dev Migration
Swap `https://google.serper.dev/search` to `https://api.ferretapi.dev/search` (see `examples/migrate_serper.py`).

## 3. Google Custom Search JSON API (Jan 1, 2027 Shutdown)
See `examples/migrate_google_cse_2027.py` and https://ferretapi.dev/vs/google-cse-2027.

## 4. n8n Workflow
Import `n8n_ferret_workflow.json` into n8n and replace `frt_live_YOUR_KEY` with your API key.
