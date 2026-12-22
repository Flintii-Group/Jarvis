"""Minimal Ollama chat API adapter using only the Python standard library."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ProviderError(RuntimeError):
    """Raised when a model provider cannot complete a request."""


class OllamaProvider:
    def __init__(self, host: str, model: str, timeout: int = 120) -> None:
        self.host = host.rstrip("/")
        self.model = model
        self.timeout = timeout

    def chat(self, messages: list[dict[str, str]]) -> str:
        payload = json.dumps(
            {"model": self.model, "messages": messages, "stream": False}
        ).encode("utf-8")
        request = Request(
            f"{self.host}/api/chat",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout) as response:
                result = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise ProviderError(
                f"Ollama returned HTTP {exc.code}: {detail[:500]}"
            ) from exc
        except URLError as exc:
            raise ProviderError(
                "Could not reach Ollama. Check that Ollama is running and "
                f"reachable at {self.host}."
            ) from exc
        except (TimeoutError, json.JSONDecodeError) as exc:
            raise ProviderError(f"Invalid or timed-out response from Ollama: {exc}") from exc

        content = result.get("message", {}).get("content")
        if not isinstance(content, str) or not content.strip():
            raise ProviderError("Ollama returned an empty or invalid message.")
        return content.strip()
