"""Lädt den Jarvis-Systemprompt aus versionierten Markdown-Bausteinen."""

from pathlib import Path

_PROMPT_DIR = Path(__file__).resolve().parent
_PROMPT_PARTS = (
    "identity.md",
    "personality.md",
    "reasoning.md",
    "communication.md",
    "memory_rules.md",
    "tool_rules.md",
    "security.md",
)


def load_system_prompt() -> str:
    """Liefert den zusammengesetzten Prompt; fehlende Bausteine sind ein Fehler."""
    sections = []
    for filename in _PROMPT_PARTS:
        path = _PROMPT_DIR / filename
        try:
            sections.append(path.read_text(encoding="utf-8").strip())
        except OSError as error:
            raise RuntimeError(f"Jarvis-Promptdatei fehlt oder ist nicht lesbar: {path}") from error
    return "\n\n".join(section for section in sections if section)
