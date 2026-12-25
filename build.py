"""The Tool Sandbox injects http_request and does not allow importing httpx."""

from pathlib import Path

root = Path(__file__).parent
source = (root / "farlook.py").read_text()
output = root / "dist"
output.mkdir(exist_ok=True)
(output / "farlook.py").write_text(source)
(output / "farlook_sandbox.py").write_text(
    source[: source.index("async def http_request")]
    + source[source.index("class Tools:") :]
)
