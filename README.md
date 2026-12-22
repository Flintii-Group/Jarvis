# Jarvis

Jarvis ist ein modularer, möglichst lokal betriebener KI-Assistent. Ziel ist eine erweiterbare Anwendung mit einer zentralen Steuerung, austauschbaren Modellanbietern, spezialisierten Agenten, Werkzeugen, Gedächtnis und einer Benutzeroberfläche.

## Projektstatus

Basisversion: Web-Dashboard mit Text- und Spracheingabe, lokalem Modell (Gemma 4 E2B über Ollama) und Datei-Werkzeugen.

## Start

1. [Ollama](https://ollama.com/download) (aktuelle Version) und Python 3.10+ installieren.
2. Modell laden (ca. 7 GB): `ollama pull gemma4:e2b`
3. Im Projektordner: `python -m interface.server`
4. <http://127.0.0.1:8765> öffnen.

Eigene Dateien in den Ordner `JarvisDateien` im Benutzerverzeichnis legen. Keine weiteren Python-Pakete nötig.

| Variable | Standard |
|---|---|
| `JARVIS_FILES_DIR` | `~/JarvisDateien` |
| `JARVIS_MODEL` | `gemma4:e2b` |
| `JARVIS_OLLAMA_URL` | `http://127.0.0.1:11434` |
| `JARVIS_PORT` | `8765` |

Tests: `python -m unittest`

## Grenzen

- Sprache: Knopf drücken, sprechen (max. 30 s), stoppen. Kein Aktivierungswort.
- Vorlesen nur, wenn der Browser eine lokale deutsche Stimme anbietet.
- Lesen: nur Textdateien, max. 6000 Zeichen. Kein PDF oder Word.
- Öffnen: nur Dokumente und Medien, keine Programme.
- Gespräch nur im Arbeitsspeicher.

## Leitprinzipien

- **Local-first:** lokale Modelle und lokale Datenverarbeitung bevorzugen, sofern sinnvoll.
- **Modular:** Kernlogik, Agenten, Modelle, Gedächtnis, Werkzeuge und Oberfläche sauber trennen.
- **Austauschbar:** Modellanbieter und Komponenten über klar definierte Schnittstellen integrieren.
- **Sicher:** Geheimnisse nicht ins Repository schreiben; Werkzeuge mit minimal nötigen Berechtigungen ausführen.
- **Testbar:** neue Funktionen mit passenden Tests und nachvollziehbarer Dokumentation liefern.
- **Wartbar:** kleine Änderungen, klare Verantwortlichkeiten und regelmäßige technische Bereinigung.

## Geplante Architektur

Die verbindliche Architektur und offene Entscheidungen stehen in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Der Entwicklungsablauf steht in [docs/WORKFLOW.md](docs/WORKFLOW.md).

## Zusammenarbeit mit OpenCode

OpenCode übernimmt die Implementierung anhand klar abgegrenzter Aufgaben. Vor jeder Änderung soll es den vorhandenen Code prüfen; nach jeder Änderung soll es formatieren, linten, testen und ungenutzten oder veralteten Code bereinigen, ohne funktionierende Bereiche unnötig umzubauen. Die Regeln in [AGENTS.md](AGENTS.md) sind verbindlich.
