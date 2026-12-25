"""Check the Farlook guest server without invoking search or extraction."""

import json
from pathlib import Path
from urllib.request import Request, urlopen

root = Path(__file__).parent
url = (root / "endpoint.txt").read_text().strip()
if url != "https://farlook.dev/v1/mcp":
    raise ValueError("Expected the public Farlook endpoint")
headers = {
    "User-Agent": "Farlook-MCP-Check/1.0 (+https://farlook.dev/mcp)",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
}


def call(method, params, request_id=None):
    body = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        body["id"] = request_id
    request = Request(url, data=json.dumps(body).encode(), headers=headers)
    with urlopen(request, timeout=15) as response:
        if session := response.headers.get("Mcp-Session-Id"):
            headers["Mcp-Session-Id"] = session
        if request_id is not None:
            payload = json.load(response)
            if payload.get("id") != request_id or "error" in payload:
                raise RuntimeError(payload)
            return payload["result"]


if __name__ == "__main__":
    info = call(
        "initialize",
        {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "farlook-open-webui-check", "version": "1.0.0"},
        },
        1,
    )
    headers["MCP-Protocol-Version"] = info["protocolVersion"]
    call("notifications/initialized", {})
    tools = {t["name"] for t in call("tools/list", {}, 2)["tools"]}
    if not {"search", "extract"} <= tools:
        raise RuntimeError(f"Missing guest tools: {tools}")
    print(info["serverInfo"]["name"], sorted(tools))
