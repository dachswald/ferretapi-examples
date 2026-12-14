import json
import os
import sys
import urllib.error
import urllib.request

MCP_URL = os.getenv("FERRET_MCP_URL", "https://api.ferretapi.dev/mcp")
API_KEY = os.getenv("FERRET_API_KEY", "").strip()

TOOLS = [
    {
        "name": "web_search",
        "description": "Search the web via FerretAPI (Serper-compatible JSON, 1 credit per search, never-expiring GBP credits).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "q": {"type": "string", "description": "Search query"},
                "num": {"type": "integer", "default": 5, "minimum": 1, "maximum": 50},
                "gl": {"type": "string", "default": "us", "description": "Country code (e.g. us, gb, de)"},
                "hl": {"type": "string", "default": "en", "description": "Language code (e.g. en, de)"},
                "page": {"type": "integer", "default": 1, "minimum": 1, "maximum": 10},
            },
            "required": ["q"],
        },
    },
    {
        "name": "read_webpage",
        "description": "Fetch a webpage and extract clean LLM-ready Markdown via FerretAPI (1 credit per page; SSRF-protected).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Full http(s) URL to fetch"},
            },
            "required": ["url"],
        },
    },
]


def send(obj):
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()


def forward_to_remote(req_obj):
    headers = {"Content-Type": "application/json", "User-Agent": "ferretapi-mcp-stdio/1.0.0"}
    if API_KEY:
        headers["X-API-KEY"] = API_KEY
    else:
        headers["X-Ferret-Dry-Run"] = "true"
    data = json.dumps(req_obj).encode("utf-8")
    req = urllib.request.Request(MCP_URL, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {
            "jsonrpc": "2.0",
            "id": req_obj.get("id"),
            "result": {"content": [{"type": "text", "text": f"HTTP {e.code}: {body}"}], "isError": True},
        }
    except Exception as e:
        return {
            "jsonrpc": "2.0",
            "id": req_obj.get("id"),
            "result": {"content": [{"type": "text", "text": f"FerretAPI MCP error: {e}"}], "isError": True},
        }


def main():
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
            continue

        method = msg.get("method", "")
        req_id = msg.get("id")
        params = msg.get("params") or {}

        if method.startswith("notifications/"):
            continue
        elif method == "initialize":
            send({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": params.get("protocolVersion", "2025-03-26"),
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "ferretapi", "version": "1.0.0"},
                },
            })
        elif method == "ping":
            send({"jsonrpc": "2.0", "id": req_id, "result": {}})
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            send(forward_to_remote(msg))
        else:
            send({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}})


if __name__ == "__main__":
    main()
