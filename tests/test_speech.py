import sys
import types
import unittest
from unittest.mock import patch

from providers.speech import FasterWhisperSTT, SpeechError


class FakeSegment:
    def __init__(self, text):
        self.text = text


class FakeWhisperModel:
    def __init__(self, model_size, device, compute_type):
        self.options = (model_size, device, compute_type)
        self.audio_path = None
        self.kwargs = None

    def transcribe(self, path, **kwargs):
        self.audio_path = path
        self.kwargs = kwargs
        with open(path, "rb") as audio_file:
            self.audio = audio_file.read()
        return iter([FakeSegment(" Hallo "), FakeSegment("Jarvis. ")]), None


class FasterWhisperTests(unittest.TestCase):
    def test_transcribes_audio_and_uses_german(self):
        module = types.SimpleNamespace(WhisperModel=FakeWhisperModel)
        stt = FasterWhisperSTT("tiny", "cpu", "int8")
        with patch.dict(sys.modules, {"faster_whisper": module}):
            self.assertEqual(stt.transcribe(b"fake wav bytes"), "Hallo Jarvis.")
        self.assertEqual(stt._model.options, ("tiny", "cpu", "int8"))
        self.assertEqual(stt._model.kwargs["language"], "de")
        self.assertFalse(__import__("os").path.exists(stt._model.audio_path))

    def test_rejects_empty_audio(self):
        stt = FasterWhisperSTT()
        with self.assertRaises(SpeechError):
            stt.transcribe(b"")

    def test_reports_missing_dependency(self):
        stt = FasterWhisperSTT()
        with patch("providers.speech.importlib.import_module", side_effect=ImportError):
            with self.assertRaisesRegex(SpeechError, "setup.ps1"):
                stt.transcribe(b"fake wav bytes")


if __name__ == "__main__":
    unittest.main()
