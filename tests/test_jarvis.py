import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from core.assistant import Assistant
from interface.server import create_server
from providers.ollama import OllamaProvider, ProviderError
from tools.files import FileTools


class FakeProvider:
    def __init__(self, *replies):
        self.replies = list(replies)

    def chat(self, messages, tools):
        return self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]

    def transcribe(self, wav):
        return "hallo"


def call(name, **arguments):
    return {
        "role": "assistant",
        "tool_calls": [{"function": {"name": name, "arguments": arguments}}],
    }


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.root = base / "files"
        self.root.mkdir()
        (self.root / "notiz.txt").write_text("Milch kaufen", encoding="utf-8")
        (self.root / ".env").write_text("geheim")
        (self.root / "start.bat").write_text("echo")
        (base / "privat.txt").write_text("geheim")
        self.opened = []
        self.tools = FileTools(self.root, opener=self.opened.append)


class FileToolTests(Base):
    def test_list_hides_hidden_files(self):
        self.assertNotIn(".env", self.tools.list_files())
        self.assertIn("notiz.txt", self.tools.list_files())

    def test_read(self):
        self.assertEqual(self.tools.run("read_file", {"path": "notiz.txt"}), "Milch kaufen")

    def test_blocked_access(self):
        for path in ("../privat.txt", ".env", str(self.root.parent / "privat.txt")):
            self.assertTrue(self.tools.run("read_file", {"path": path}).startswith("Fehler:"), path)

    def test_open_allows_documents_only(self):
        self.tools.run("open_file", {"path": "notiz.txt"})
        self.assertTrue(self.tools.run("open_file", {"path": "start.bat"}).startswith("Fehler:"))
        self.assertEqual([p.name for p in self.opened], ["notiz.txt"])

    def test_unknown_tool(self):
        self.assertTrue(self.tools.run("run", {}).startswith("Fehler:"))


class AssistantTests(Base):
    def test_tool_round_trip(self):
        provider = FakeProvider(
            call("read_file", path="notiz.txt"), {"role": "assistant", "content": "Milch."}
        )
        assistant = Assistant(provider, self.tools)
        answer, log = assistant.ask("Was steht in der Notiz?")
        self.assertEqual(answer, "Milch.")
        self.assertTrue(log[0]["ok"])
        self.assertEqual(assistant.turns[0][2]["content"], "Milch kaufen")

    def test_loop_is_bounded(self):
        answer, log = Assistant(FakeProvider(call("current_time")), self.tools).ask("Zeit?")
        self.assertIn("Abgebrochen", answer)
        self.assertEqual(len(log), 4)


class ServerTests(Base):
    def setUp(self):
        super().setUp()
        provider = FakeProvider({"role": "assistant", "content": "Hi"})
        server = create_server(Assistant(provider, self.tools), provider, self.tools, 0)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.url = f"http://127.0.0.1:{server.server_address[1]}"

    def post(self, path, body, headers):
        request = urllib.request.Request(self.url + path, data=body, headers=headers)
        with urllib.request.urlopen(request) as response:
            return json.load(response)

    def test_chat_and_transcribe(self):
        headers = {"X-Jarvis": "1"}
        self.assertEqual(self.post("/api/chat", b'{"message": "Hallo"}', headers)["answer"], "Hi")
        self.assertEqual(self.post("/api/transcribe", b"RIFF", headers)["text"], "hallo")

    def test_rejects_foreign_requests(self):
        for headers in ({}, {"X-Jarvis": "1", "Host": "evil.example"}):
            with self.assertRaises(urllib.error.HTTPError) as context:
                self.post("/api/chat", b'{"message": "x"}', headers)
            self.assertEqual(context.exception.code, 403)


class ProviderTests(unittest.TestCase):
    def test_unreachable_ollama(self):
        with self.assertRaises(ProviderError):
            OllamaProvider("http://127.0.0.1:1", "x", timeout=2).chat([], [])


if __name__ == "__main__":
    unittest.main()
