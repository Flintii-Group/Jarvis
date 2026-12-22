"""Lokale Spracherkennung mit faster-whisper."""

import importlib
import tempfile
import threading
from pathlib import Path


class SpeechError(Exception):
    """Fehler bei der lokalen Spracherkennung."""


class FasterWhisperSTT:
    def __init__(self, model_size: str = "small", device: str = "cpu", compute_type: str = "int8"):
        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type
        self._model = None
        self._lock = threading.Lock()

    def _load_model(self):
        if self._model is None:
            try:
                module = importlib.import_module("faster_whisper")
                self._model = module.WhisperModel(
                    self.model_size,
                    device=self.device,
                    compute_type=self.compute_type,
                )
            except ImportError as error:
                raise SpeechError(
                    "faster-whisper fehlt. Bitte setup.ps1 ausführen."
                ) from error
            except Exception as error:
                raise SpeechError(f"Whisper-Modell konnte nicht geladen werden: {error}") from error
        return self._model

    def transcribe(self, wav: bytes) -> str:
        if not wav:
            raise SpeechError("Keine Audiodaten empfangen.")

        with self._lock:
            model = self._load_model()
            try:
                with tempfile.NamedTemporaryFile(suffix=".wav") as audio_file:
                    audio_file.write(wav)
                    audio_file.flush()
                    segments, _ = model.transcribe(
                        audio_file.name,
                        language="de",
                        beam_size=5,
                        vad_filter=True,
                    )
                    return " ".join(segment.text.strip() for segment in segments).strip()
            except SpeechError:
                raise
            except Exception as error:
                raise SpeechError(f"Lokale Spracherkennung fehlgeschlagen: {error}") from error
