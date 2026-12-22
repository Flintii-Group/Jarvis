import json
import unittest
from unittest.mock import MagicMock, patch

from jarvis.providers.ollama import OllamaProvider


class OllamaProviderTests(unittest.TestCase):
    @patch("jarvis.providers.ollama.urlopen")
    def test_returns_assistant_content(self, mocked_urlopen):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(
            {"message": {"content": "Hello from Jarvis"}}
        ).encode("utf-8")
        mocked_urlopen.return_value = response

        provider = OllamaProvider("http://localhost:11434", "test-model")
        result = provider.chat([{"role": "user", "content": "Hello"}])

        self.assertEqual(result, "Hello from Jarvis")
        mocked_urlopen.assert_called_once()


if __name__ == "__main__":
    unittest.main()
