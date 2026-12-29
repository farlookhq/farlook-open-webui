import inspect
import unittest
from unittest.mock import AsyncMock, patch

from farlook import Tools


class ToolTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tools = Tools()
        self.tools.valves.API_KEY = "test"
        self.emit = AsyncMock()
        client = patch("farlook.http_request")
        self.send = client.start()
        self.addCleanup(client.stop)

    async def test_tool_surface(self):
        names = [
            n
            for n, _ in inspect.getmembers(self.tools, inspect.ismethod)
            if not n.startswith("_")
        ]
        self.assertEqual(len(names), 29)
        self.assertIn("farlook_data_call", names)
        self.assertTrue({"farlook_extract", "farlook_search"}.issubset(names))

    async def test_citations(self):
        url = "https://example.org/"
        row = {"url": url, "title": "Title", "content": "test excerpt"}
        self.send.return_value = {"status": 200, "json": {"results": [row]}}
        text = await self.tools.farlook_search("query", self.emit)
        self.assertIn(url, text)
        self.assertEqual(self.emit.call_args.args[0]["data"]["metadata"][0]["url"], url)
        self.assertEqual(
            self.send.call_args.kwargs["headers"]["Authorization"], "Bearer test"
        )
        self.assertEqual(self.send.call_args.kwargs["json"]["max_results"], 3)

    async def test_truncation(self):
        row = {"url": "https://example.org", "content": {"markdown": "A" * 8100}}
        self.send.return_value = {"status": 200, "json": {"data": [row]}}
        text = await self.tools.farlook_extract(row["url"], self.emit)
        self.assertIn("[Preview truncated]", text)
        self.assertNotIn("A" * 8001, text)

    async def test_failures(self):
        with self.assertRaises(ValueError):
            await self.tools.farlook_extract("file:///tmp/example")
        self.send.assert_not_called()
        self.send.return_value = {"status": 429, "json": None}
        with self.assertRaisesRegex(ValueError, "429"):
            await self.tools.farlook_search("x")
        self.tools.valves.API_KEY = ""
        with self.assertRaisesRegex(ValueError, "Valves"):
            await self.tools.farlook_search("x")
