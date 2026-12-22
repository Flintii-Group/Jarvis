"""Datei-Werkzeuge, beschränkt auf einen freigegebenen Ordner."""

import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

MAX_CHARS = 6000
MAX_FILES = 100
TEXT_TYPES = {".txt", ".md", ".csv", ".json", ".log", ".py", ".yaml", ".yml"}
# Nur Dokumente und Medien: Programme und Skripte werden nie gestartet.
OPEN_TYPES = {
    ".txt",
    ".md",
    ".csv",
    ".pdf",
    ".docx",
    ".xlsx",
    ".pptx",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".mp3",
    ".wav",
    ".mp4",
}


def _spec(name: str, description: str, **params: str) -> dict:
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {k: {"type": "string", "description": v} for k, v in params.items()},
                "required": list(params),
            },
        },
    }


TOOL_SPECS = [
    _spec("list_files", "Listet alle Dateien im freigegebenen Ordner."),
    _spec("read_file", "Liest den Inhalt einer Textdatei.", path="Relativer Pfad"),
    _spec("open_file", "Öffnet eine Datei auf dem Computer.", path="Relativer Pfad"),
    _spec("current_time", "Liefert aktuelles Datum und Uhrzeit."),
]


def _system_open(path: Path) -> None:
    if sys.platform == "win32":
        os.startfile(path)
    else:
        opener = "open" if sys.platform == "darwin" else "xdg-open"
        subprocess.run([opener, str(path)], check=True, timeout=15)


class FileTools:
    def __init__(self, root: Path, opener=_system_open):
        self.root = root.resolve()
        self.opener = opener

    def list_files(self) -> str:
        names = []
        for folder, dirs, files in os.walk(self.root):
            dirs[:] = sorted(d for d in dirs if not d.startswith("."))
            for name in sorted(files):
                path = Path(folder, name)
                if name.startswith(".") or not path.resolve().is_relative_to(self.root):
                    continue
                names.append(path.relative_to(self.root).as_posix())
                if len(names) == MAX_FILES:
                    return "\n".join(names) + "\n(Liste gekürzt)"
        return "\n".join(names) or "Der Ordner ist leer."

    def _resolve(self, path: str) -> Path:
        target = (self.root / path).resolve()
        if not target.is_relative_to(self.root):
            raise ValueError("Zugriff außerhalb des freigegebenen Ordners.")
        if any(part.startswith(".") for part in target.relative_to(self.root).parts):
            raise ValueError("Versteckte Dateien sind gesperrt.")
        if not target.is_file():
            raise ValueError(f"Datei nicht gefunden: {path}")
        return target

    def read_file(self, path: str) -> str:
        target = self._resolve(path)
        if target.suffix.lower() not in TEXT_TYPES:
            raise ValueError("Nur Textdateien können gelesen werden.")
        with target.open(encoding="utf-8", errors="replace") as handle:
            text = handle.read(MAX_CHARS + 1)
        if len(text) > MAX_CHARS:
            return text[:MAX_CHARS] + "\n(Inhalt gekürzt)"
        return text

    def open_file(self, path: str) -> str:
        target = self._resolve(path)
        if target.suffix.lower() not in OPEN_TYPES:
            raise ValueError("Dieser Dateityp darf nicht geöffnet werden.")
        self.opener(target)
        return f"Geöffnet: {path}"

    def current_time(self) -> str:
        return datetime.now().astimezone().strftime("%d.%m.%Y %H:%M")

    def run(self, name: str, arguments: dict) -> str:
        """Führt ein freigegebenes Werkzeug aus. Fehler gehen als Text ans Modell."""
        if name not in {spec["function"]["name"] for spec in TOOL_SPECS}:
            return f"Fehler: Unbekanntes Werkzeug {name}"
        try:
            return getattr(self, name)(**arguments)
        except (ValueError, TypeError, OSError, subprocess.SubprocessError) as error:
            return f"Fehler: {error}"
