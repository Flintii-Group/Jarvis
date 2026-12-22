"""Adapter für die lokale Ollama-API (nur Standardbibliothek)."""

import json
import urllib.error
import urllib.request
import uuid


class ProviderError(Exception):
    """Fehler mit einer Meldung, die dem Nutzer angezeigt werden kann."""


class OllamaProvider:
    def __init__(self, base_url: str, model: str, timeout: int = 300):
        self.base_url = base_url
        self.model = model
        self.timeout = timeout

    def chat(self, messages: list, tools: list) -> dict:
        payload = {
            "model": self.model,
            "messages": messages,
            "tools": tools,
            "stream": False,
            "think": False,
            "options": {"num_ctx": 8192},
        }
        data = self._post("/api/chat", json.dumps(payload).encode(), "application/json")
        return data["message"]

    def transcribe(self, wav: bytes) -> str:
        boundary = uuid.uuid4().hex
        parts = []
        for name, value in (("model", self.model), ("language", "de")):
            parts.append(
                f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"'
                f"\r\n\r\n{value}\r\n".encode()
            )
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
            'filename="audio.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode()
        )
        parts.append(wav + f"\r\n--{boundary}--\r\n".encode())
        data = self._post(
            "/v1/audio/transcriptions",
            b"".join(parts),
            f"multipart/form-data; boundary={boundary}",
        )
        return data.get("text", "").strip()

    def _post(self, path: str, body: bytes, content_type: str) -> dict:
        request = urllib.request.Request(
            self.base_url + path, data=body, headers={"Content-Type": content_type}
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            detail = error.read().decode(errors="replace")[:300]
            raise ProviderError(f"Ollama-Fehler {error.code}: {detail}") from error
        except (urllib.error.URLError, TimeoutError) as error:
            raise ProviderError(
                f"Ollama nicht erreichbar unter {self.base_url}. Läuft Ollama?"
            ) from error
        except json.JSONDecodeError as error:
            raise ProviderError("Ungültige Antwort von Ollama.") from error
