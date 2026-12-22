import unittest
from unittest.mock import patch

from jarvis.config import Settings


class SettingsTests(unittest.TestCase):
    def test_reads_environment(self):
        env = {
            "OLLAMA_HOST": "http://127.0.0.1:11434/",
            "JARVIS_MODEL": "test-model",
            "JARVIS_TIMEOUT": "45",
        }
        with patch.dict("os.environ", env, clear=True):
            settings = Settings.from_env()

        self.assertEqual(settings.ollama_host, "http://127.0.0.1:11434")
        self.assertEqual(settings.model, "test-model")
        self.assertEqual(settings.timeout, 45)

    def test_rejects_invalid_timeout(self):
        with patch.dict("os.environ", {"JARVIS_TIMEOUT": "zero"}, clear=True):
            with self.assertRaises(ValueError):
                Settings.from_env()

    def test_rejects_invalid_host(self):
        with patch.dict("os.environ", {"OLLAMA_HOST": "localhost"}, clear=True):
            with self.assertRaises(ValueError):
                Settings.from_env()


if __name__ == "__main__":
    unittest.main()
