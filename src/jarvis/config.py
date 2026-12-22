"""Runtime configuration loaded from environment variables."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    ollama_host: str = "http://localhost:11434"
    model: str = "qwen3:8b"
    timeout: int = 120

    @classmethod
    def from_env(cls) -> "Settings":
        host = os.getenv("OLLAMA_HOST", cls.ollama_host).rstrip("/")
        model = os.getenv("JARVIS_MODEL", cls.model).strip()
        raw_timeout = os.getenv("JARVIS_TIMEOUT", str(cls.timeout))

        if not host.startswith(("http://", "https://")):
            raise ValueError("OLLAMA_HOST must start with http:// or https://.")
        if not model:
            raise ValueError("JARVIS_MODEL must not be empty.")

        try:
            timeout = int(raw_timeout)
        except ValueError as exc:
            raise ValueError("JARVIS_TIMEOUT must be a positive integer.") from exc

        if timeout <= 0:
            raise ValueError("JARVIS_TIMEOUT must be a positive integer.")

        return cls(ollama_host=host, model=model, timeout=timeout)
