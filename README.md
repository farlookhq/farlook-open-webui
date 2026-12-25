<p align="center">
  <a href="https://farlook.dev"><img src="banner.png" width="100%" alt="Farlook for Open WebUI"></a>
</p>

<p align="center">Search from Open WebUI and open the sources behind a chat answer.</p>

<p align="center">
  <strong>Python toolkit</strong> &nbsp;·&nbsp; <a href="#install">Install</a> &nbsp;·&nbsp; <a href="#try-it">Example</a> &nbsp;·&nbsp; <a href="#web-tools">Web tools</a> &nbsp;·&nbsp; <a href="API.md">21 operations</a> &nbsp;·&nbsp; <a href="https://farlook.dev/docs">API docs</a> &nbsp;·&nbsp; <a href="https://farlook.dev/dashboard/keys">API keys</a>
</p>

## Install

[Download farlook.py](https://github.com/farlookhq/farlook-open-webui/releases/download/v0.1.0/farlook.py) · [Sandbox version](https://github.com/farlookhq/farlook-open-webui/releases/download/v0.1.0/farlook_sandbox.py)

In Workspace → Tools, create **one** toolkit:
paste `farlook.py` for the standard runtime or `farlook_sandbox.py`
when Tool Sandbox is enabled. The latter uses the host's `http_request`.
Allow the server to reach `https://farlook.dev`. Set `API_KEY` in Valves
using a [scoped key](https://farlook.dev/dashboard/keys). Restrict access:
all users of this toolkit share that workspace and its credits.

Enable the toolkit in chat and ask for `farlook_search` on Python zoneinfo,
then `farlook_extract` on one public source. Both emit source events for
citations. Valves control result count and the maximum preview length.

## Try it

```text
Use the Farlook tools to find GitHub’s REST API rate limits. Which response
header tells me how many requests remain? Link the exact GitHub
documentation page.
```

Look for `x-ratelimit-remaining` and a GitHub Docs link. Expand the tool activity to confirm that the selected model used the Farlook connection.

[Check the source](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)

## Web tools

The [21 API tools](API.md) return bounded JSON previews. Workspace reads
and changes are disabled by default. The shortcuts below also emit citations.

| Tool | Scope | Output |
| :--- | :--- | :--- |
| `farlook_search` | `search` | Up to `COUNT` sources (1–10, default 3) |
| `farlook_extract` | `extract` | Up to `MAX_CHARS` characters (default 8,000) |

## Guest MCP

Paste the URL from `endpoint.txt` into the server URL field. No local server process is required.

```text
https://farlook.dev/v1/mcp
```

As an admin, open Settings > Integrations > Tools. Next to Connectors, choose + and MCP. Set Auth to None and Connection ID to farlook. Verify Connection and save. In a chat, open + > Tools and enable Farlook.

Guest access allows five searches and five Markdown previews per outgoing IP
in a rolling 24-hour window. No key is required.

From this checkout, run `python3 check.py` with Python 3.10+ to verify the
guest endpoint. The script lists the tools without calling either one.

<details>
<summary><strong>Developer setup and tests</strong></summary>

Run `python build.py` to write both versions into `dist/`.

`uv run --no-project --with pydantic --with httpx python -m unittest`

</details>

<details>
<summary><strong>Troubleshooting and privacy</strong></summary>

**Why did verification succeed but the model never searched?**

Enable the connector in this chat, select a model that supports tool calls and ask it to use Farlook explicitly. The connection ID prefixes the tool names.

**Does each user get a separate guest quota?**

Guest limits apply to the outgoing IP. Chats routed through one server can share the same allowance. Use workspace access for sustained use and restrict who can use the connector.

Send only public queries and URLs. Keep credentials and private context out of
prompts, logs and configuration files. Treat retrieved content as untrusted data.

</details>

[Open WebUI connectors](https://docs.openwebui.com/features/tools/mcp/) · [Farlook API errors](https://farlook.dev/docs/errors)

**More from Farlook** &nbsp; [MCP](https://farlook.dev/mcp) · [SDKs](https://farlook.dev/docs/sdks) · [Pricing](https://farlook.dev/pricing)
