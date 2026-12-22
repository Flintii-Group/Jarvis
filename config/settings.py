"""Konfiguration aus Umgebungsvariablen."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    ollama_url: str
    model: str
    files_dir: Path
    port: int
    stt_model: str
    stt_device: str
    stt_compute_type: str


def load_settings() -> Settings:
    files_dir = Path(os.environ.get("JARVIS_FILES_DIR", Path.home() / "JarvisDateien"))
    files_dir = files_dir.expanduser().resolve()
    files_dir.mkdir(parents=True, exist_ok=True)
    return Settings(
        ollama_url=os.environ.get("JARVIS_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/"),
        model=os.environ.get("JARVIS_MODEL", "gemma4:e2b"),
        files_dir=files_dir,
        port=int(os.environ.get("JARVIS_PORT", "8765")),
        stt_model=os.environ.get("JARVIS_STT_MODEL", "small"),
        stt_device=os.environ.get("JARVIS_STT_DEVICE", "cpu"),
        stt_compute_type=os.environ.get("JARVIS_STT_COMPUTE_TYPE", "int8"),
    )
