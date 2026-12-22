"""Tests für die modulare Systemprompt-Konfiguration."""

import unittest

from config.personality.system_prompt import load_system_prompt


class SystemPromptTests(unittest.TestCase):
    def test_loads_all_prompt_sections_in_order(self):
        prompt = load_system_prompt()
        expected_sections = (
            "Identität",
            "Auftreten",
            "Arbeitsweise",
            "Kommunikation",
            "Gedächtnis",
            "Werkzeuge",
            "Sicherheit und Datenschutz",
        )
        positions = [prompt.index(section) for section in expected_sections]
        self.assertEqual(positions, sorted(positions))

    def test_prompt_is_not_empty(self):
        self.assertTrue(load_system_prompt().strip())


if __name__ == "__main__":
    unittest.main()
