"""Lokaler Webserver für das Dashboard. Start: python -m interface.server"""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from config.settings import load_settings
from core.assistant import Assistant
from providers.ollama import OllamaProvider, ProviderError
from providers.speech import FasterWhisperSTT, SpeechError
from tools.files import FileTools

STATIC = Path(__file__).parent / "static"
PAGES = {
    "/": ("index.html", "text/html"),
    "/app.js": ("app.js", "text/javascript"),
    "/style.css": ("style.css", "text/css"),
}
MAX_BODY = 2_000_000  # reicht für 30 s WAV (16 kHz, mono, 16 Bit)


def create_server(assistant, speech, files, port: int) -> ThreadingHTTPServer:
    lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def _send(self, status: int, body: bytes, content_type: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _json(self, status: int, data: dict) -> None:
            self._send(status, json.dumps(data).encode(), "application/json")

        def _local(self) -> bool:
            # Schutz gegen DNS-Rebinding
            port = self.server.server_address[1]
            return self.headers.get("Host") in {f"127.0.0.1:{port}", f"localhost:{port}"}

        def do_GET(self) -> None:
            if not self._local():
                self._json(403, {"error": "Verboten"})
            elif self.path in PAGES:
                name, content_type = PAGES[self.path]
                self._send(200, (STATIC / name).read_bytes(), content_type)
            elif self.path == "/api/files":
                self._json(200, {"root": str(files.root), "files": files.list_files()})
            elif self.path == "/api/health":
                self._json(200, {"status": "ok", "stt": "faster-whisper", "stt_model": speech.model_size})
            else:
                self._json(404, {"error": "Nicht gefunden"})

        def do_POST(self) -> None:
            # Der eigene Header verhindert Anfragen fremder Webseiten (CSRF).
            if not self._local() or self.headers.get("X-Jarvis") != "1":
                self._json(403, {"error": "Verboten"})
                return
            try:
                length = int(self.headers.get("Content-Length", 0))
                if not 0 <= length <= MAX_BODY:
                    self._json(413, {"error": "Anfrage zu groß"})
                    return
                body = self.rfile.read(length)
                if self.path == "/api/transcribe":
                    self._json(200, {"text": speech.transcribe(body)})
                elif self.path == "/api/chat":
                    message = str(json.loads(body)["message"]).strip()
                    if not message:
                        raise ValueError
                    with lock:
                        answer, log = assistant.ask(message)
                    self._json(200, {"answer": answer, "tools": log})
                elif self.path == "/api/reset":
                    with lock:
                        assistant.reset()
                    self._json(200, {})
                else:
                    self._json(404, {"error": "Nicht gefunden"})
            except (ProviderError, SpeechError) as error:
                self._json(502, {"error": str(error)})
            except (ValueError, KeyError, TypeError):
                self._json(400, {"error": "Ungültige Anfrage"})

        def log_message(self, *args) -> None:
            pass  # keine Inhalte protokollieren

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def main() -> None:
    settings = load_settings()
    provider = OllamaProvider(settings.ollama_url, settings.model)
    speech = FasterWhisperSTT(
        settings.stt_model,
        settings.stt_device,
        settings.stt_compute_type,
    )
    files = FileTools(settings.files_dir)
    server = create_server(Assistant(provider, files), speech, files, settings.port)
    print(f"Jarvis: http://127.0.0.1:{settings.port}  |  Ordner: {settings.files_dir}")
    print(f"Lokale Spracherkennung: faster-whisper ({settings.stt_model}, {settings.stt_device})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
